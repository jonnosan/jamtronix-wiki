# Alesis SR-16

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the SR-16 drum machine, made from 1990 and still made. Its predecessor is the [HR-16](https://wiki.jamtronix.com/hr-16/index.md), its successor the [SR18](https://wiki.jamtronix.com/sr18/index.md) |
| I3 | Firmware studied | none read. Version 1.04 named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); the reference manual's example shows 1.00 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1990, still in production (documented: [Alesis, company timeline](https://www.alesis.com/company)) |
| I8 | Latest official firmware | 1.04 is the newest build [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names (reported); that it was the last, and fits only early socketed units, is a seller's claim (unverified); no date found |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Alesis documents: channel and modes, notes and two note maps, clock, song position, program change to drum sets, and four kinds of SysEx dump; the SysEx bytes are not documented | [midi-documented.md](https://wiki.jamtronix.com/sr-16/midi-documented/index.md) |
| S2 | Undocumented MIDI | the dump format and model byte are unpublished; the [HR-16](https://wiki.jamtronix.com/hr-16/index.md)'s documented command set is a lead, untried | [midi-undocumented.md](https://wiki.jamtronix.com/sr-16/midi-undocumented/index.md) |
| S3 | Hardware and memory map | from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp): the HR-16's 80C31 and DM3AG, a 64 KB program, 32 KB of battery RAM | [hardware.md](https://wiki.jamtronix.com/sr-16/hardware/index.md) |
| S4 | Boot and firmware update | a reset key combination and the version page; EPROM swaps on early units | [boot-and-firmware.md](https://wiki.jamtronix.com/sr-16/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what each backup moves; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/sr-16/file-formats/index.md) |
| S6 | Menu map | all four function menus page by page, from the reference manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sr-16/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The SR-16 loads any SR-16 SysEx it is sent, at any time: it stops playback and selects song 99 when done. A whole memory dump, one user pattern, one drum part or one drum set can be sent; so a computer can replace memory without anyone at the panel | documented ([SR-16 reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)) |
| F2 | **PLAY + ERASE held at power-on**, for three seconds, clears memory and reinitialises; FILL in the Backup menu shows the software version | documented ([reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)) |
| F3 | Same CPU and sound chip as the HR-16: an 80C31 at 12 MHz and the DM3AG, with a 64 KB program and two 512 KB sample ROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| F4 | Program changes 0–49 select user drum sets, 50–99 the preset drum sets, 100–127 user sets 0–27; in multi-drumset mode a program change also picks which group of ten sets the notes reach | documented ([reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)) |
| F5 | MIDI Thru does not pass clock: with clock in and out both on, the SR-16 makes its own clock from what it receives | documented ([reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)) |

### SR-16 and SR18 compared

| ID | Item | SR-16 | [SR18](https://wiki.jamtronix.com/sr18/index.md) | Tag |
|---|---|---|---|---|
| X1 | Released | 1990 | 2008 | documented ([Alesis](https://www.alesis.com/company)); SR18 from [its folder](https://wiki.jamtronix.com/sr18/index.md) |
| X2 | Processor | 80C31 with the DM3AG sound chip | Analog Devices Blackfin, sound in software | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)); SR18 code |
| X3 | Sounds | over 230 drums, 12 pads | drums, percussion and bass | documented |
| X4 | Storage | tape and SysEx dumps | SysEx dumps | documented |
| X5 | Firmware updates | EPROM swaps | over MIDI | inferred; SR18 documented |
| X6 | SysEx beyond dumps | none documented | a set-any-parameter command, found in the code | documented; SR18 code, tried on a unit (its [midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) |
| X7 | Reset at power-on | PLAY + ERASE | see [SR18 power-on keys](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md) | documented |

## Sources

[sources.md](https://wiki.jamtronix.com/sr-16/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
