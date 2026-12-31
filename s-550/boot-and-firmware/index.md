# Roland S-550 and S-330: boot and firmware

## Firmware images

Two layers: a boot ROM on the board, and the system program on a floppy, loaded every time the unit is switched on.

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | S-550 boot ROM | 2.0.0, 16 KB, two identical PROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)); code (read, [R1](https://wiki.jamtronix.com/s-550/sources/index.md#R1); the EPROM's own string says MT25 ROM Ver 2.00, 11 Sep 1987) |
| V2 | S-330 boot ROM | 1.00 and 3.02, 2 × 8 KB EPROMs (even and odd bytes) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)) |
| V3 | S-550 system on disk | the two System Disks and a Utility Disk shipped with the unit, all three able to boot it; System Utility 1.13 for floppy use; the CD-5 system (disk SU-4), the last, with name entry, patch load, DC cut and S-50 conversion | documented ([manual](https://cdn.roland.com/assets/media/pdf/S-550_OM.pdf), [supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |
| V4 | S-550 SCSI systems | HD5-IF Hard Disk Utility and CD-5 CD-ROM Utility, both offered by Roland; owners report the HD5-IF 1.03 and CD-5 1.02 builds as buggy and recommend the CD-5 1.00 utility with SCSI | documented ([Roland's downloads](https://www.roland.com/us/support/general_apps_tools/)); reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| V5 | S-330 system on disk | 1.03, the last; System Boot Disk, Utility Disk and two sound disks | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)); reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| V6 | Sequencer systems | Director-S (SYS-503 for the S-50, SYS-553 for the S-550, SYS-333 for the S-330) replaces the sampler program with a sequencer one; early versions needed a dongle | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)); documented (the S-330 manual's Director-S chapter) |
| V7 | Image format | the whole 720 KB disk as a raw sector image (`.out`), the program in its first `0xFC00` bytes | reported ([s550util](https://github.com/giulioz/s550util), [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp)) |

Roland still publishes the S-550 system and SCSI utilities as `.out` files for its [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/)
tool: [S-550 System Utility 1.13](https://www.roland.com/us/support/by_product/all/general_apps_tools/06f1701a-5b2a-436b-825f-d2228896fb18/),
[S-550 CD-5 CD-ROM Utility](https://www.roland.com/us/support/by_product/all/general_apps_tools/9092ce79-0bb9-4e68-bc01-e11c8ef34ab8/)
and [S-550 HD5-IF Hard Disk Utility](https://www.roland.com/us/support/by_product/all/general_apps_tools/1e0d8e01-1b9f-4206-bdd0-ccac84a597b8/) (documented).

## Interesting strings

From the S-550 boot ROM 2.0.0 ([R1](https://wiki.jamtronix.com/s-550/sources/index.md#R1)); curated, not every string. Addresses are the image's own (it
sits at `0x0000`, [J3](#J3)). Screen texts are padded to 32 characters and ended by a `0xFE` byte; the monitor's banner
is wrapped in terminal escape codes (bold on, bold off), as it goes out on the serial port. The system program loads
from disk and is not in this image ([J6](#J6)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x3880 | version, date | MT25 ROM. Ver. 2.00  11 SEP/87 | the boot ROM's version and date ([V1](#V1)) |
| W2 | 0x3820 | version, credit, date | S-550 System   Ver. 1.00, Copyright   Roland, S-550  SYS. Ver-1.00  01 SEP/87 | a system version and copyright screen kept in the ROM; how it is used not traced (inferred: a start-up screen) |
| W3 | 0x3804 | loader | S550 MT25B | a short name ahead of the screen texts; MT25 is the ROM's own name for the board or project (inferred) |
| W4 | 0x2287 | debug | i8096 MT MONITER  Ver 0.2   [ ON LINE ] | the serial monitor's banner, naming the CPU ([B10](#B10), [midi-undocumented M1](https://wiki.jamtronix.com/s-550/midi-undocumented/index.md#M1)) |
| W5 | 0x2E33 | loader | Please Insert System Disk, Please Insert  S-550 Disk, Insert SYS DISK, Insert 550 DISK | the disk prompts at boot ([B11](#B11), [menu-map S1](https://wiki.jamtronix.com/s-550/menu-map/index.md#S1)) |
| W6 | 0x2C28 | errors | Disk Load Error..., Disk Load Error | a failed load of the system |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | At switch-on the boot ROM scans the keys to choose the controller: S-550 ten-key **1** = panel only, **2** = mouse, **3** = RC-100; S-330 **Left**, **Down**, **Right** for the same three. Held keys also switch the EXT CTRL port on | documented (S-550 manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp), [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) for the S-330 |
| B2 | With no key held, the choice saved on the system disk (Save SYS) is used; Roland's disks default to the mouse | documented |
| B3 | The display asks for the system disk; the program loads, then the sound data on the same disk into Block I; the unit then offers to load a second disk into Block II | documented |
| B4 | With a controller chosen but not plugged in, the panel keys do not work properly | documented |
| B5 | With the HD5-IF fitted, the S-550 looks for SCSI drives at start-up and can hang if a drive is not ready or the chain is wrongly terminated | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |
| B6 | The boot ROM's version can be shown: hold ten-key 1 at power-on, then follow a disk procedure the owner's page describes; the related W-30 shows its ROM version with F1 held at power-on | reported ([llamamusic.com](https://llamamusic.com/s50s550/DIY_page.html)) |
| B7 | The S-550's boot ROM has a serial debug monitor ([B10](#B10)). A hidden test mode in the system software is not documented. The S-50's designer reportedly left test modes in its system software (a retrigger test and a note-number display) | code (the monitor); reported ([llamamusic.com](https://llamamusic.com/s50s550/s50s550_updates_archive.html)) |
| B8 | In MAME built from current source (26 Dec 2026), Roland's System Utility 1.13 disk boots the S-550 to the PLAY screen and the panel buttons change pages; sound was not tried, and the 0.289 release stays on the title screen | reported ([ChipLuxury-EWA/roland-s50](https://github.com/ChipLuxury-EWA/roland-s50/tree/main/other-samplers)) |
| B9 | The related W-30 has a ROM monitor too: hold USER at power-on, and it talks serial through the MIDI sockets | reported ([slittorin/roland-w30-midi-serial](https://github.com/slittorin/roland-w30-midi-serial)) |
| B10 | **MT MONITER Ver 0.2**: at reset the boot ROM reads a panel input at `0xD80A`; when it reads `0xFE`, a key pattern held at power-on, the boot sets up the CPU's serial port and runs the monitor instead of asking for the disk. The monitor prints its banner and takes the one-letter commands of [M1](https://wiki.jamtronix.com/s-550/midi-undocumented/index.md#M1). Which keys give `0xFE` is not known | code; inferred (that `0xD80A` is the panel keys) |
| B11 | The rest of the boot: reset at `0x2080` jumps to the start-up at `0x2104`, which sets up the chips, then waits for a disk (Please Insert S-550 Disk) and loads the system into RAM. The interrupt vectors at `0x2000` point into RAM from `0x4008`, filled by the system program, and a table of jumps at `0x0100` gives the system program fixed entry points into the ROM's routines | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | A new system is a new system disk: write the `.out` image to a 720 KB double-density floppy with Roland's [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/), [OmniFlop](http://www.shlock.co.uk/Utils/OmniFlop/OmniFlop.htm), SDISKW or `dd` on a Mac or Linux | documented; reported ([llamamusic.com](https://llamamusic.com/s50s550/omniflop.html)) |
| U2 | A USB floppy emulator (Gotek with FlashFloppy or the factory firmware) can stand in for the drive | reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| U3 | Save SYS writes the current system with your controller and settings to a disk; Backup copies a system disk | documented |
| U4 | The boot ROM is never rewritten, so a bad disk cannot stop the unit booting from a good one | inferred |
| U5 | The S-550's SCSI board, HD5-IF, is no longer made; an owner has built a replacement | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)); reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |

## Ghidra quick start

For your own session on your own copy of the boot ROM 2.0.0 ([R1](https://wiki.jamtronix.com/s-550/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s-550/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | one chip's 16,384 bytes (both chips hold the same bytes); hash in [sources.md](https://wiki.jamtronix.com/s-550/sources/index.md#R1). A flat image, no unpacking | code |
| J2 | Language | Ghidra's `MCS96:LE:16:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x0000`–`0x3FFF`, the image (its first `0x100` bytes are the CPU's register file, not code); uninitialised RAM from `0x4000` to `0xBFFF`; I/O from `0xC000` ([hardware.md](https://wiki.jamtronix.com/s-550/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x2080`, which jumps to `0x2104`; the interrupt vectors at `0x2000`–`0x2011` point into RAM (`0x4008` up), so their handlers are not in this image; the chip configuration byte at `0x2018` | code |
| J5 | Where to start | the start-up `0x2104`, the monitor `0x2191` with its serial routines `0x22D0` (receive) and `0x22FF` (send), the jump table at `0x0100`, the print routine `0x3159`; I/O: the panel input `0xD80A`, the disk-wait sense `0xC200` | code |
| J6 | Traps | the system program is not in this image; it loads from disk into RAM, so most calls through the RAM vectors go nowhere here | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the S-330's boot ROM 3.02 changed from 1.00 |
| Q2 | Whether the S-550 and S-330 systems keep the S-50's hidden test modes |
| Q4 | Which keys held at power-on start the monitor ([B10](#B10)), and whether the S-330's and S-50's boot ROMs have it |
| Q3 | Which S-550 system versions existed between the shipped disks and 1.13 |
