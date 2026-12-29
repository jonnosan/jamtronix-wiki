# Alesis HR-16 and HR-16B

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the HR-16 (grey) and the HR-16B (black, other sounds); one program serves both, with a few differences. The [MMT-8](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) sequencer shares the board design and some code; the [SR-16](https://wiki.jamtronix.com/sr-16/index.md) is the successor |
| I3 | Firmware studied | **1.07 read** (the program EPROM, descrambled; addresses in this folder are for 1.07 as descrambled). Software history 1.01 to 2.03, memory layout and SysEx from Alesis's HR-16/HR-16B service manual 1.00; builds 1.06, 1.07, 1.09 and 2.00 named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | HR-16 1987 (documented: [Alesis, company timeline](https://www.alesis.com/company); reported: [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/hr-16)); HR-16B 1989 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| I8 | Latest official firmware | 2.03, 10 Mar 1992, for both models (documented: [HR-16/HR-16B service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=27)) |
| I9 | Program storage | Program in EPROM U11, 32 KB (documented: service manual); whether it is socketed is not stated ([V1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#V1), [P2](https://wiki.jamtronix.com/hr-16/hardware/index.md#P2)) |
| I10 | Update path | EPROM swap at U11 only, no loader (inferred: [U1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#U1)); 2.03 of 10 Mar 1992 is the last |
| I11 | Tools to start with | Ghidra's built-in `8051:BE:16`, on the image **after undoing its address scramble** ([J1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#J1), code); [MAME alesis](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) is not working and has no sound (reported); the [Lemus al-drums-16](https://github.com/lemus-dev/lemus/tree/main/machines/hr16) plug-in runs firmware v2.00 and earlier on an emulated board (reported); the version sits at offset `0E7` of a dump ([software history](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#software-history), documented) |
| I12 | Hazards | A received memory dump replaces the whole memory (documented: [S0](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#S0)); the power-on self test clears all user memory ([K1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#K1)); SysEx erase `0A` clears the current pattern or song ([S10](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#S10)) |
| I13 | How a custom build gets in | a new EPROM at U11, undone by refitting the old one (inferred); save memory to tape or SysEx first ([U2](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#U2), inferred); no custom program is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the owner's manual's MIDI pages and chart, and the service manual's **eleven SysEx commands**, which include a remote control of the sequencer | [midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found beyond the service manual; 1.07's code read: its MIDI/UTIL list has no SYSEX ENABLE item | [midi-undocumented.md](https://wiki.jamtronix.com/hr-16/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level from the service manual; addresses from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) | [hardware.md](https://wiki.jamtronix.com/hr-16/hardware/index.md) |
| S4 | Boot and firmware update | software history with dates; **three power-on key combinations** (self test, reinitialise, DAC adjust); EPROM swaps; **the EPROM's address scramble** and a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **the whole user memory decoded by Alesis**: globals, pointers, pattern and song formats | [file-formats.md](https://wiki.jamtronix.com/hr-16/file-formats/index.md) |
| S6 | Menu map | the function buttons, tape pages, MIDI/UTIL pages and the self test, from the manuals; a script can select patterns and songs, press RECORD and step-edit over SysEx, but not move between panel pages | [menu-map.md](https://wiki.jamtronix.com/hr-16/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A SysEx remote control**: besides the memory dump, the service manual documents commands that select a pattern or song (`01`), press or release RECORD (`02`), set quantize and swing (`03`), change a pattern's length (`04`), copy a pattern, drum or song into memory (`05`), drive step edit (`06`), request a dump (`07`), change the current pattern's voices (`08`), answer a ping (`09`) and erase the current pattern or song (`0A`). Header `F0 00 00 0E 01`; the owner's manual describes none of this | documented ([HR-16/HR-16B service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=34)) |
| F2 | **Power-on keys**: QUANT + MIDI/UTIL runs a self test (ROM, RAM, MIDI and tape loop-backs, LEDs, DAC trim) and **erases memory**; ERASE + DELETE + RECORD clears memory and reinitialises | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=14)) |
| F3 | Alesis published the memory layout so that programmers could edit dumps: global settings, pointers to 100 patterns and 100 songs, each pattern's voice table and its event stream at 96 clocks a beat | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=30)) |
| F4 | The software version is held in memory as five ASCII bytes, the first a space on an HR-16 and `B` on an HR-16B; so a dump tells the model and version | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=30)) |
| F5 | An Intel 8031 at 12 MHz runs everything; sound is Alesis's DM3AG chip reading two mask ROMs into a 16-bit PCM54 DAC widened to 18 bits by a resistor network | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=12)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp)) |
| F6 | Version 1.03 changed the self test's display from MMT-8 to HR-16, so the test code was shared with the MMT-8; 2.03 took the developers' names out of the software | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=26)); the shared code inferred |
| F7 | **The program EPROM is address-scrambled**: within every 256-byte page the low eight address lines are reversed (A0 with A7, A1 with A6, A2 with A5, A3 with A4); the page order is normal. A raw read of the chip disassembles to nothing useful and has no readable text; undone, 1.07 shows its version banner, menus and test screens. Undo it before disassembling and redo it before burning ([V3](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#V3)) | code; the same reordering is in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)'s `init_hr16` (reported) |
| F8 | 1.07's MIDI/UTIL list ends at 14 SONG LOOP: there is no SYSEX ENABLE item, which the later manual lists as function 15 | code ([S12](https://wiki.jamtronix.com/hr-16/menu-map/index.md#S12) documented) |

Related: [SR-16](https://wiki.jamtronix.com/sr-16/index.md), the next Alesis drum machine, on the same CPU and sound chip by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); [SR18](https://wiki.jamtronix.com/sr18/index.md), its successor; [TR-707](https://wiki.jamtronix.com/tr-707/index.md), another 1980s sample drum machine.

## Sources

[sources.md](https://wiki.jamtronix.com/hr-16/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
