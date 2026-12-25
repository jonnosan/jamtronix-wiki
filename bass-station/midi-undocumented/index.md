# Novation Bass Station: undocumented MIDI

The Rack's v1.5 only. The Super and the keyboard have not been studied.

## Summary

- The three dumps of Save mode are decoded, so a program can be written on a computer and sent as if it came from a Rack.
- A single dump with WRITE on Protect goes to the edit buffer only: a safe way to change any parameter, including
  those with no controller (code, v1.5 run in an emulator).
- Nothing asks the unit for a dump, reads its display or presses its keys: none was found in the SysEx code (code).

## Messages

### SysEx

Every message starts `F0 00 20 29 01`. Then come two type bytes, the data, and `F7`. Each data byte is sent as two MIDI
bytes, high nibble first. There is no checksum and no device number.

| ID | Type | Message | Data | Total size | Tag |
|---|---|---|---|---|---|
| X1 | `03 22` | one program, Rack format (display `Sr`) | the [34-byte program](https://wiki.jamtronix.com/bass-station/file-formats/index.md#the-racks-program) | 76 bytes | code (v1.5 run in an emulator) |
| X2 | `02 22` | one program, keyboard format (`Sb`) | 32 bytes, not decoded | 72 bytes | code (v1.5 run in an emulator) |
| X3 | `03 11` | all programs and settings (`Ar`) | 2,046 bytes: programs 40 to 99, then six [settings](https://wiki.jamtronix.com/bass-station/file-formats/index.md#settings) | 4,100 bytes | code (v1.5 run in an emulator) |

What the Rack does with them:

| ID | Received | WRITE on Protect | WRITE on Enable | Tag |
|---|---|---|---|---|
| R1 | X1 or X2 | loaded into the edit buffer, not stored | also stored in the program chosen, if it is a user one (40–99) | code (v1.5 run in an emulator) |
| R2 | X3 | refused, nothing changes | overwrites the user memory from its start | code (v1.5 run in an emulator) |
| R3 | type `02` followed by anything but `22` | refused | **also overwrites the user memory from its start**, then converts programs 40 to 46: probably the keyboard's seven sounds | code (`0x7482`–`0x7535`, and run in an emulator); inferred (the purpose) |

Any second type byte other than `22` is taken as "all" (code), so a wrong byte there can overwrite programs.

### Controllers

| ID | Finding | Tag |
|---|---|---|
| K1 | Only CC 105–112 and 114–118 change a parameter of the program. All 128 were tried | code (v1.5 run in an emulator) |
| K2 | A controller's 7 bits are stretched to the program's 8: value 110 is stored as `DD` (as `DC` for CC 107) | code (v1.5 run in an emulator) |
| K3 | The demo song's drums go to MIDI OUT as General MIDI notes; the manual says so, and the program sends them itself | documented; code |

## How it was found

The v1.5 program was disassembled with [MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp) and run on [Lemus's Bass Station Rack core](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack). In the emulator the
Save keys were pressed and MIDI OUT recorded; the dumps were then sent back in both WRITE positions and the edit buffer
and user memory compared before and after. The SysEx parser is at `0x7482`–`0x7535`. Nothing here was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the 32 bytes of the keyboard format are |
| Q2 | The Super's dumps (its `SS` and `AS`) |
| Q3 | Whether a real Rack refuses an "all" dump on Protect, as its v1.5 program does |
| Q4 | What earlier Rack versions do differently |
