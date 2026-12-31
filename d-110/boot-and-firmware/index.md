# Roland D-110: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program, 32 KB | IC19, a µPD27C256 EPROM (some units an M5M27C256K) in a socket on the main board; the version string is at `2206` | 1.01 to 1.07 (service notes), 1.10 | documented (part, versions to 1.07); 1.10 and the string reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)); socket reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| V2 | Tone ROM, 128 KB | IC15, LH5310 mask ROM: preset timbres, the PCM wave table and names, demo data; the CPU reads it as data through the bank window, and the Rosetta project also runs code from a reflashed copy | LH5310-97, then LH5310-DJ from serial 927900 | documented (parts, change); contents reported ([yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom)) |
| V3 | PCM wave ROMs | IC7 and IC8, 512 KB mask ROMs each, read by the LA32 | one set, shared with the D-10 | documented; shared set reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| V4 | Reverb program | IC6, 32 KB mask ROM, read by the reverb chip only | one | documented |

The program is plain MCS-96 code with no checksum over the ROM; a patched IC19 boots without a fix-up (reported:
[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md), tried on a unit by
its author). Roland never published an image.

### Version history

| ID | Version | Date | Change | Tag |
|---|---|---|---|---|
| H1 | 1.01 | 22 Mar 1988 | first build, units from serial 870100 to 870799 | documented (service notes); date reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| H2 | 1.02, 1.03 | — | 100 V version only | documented (service notes) |
| H3 | 1.04 | — | not released | documented (service notes) |
| H4 | 1.06 | 5 Apr 1988 | many SysEx and bulk-dump faults fixed (handshake ACK after EOD, patch-area part data, rhythm keys above 88, the last 64 bytes of patch dumps, WSD checksum, lock-ups in handshake dumps); an asterisk now marks values changed by SysEx | documented (service notes, units from serial 880800) |
| H5 | 1.07 | — | matches the 1M-type mask ROM; 1.07 or later is needed with the LH5310-DJ tone ROM | documented (service notes) |
| H6 | 1.10 | 30 Aug 1988 | the last build found | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |

## Interesting strings

From the 1.06 program EPROM ([R1](https://wiki.jamtronix.com/d-110/sources/index.md#R1)); curated, not every string. Addresses are file offsets, which are
the CPU's own from `0x1000` up; the test mode's text, below `0x1000`, runs through the bank window at `0x8000` plus
the offset ([J3](#J3), [J6](#J6)). The display has two lines of 16 characters, and most screens are stored as both
lines back to back, padded with spaces; a / here marks the line break.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x2206 | version, date | D-110  ver1.06 / Apr.  5, 1988 | the version screen of the three-key start ([K2](#K2), [V1](#V1)) |
| W2 | 0x2227 | credit | by S.Ishida, T.Khono | the programmers' credit, straight after the version string; whether it is ever shown was not traced |
| W3 | 0x1F7C | debug, date | D-110, mon 3/14; 88/03/14 (`0x1F41`) | the serial monitor's name and its date, 14 March 1988 (inferred from the form) ([M1](#M1)) |
| W4 | 0x1F4B | debug | load ok, adrs err, sum err, hex err, #break at: | the serial monitor's load and break messages ([M1](#M1)) |
| W5 | 0x0A0A | test mode | D-110 TEST MODE / analog out test, all switch ok (`0x0A78`) | the factory test mode's title and key test ([K1](#K1), [M3](#M3)) |
| W6 | 0x0B63, 0x0C19, 0x0CBE | test mode | Multi out, Acou Piano Right, Tom+Reverb Centr | the output tests: the Multi outs, a piano tone on each output, the reverb ([K1](#K1)) |
| W7 | 0x0D35 | test mode | D/A Msb Adjust | the D/A adjust step ([K1](#K1)) |
| W8 | 0x0D91 | test mode | MIDI OUT/IN OK / check THRU, MIDI OUT/IN ERR! / [EDIT]:retry | the MIDI loop-back test ([K1](#K1)) |
| W9 | 0x0E6A | test mode | ram card test / insert M-256D, RAM test / data will clear, r/w error! | the card and internal RAM tests, which erase what they test ([K1](#K1)) |
| W10 | 0x07AC | menu | INITIALIZE MODE / Are you sure ?, All Internal / Data Initialized (`0x07FE`) | very probably the factory restore ([K3](#K3)) (inferred) |
| W11 | 0x07DD | status | Check / Internal Battery | the low-battery warning ([B4](#B4)) |
| W12 | 0x406A | errors | Exclusive Data / Checksum Error, Handshake Mode / Sequence Error, Handshake Mode / Timeout Occured | SysEx receive errors, spelling as in the image |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `2080` jumps to the set-up code: stack, I/O, serial port, both reverb latches cleared twice | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| B2 | the code at `2264` reads key row SC1 once: one pattern shows the version screen, another enters test mode (K1, K2) | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| B3 | play mode, with Memory Protect on | documented |
| B4 | a low battery replaces the first display with a warning | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **the two lowest right-hand keys** (Enter and Number −) held at switch-on | factory test mode: key test, a piano tone on each output, reverb, Multi outs, D/A adjust (Enter + Write/Copy), MIDI loop-back, RAM card test, internal RAM test | the RAM card test and the internal RAM test each erase what they test | documented (service notes); key names reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| K2 | **three keys** (Enter, Part − and Bank −) held at switch-on | shows the program version and date, then plays | no | documented (service notes); key names reported, tried on a unit by [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) |
| K3 | **Write/Copy** held at switch-on, then Enter | restores the factory data | yes: every user patch, timbre, tone and rhythm setup | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/roland-d-110-initializing-restoring-factory-settings/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |

### Hidden monitor

| ID | What | Tag |
|---|---|---|
| M1 | IC19 `1820`–`1FA8` holds a serial debug monitor with load, checksum and hex-error messages; the TRAP handler at `19D5` prints a break address and enters it | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| M2 | SysEx that starts `F0 00` goes to a separate ring the monitor reads, so the monitor may talk over MIDI; not confirmed | reported (a hypothesis of the same map) |
| M3 | the test mode is IC19 bank page 0, `0A00`–`0FB3`, run through the window at `8A00` | reported |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | An update is a new IC19 from a service centre; no loader that an owner can use is documented | documented (service notes); no loader inferred |
| U2 | A unit fitted with the LH5310-DJ tone ROM needs version 1.07 or later in IC19 | documented |
| U3 | A replacement can be any 27C256; a 27C512 works with the image twice over | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| U4 | IC15 has no programmable part with its pinout; flash or a 27C301-type EPROM goes on an adapter | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| U5 | Save to a card or by bulk dump first: a new tone ROM with new wave names needs a RAM reset | reported ([yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom)) |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | 1.06, 32,768 bytes, SHA-256 `497172915d5464772dab5243f7e8e33c7c419696d1220129b086bd084c744351` (SHA-1 `73b155fb0a8adc2362e73cb0803dafba9ccfb508`, as in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)); IC19 as dumped, nothing to unpack | code |
| J2 | Language | Ghidra's built-in `MCS96:LE:16:default`, raw binary loader | code |
| J3 | Memory blocks | load the file at `0x0000`: CPU addresses `0x1000`–`0x7FFF` are the file's bytes. CPU `0x0000`–`0x0FFF` is not the file (registers `0x0000`–`0x00FF`; I/O at `0x0100` bank latch, `0x0200`, `0x021A`, `0x021C`, `0x0300`, `0x0380`: [A3](https://wiki.jamtronix.com/d-110/hardware/index.md#A3), [A5](https://wiki.jamtronix.com/d-110/hardware/index.md#A5)), so make that block uninitialised and load the file's first 4 KB again as an overlay at `0x8000` (J6); the rest of the bank window `0x8000`–`0xBFFF`; RAM `0xC000`–`0xFFFF` | code; I/O addresses reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| J4 | Entry points | reset `0x2080` (a table of short jumps); the vector table at `0x2000`, little-endian: timer overflow `0x22A3`, software timer `0x19D5`, serial port `0x1DAE`, external interrupt `0x3200`, TRAP `0x1BCF`; the rest unused (`FFFF`) | code |
| J5 | Where to start | the serial interrupt `0x1DAE` (in the routine Ghidra starts at `0x1D8F`), which splits SysEx by ID; the exclusive parser `0x40D6`/`0x413A`; the version string `0x2206`; the test-mode screens from `0x0A0A`. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/d-110/ghidra-labels.csv) | code |
| J6 | Traps | the first 4 KB of the file (`0x0000`–`0x0FFF`, the test mode among it) runs only through the bank window at `0x8000` + offset, not at its file address; 1.10 addresses from [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) are close to but not the same as 1.06's | code; inferred (the overlay) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the serial monitor (M1) is reachable over MIDI, and how |
| Q2 | What changed in 1.10, and which builds came between 1.07 and 1.10 |
| Q3 | Whether the D-10's 1.02 and 1.06 builds differ from the D-110's only in panel and bus code |
| Q4 | How the 1.06 test mode is entered in the code: the documented keys (K1) are not yet traced from the key-row reads to the test-mode page |
