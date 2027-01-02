# LinnDrum: boot and firmware

## Firmware images

| ID | Version | Size | Seen | Tag |
|---|---|---|---|---|
| V1 | 2.1 | 2 × 4,096 bytes | matches the set in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |
| V2 | 3.1 | 2 × 4,096 bytes | a later build; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) carries only 2.1 | code |

The two were assembled to different addresses, so few bytes sit in the same place, but the routines looked at are the same. Hashes are in
[sources.md](https://wiki.jamtronix.com/linndrum/sources/index.md). Neither image holds a version number as text (code).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the stack is set to `0x20ED` | code (2.1, 3.1) |
| B2 | the byte at `0x2022` is compared with `0xA5`; if it differs, the pattern memory is taken as lost and set up afresh | code (3.1); the meaning inferred |
| B3 | mode flags are cleared, so the unit starts in pattern mode at the first pattern | code (3.1); documented |
| B4 | `0x4000` is tested for extra RAM and the result kept as a flag | code (3.1 only) |

No key held at power-on is documented, and none was seen in the start-up code read so far.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two program EPROMs; there is no loader | documented; code |
| U2 | drum sounds are changed the same way. The maker sold replacement chips | documented |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels files, one a version, are
[ghidra-labels-21.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/linndrum/ghidra-labels-21.csv) (11 addresses) and [ghidra-labels-31.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/linndrum/ghidra-labels-31.csv) (15 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | chips A and B joined, 8,192 bytes: 2.1 ([R1](https://wiki.jamtronix.com/linndrum/sources/index.md#R1), [R2](https://wiki.jamtronix.com/linndrum/sources/index.md#R2)) or 3.1 ([R3](https://wiki.jamtronix.com/linndrum/sources/index.md#R3), [R4](https://wiki.jamtronix.com/linndrum/sources/index.md#R4)), one Ghidra program each | code |
| J2 | Language | Ghidra's built-in `z80:LE:16:default`, raw binary | code |
| J3 | Memory blocks | chip A at `0x0000`, B at `0x1000`; RAM `0x2000`–`0x3FFF`; the program a second time, at `0x4000` for 2.1 and `0x8000` for 3.1 (J6); for 2.1, uninitialised I/O at `0xDF80`–`0xDFFF`; for 3.1, one byte at `0x4000` | code |
| J4 | Entry points | reset `0x0000`; no interrupt routine has been named | code |
| J5 | Where to start | the pattern-number code (2.1 `0x059A`; 3.1 `0x04BF`, `0x0984`) and the tape conversion (2.1 `0x19E7`; 3.1 `0x1A9D`) | code |
| J6 | Traps | the board ignores the top two address lines, and the programs call themselves through the repeats: 2.1 at `0x4000` up, 3.1 at `0x8000` up. Without the second copy Ghidra loses most of the code. The I/O at `0x1F80`–`0x1FFF` hides part of chip B: 3.1's image has bytes there that the CPU never sees as program, and 2.1 reaches the same I/O at `0xDF80` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What else changed between 2.1 and 3.1 |
| Q2 | What 3.1 does with memory it finds above 8 KB |
| Q3 | Whether earlier versions than 2.1 were sold |
