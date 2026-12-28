# Casio FZ-10M

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Casio |
| I2 | Model(s) covered | the FZ-10M rack sampler. The FZ-1 keyboard (same design, expandable memory) and the FZ-20M rack (an FZ-10M with SCSI) are related models; most documents found are written for the FZ-1, so facts from them are marked where they are carried over |
| I3 | Firmware studied | none: no firmware image was read. Facts are from Casio's FZ-1 owner's manual, service manual and programmer's reference, MAME and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1987 (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [Vintage Synth Explorer](https://www.vintagesynth.com/casio/fz-1)) |
| I8 | Latest official firmware | ROM version B for the FZ-1 and FZ-10M, C ("hdd") for the FZ-20M, by MAME's dumps (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); no update list found |
| I9 | Program storage | Two 32 KB EPROMs, low and high byte, 64 KB (reported); whether they are socketed is not known ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V1)) |
| I10 | Update path | None found: no ROM loader, so new EPROMs [inferred]; Casio's extra software came as program files on floppy ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V4)) (documented) |
| I11 | Tools to start with | A disassembler for the NEC V50, 16-bit x86 (documented); the CPU ([hardware.md](https://wiki.jamtronix.com/fz-10m/hardware/index.md#P1)); [MAME's fz1](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp) driver, not yet working (reported); disk tools such as [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) (reported) |
| I12 | Hazards | A remote-load SysEx replaces memory with what follows (documented); [midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md#X1); the service manual's floppy check destroys the disk's contents ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#Q3)) (documented) |
| I13 | How a custom build gets in | A program file on floppy, loaded at `6000h` and run beside the ROM (documented); nothing is written, so a power cycle without the disk undoes it ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V4)) [inferred]; new EPROMs for the ROM program [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channel messages from the owner's manual; the SysEx data-transfer protocol from Casio's programmer's reference | [midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/fz-10m/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and I/O map from the service manual, MAME and [Rainer Buchty's pages](http://www.buchty.net/casio/); the FZ-10M's own board not seen | [hardware.md](https://wiki.jamtronix.com/fz-10m/hardware/index.md) |
| S4 | Boot and firmware update | a hidden System Tools menu at power-on and a diagnostic floppy (FZ-1 service manual); loadable program files; no OS update path | [boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk layout and file types reported; dump file kinds known | [file-formats.md](https://wiki.jamtronix.com/fz-10m/file-formats/index.md) |
| S6 | Menu map | modes and sub-modes from the FZ-1 owner's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/fz-10m/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Holding DISPLAY while switching on adds a System Tools item to the main menu** (floppy and LCD checks, ROM version shown); described in the FZ-1 service manual, not the owner's manual | documented (FZ-1); the FZ-10M's DISPLAY key reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); its power-on use there inferred |
| F2 | **The MIDI data-transfer protocol is documented by Casio** in a programmer's reference: `F0 44 02 00 7n` header, a remote command (`7F`) that makes the unit save, load, merge or verify, then open, data, OK, error and close messages with nibble-split data and checksums | documented |
| F3 | **The unit runs program files from disk** (file type 5, loaded at 6000h in CPU memory); Casio's optional software and the FZ-20M's hard-disk driver are such files | documented |
| F4 | Disks are 2HD, 80 tracks × 2 sides × 8 sectors of 1,024 bytes, interleave 3:1, with a name and allocation sector and two directory sectors of 32 files each | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| F5 | CPU is an NEC V50 (µPD70216) at 16 MHz with custom Casio and NEC gate arrays for sample addressing and timing | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
