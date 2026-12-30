# Casio FZ-10M

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Casio |
| I2 | Model(s) covered | the FZ-10M rack sampler. The FZ-1 keyboard (same design, expandable memory) and the FZ-20M rack (an FZ-10M with SCSI) are related models; most documents found are written for the FZ-1, so facts from them are marked where they are carried over |
| I3 | Firmware studied | FZ-10M ROM version B (64 KB, two EPROMs interleaved), read off line in Ghidra as far as boot, MIDI and the SysEx receiver ([sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md#R1)); the other facts are from Casio's FZ-1 owner's manual, the FZ-1 and FZ-20M service manuals, the programmer's reference, MAME and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987 (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [Vintage Synth Explorer](https://www.vintagesynth.com/casio/fz-1)) |
| I8 | Latest official firmware | ROM version B for the FZ-1 and FZ-10M, C ("hdd") for the FZ-20M, by MAME's dumps (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); the FZ-10M's image shows `- ROM ver.[B] -` (code); no update list found |
| I9 | Program storage | Two 32 KB EPROMs, low and high byte, 64 KB (reported); whether they are socketed is not known ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V1)) |
| I10 | Update path | None found: no ROM loader, so new EPROMs [inferred]; Casio's extra software came as program files on floppy ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V4)) (documented) |
| I11 | Tools to start with | Ghidra's built-in x86 16-bit real mode, image loaded at F000:0000 (code); [quick start and labels](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#ghidra-quick-start); the CPU ([hardware.md](https://wiki.jamtronix.com/fz-10m/hardware/index.md#P1)); [MAME's fz1](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp) driver, not yet working (reported); disk tools such as [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) (reported) |
| I12 | Hazards | A remote-load SysEx replaces memory with what follows (documented); [midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md#X1); the service manual's floppy check destroys the disk's contents ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#Q3)) (documented) |
| I13 | How a custom build gets in | A program file on floppy, loaded at `6000h` and run beside the ROM (documented); nothing is written, so a power cycle without the disk undoes it ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#V4)) [inferred]; new EPROMs for the ROM program [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channel messages from the owner's manual; the SysEx data-transfer protocol from Casio's programmer's reference | [midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the SysEx receiver matches Casio's ID (code), the commands after it not decoded | [midi-undocumented.md](https://wiki.jamtronix.com/fz-10m/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and I/O map from the service manual, MAME and [Rainer Buchty's pages](http://www.buchty.net/casio/); the ROM's place, the boot and the MIDI serial unit checked in the code; the FZ-10M's own board not seen | [hardware.md](https://wiki.jamtronix.com/fz-10m/hardware/index.md) |
| S4 | Boot and firmware update | a hidden System Tools menu at power-on (FZ-1 and FZ-20M service manuals; its items in the FZ-10M program) and a diagnostic floppy; loadable program files; no OS update path; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk layout and file types reported; dump file kinds known | [file-formats.md](https://wiki.jamtronix.com/fz-10m/file-formats/index.md) |
| S6 | Menu map | modes and sub-modes from the FZ-1 owner's manual; rack panel drawn from the FZ-20M service manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/fz-10m/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Holding DISPLAY while switching on adds a System Tools item to the main menu** (floppy and LCD checks, ROM version shown); described in the FZ-1 and FZ-20M service manuals, not the owner's manual; the FLOPPY CHECK and LCD CHECK items are in the FZ-10M program | documented (FZ-1, FZ-20M); code (the items); on the FZ-10M untried, inferred |
| F2 | **The MIDI data-transfer protocol is documented by Casio** in a programmer's reference: `F0 44 02 00 7n` header, a remote command (`7F`) that makes the unit save, load, merge or verify, then open, data, OK, error and close messages with nibble-split data and checksums; the program's SysEx receiver matches the Casio ID, the commands after it not decoded | documented; code (the receiver) |
| F3 | **The unit runs program files from disk** (file type 5, loaded at 6000h in CPU memory); Casio's optional software and the FZ-20M's hard-disk driver are such files | documented |
| F4 | Disks are 2HD, 80 tracks × 2 sides × 8 sectors of 1,024 bytes, interleave 3:1, with a name and allocation sector and two directory sectors of 32 files each | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| F5 | CPU is an NEC V50 (µPD70216) at 16 MHz with custom Casio and NEC gate arrays for sample addressing and timing | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| F6 | **REMOTE MODE is the FZ's remote-control surface**: a menu item beside the dump devices (code) under which a computer, over MIDI or the 25-pin port, starts a save, load, merge or verify (documented); no key press or screen read is documented, and the item's dispatch in the code was not traced | documented; code |
| F7 | The ROM version B program is one 64 KB segment from two interleaved EPROMs, run from `F000:0000`; reset jumps to `F000:0650`, which sets up the V50's own units, MIDI on its serial port among them | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [filib.io](https://filib.io/posts/2026-05-31-notes-on-a-1987-samplers-firmware.html) for the FZ-1) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
