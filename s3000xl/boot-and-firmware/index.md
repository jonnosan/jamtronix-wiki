# Akai S3000XL family: boot and firmware

## Firmware images

No image was read for these pages, and no copy issued by Akai was found online.

| ID | Model | Version | Where it lives | Tag |
|---|---|---|---|---|
| V1 | S3000XL | 1.06, 1.50, 2.00 | a 512 KB ROM | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| V2 | CD3000XL | 2.00 | a 512 KB ROM | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| V3 | S2000 boot ROM | "ver 1.0" and "ver 1.5" in MAME; the service manual's parts list names "S2000 V1.02" | a 32 KB EPROM, IC12 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V4 | S2000 OS | 2.00, the last; no other version listed | a file named `OS`, type `0x63`, 256 KB, on floppy or hard disk | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V5 | S3200XL | not stated; it has the XL's 4 Mbit system ROM | — | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V6 | OS 2.00 | carries the internal number `0x11` (17) in the S2000's file, and an S3000XL reports `00 11` in STAT | — | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)); the same number, inferred |

The S2000's OS image has no plain 8- or 16-bit checksum, ends in about 159 symbol names, and holds the SCSI inquiry text and a
set of flash-card messages (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | S2000: the 32 KB boot chip runs at `F800:0000`, copies itself to RAM, and waits on the LCD's busy flag (it hangs with no LCD fitted) | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| B2 | S2000: it loads the first 256 KB of the OS file to `5000:0000`, copies it to 0 and jumps to `0:0050`; no checksum check was found. Loading from floppy takes about 30 seconds | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| B3 | S2000: the OS can be saved to a hard disk (GLOBAL, the format page, then SAVE, System) and then starts from it with no floppy in the drive; it searches for an Akai SCSI disk at start-up | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| B4 | S3000XL: with no OS floppy in the drive, a disk OS at SCSI ID 5 starts in place of the ROM's; tried with ROM 1.50 | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| B5 | The OS reads the memory boards' identity at start-up, as on the S3000 ([S3000 family](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#boot-sequence)) | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

### Hidden modes

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | S2000: hold PAGE UP while switching on | wave memory test | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K2 | S3000XL, CD3000XL: after booting, MARK/# and NAME together (every LED lights), then +/< | wave memory test | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K3 | S3200XL | not described; probably as K2 | inferred |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **S2000**: the OS comes from a floppy (or a saved copy on a hard disk) at each start, so an update is a new OS disk. Akai's stock OS 2.00 is the last | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| U2 | **XL models**: replace the 512 KB ROM, or start a disk OS (B4). Nothing writes to the ROM, so removing the disk returns the stock OS | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| U3 | **LA S3000XL** ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)): an extended OS made in the browser from the owner's OS 2.00 (a disk the unit saved its OS to, or a 512 KB ROM image), written as a hard-disk image for a SCSI emulator at ID 5. Adds a record page with rates from 7 to 44.1 kHz and 4 to 16 bits, zone setting from a MIDI keyboard, hit detection, printed reverb and delay | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| U4 | **Rosetta OS** ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS); older floppy-only version [yuyoi/Akai-S2000-Rosetta-OS-Legacy](https://github.com/yuyoi/Akai-S2000-Rosetta-OS-Legacy)): a patch kit for the owner's S2000 OS 2.00 floppy, booted from a floppy emulator. Effects on the voice chip's delay line without an EB16, a lab SysEx, 64 KB of extra code loaded after boot, and with added hardware a colour screen and a phone panel over SCSI | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)) |
| U5 | Hardware: SIMMs, FMX008 flash, EB16 effects, IB304F filter, IB208P outputs and digital I/O (S2000) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), [Wikipedia](https://en.wikipedia.org/wiki/Akai_S3000)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the XL's ROM decides between its own OS and a disk OS: by version, or whenever a disk OS is found |
| Q2 | What changed between 1.06, 1.50 and 2.00 |
| Q3 | Whether the S2000's boot chip can start an OS from a flash card |
