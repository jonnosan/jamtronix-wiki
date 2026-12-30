# Yamaha DX7: undocumented MIDI

Everything the firmware accepts or sends that Yamaha's DX7 documents don't describe. No image was read for this folder
and nothing was tried on a unit: every row is others' reading of the V1.8 program.

## Summary

The V1.8 program takes **panel key presses as SysEx**: a function parameter change with a parameter number from 0 to
41 presses (`7F`) or releases (`00`) the panel key with that index, which lets a computer work every page of the unit
(reported: [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)). Nothing sends the
screen back. Two controller bugs matter for anything that sends MIDI to a DX7: CC 0 resets the program, and CC 123
does not clear every stuck note (reported: [VDX7](https://github.com/chiaccona/VDX7)).

## Messages

### Panel keys by SysEx

All rows: reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly), V1.8), unless a row says otherwise.

| ID | Message | Function |
|---|---|---|
| K1 | `F0 43 1n 08 kk 7F F7`, then `F0 43 1n 08 kk 00 F7` | press, then release, panel key `kk` (0–41); taken in place of a function parameter when the number is below 42; needs SYS INFO AVAIL and channel `n` = the receive channel |
| K2 | `kk` = `00`–`1F` | keys 1–32 |
| K3 | `kk` = `20`–`23` | STORE, MEMORY PROTECT INTERNAL, MEMORY PROTECT CARTRIDGE, OPERATOR SELECT |
| K4 | `kk` = `24`–`27` | EDIT/COMPARE, MEMORY SELECT INTERNAL, MEMORY SELECT CARTRIDGE, FUNCTION |
| K5 | `kk` = `28`, `29` | NO (−1), YES (+1) |

Held-key moves work by sending the press of one key before the other: STORE held for EG copy and storing, EDIT
(CHARACTER) held for naming, and key 16 held then key 32 in function mode for the test program
([test program](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md#test-program)) (inferred from K1).

### Controllers

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | `Bn 7E vv`, `Bn 7F vv` | mono mode takes effect only with the value 1; poly mode ignores the value | reported ([VDX7](https://github.com/chiaccona/VDX7)) |
| N2 | `Bn 60 7F`, `Bn 61 7F` | received CC 96 acts as NO (−1) and CC 97 as YES (+1), the other way round from the manual's table ([D7](https://wiki.jamtronix.com/dx7/midi-documented/index.md#D7)) | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| N3 | `Bn 00 vv` | **resets the CPU**: the controller jump table is overrun and the program traps; the reset clears some function settings | reported ([VDX7](https://github.com/chiaccona/VDX7)) |
| N4 | `Bn 7B 00` | all notes off is handled, but leaves some stuck notes, which also hold voices until mono and poly are switched | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly): handled; [VDX7](https://github.com/chiaccona/VDX7): the stuck notes) |
| N5 | `Bn 06 vv` | in function mode it changes whichever function parameter is on screen; the manual says master tune only ([D4](https://wiki.jamtronix.com/dx7/midi-documented/index.md#D4)) | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| N6 | velocity | received and sent velocity is quantised to 32 steps, with different curves in and out | reported ([VDX7](https://github.com/chiaccona/VDX7)) |

### System exclusive

| ID | Message | Function | Tag |
|---|---|---|---|
| S1 | `F0 43 1n 01 11`–`1A cc F7` during voice naming | each edited name character is sent as a voice parameter change (145–154), for a second DX7 to follow | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| S2 | a bulk dump with a bad checksum | a checksum error message on the screen; the data is not used | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| S3 | dump requests | none: the DX7 answers no request message; dumps are started from the panel (or by K1 key presses) | inferred (no request in the manual or in [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)'s SysEx parser) |

## How it was found

Not by us. [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) is an annotated
disassembly of V1.8 that reassembles to the original bytes; its SysEx parser comments give the key-press path (K1) and
its CC handlers N2, N4 and N5. [VDX7](https://github.com/chiaccona/VDX7) runs the V1.8 ROM in an emulation of the whole
unit and lists the MIDI bugs it found (N1, N3, N6). None of this has been checked against an image here, nor on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether internal memory protect or the current mode gates the SysEx key presses (K1) |
| Q2 | The performance format's number: the manual prints format 2, the disassembly's labels give 1 for performance data |
| Q3 | Whether the Special Edition ROM and the earlier Yamaha builds accept K1 and share N3 |
| Q4 | Whether the DX7 sends key presses as SysEx itself, for a second DX7 to follow |
| Q5 | What the program does with an Identity Request (`F0 7E 7F 06 01 F7`): presumably nothing, since it predates it |
