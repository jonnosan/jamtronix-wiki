# Roland S-550 and S-330

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the **S-550** (2U rack, 1987) and the **S-330** (1U rack, 1988): 12-bit samplers that load their operating system from floppy disk and are edited on a video monitor with a mouse. The S-10, S-50, S-220 and the W-30 workstation are related models and are mentioned only where they share a fact |
| I3 | Firmware studied | none read. The boot ROM versions and the OS disk versions here come from published sources: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) names S-550 boot ROM 2.0.0 and S-330 boot ROMs 1.00 and 3.02; Roland's own downloads give S-550 System Utility 1.13. No addresses in this folder are from a program image |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | S-550 and S-330 1987, the year Roland gives for both (documented: [Roland's S-330/550 supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)); for the S-330 an owner's site gives 1988 instead (reported: [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)), and its MIDI implementation is dated 12 Jun 1988 (documented) |
| I8 | Latest official firmware | S-550: the CD-5 system (disk SU-4), named the last S-550 system by Roland; S-550 System Utility 1.13 is the newest Roland still offers for download ([Roland](https://www.roland.com/us/support/by_product/all/general_apps_tools/06f1701a-5b2a-436b-825f-d2228896fb18/)). S-330: version 1.03 (documented: [Roland's supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |
| I9 | Program storage | OS on a 720 KB system floppy, loaded at every power-on (documented: [F1](#F1)); a 16 KB boot ROM starts it, two identical PROMs on the S-550 and two 8 KB EPROMs on the S-330 (reported: [V1](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#V1), [V2](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#V2), [P2](https://wiki.jamtronix.com/s-550/hardware/index.md#P2)); whether they are socketed is not known |
| I10 | Update path | a new system disk written from Roland's `.out` images (documented: [U1](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U1)); SDISK, OmniFlop or `dd` write it, and a Gotek floppy emulator can stand in for the drive (reported: [U2](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U2)); the boot ROM is never rewritten (inferred: [U4](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U4)) |
| I11 | Tools to start with | [MAME `roland_s50`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) for the whole unit, the S-550 marked not working (reported: [F4](#F4)); an Intel MCS-96 (8095) disassembler for the CPU (reported: [P1](https://wiki.jamtronix.com/s-550/hardware/index.md#P1)); [s550util](https://github.com/giulioz/s550util) and [rs12](https://github.com/dobbymoodge/roland-sampler-tools) for the disk images, which hold the program in their first `0xFC00` bytes (reported: [V7](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#V7)) |
| I12 | Hazards | SysEx DT1 or DAT writes overwrite patches, tones and waves without asking (documented: [X2](https://wiki.jamtronix.com/s-550/midi-documented/index.md#X2)); with the HD5-IF fitted, a SCSI drive that is not ready can hang start-up (documented: [B5](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#B5)); the boot ROM is never written, so a good disk always boots the unit (inferred: [U4](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U4)) |
| I13 | How a custom build gets in | a system floppy of your own, loaded like Roland's (inferred: [U1](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U1)); undone by booting a stock disk (inferred: [U4](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md#U4)); owner-written programs load this way on the related W-30 (reported: [F6](#F6)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the owner's manuals: Roland SysEx (`41`, model `1E` for both), one-way and handshake transfers, the address map's blocks; no MIDI sample dump standard | [midi-documented.md](https://wiki.jamtronix.com/s-550/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/s-550/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and the processor's memory map from [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp); I/O from the manuals | [hardware.md](https://wiki.jamtronix.com/s-550/hardware/index.md) |
| S4 | Boot and firmware update | boot ROM plus OS from disk; power-on keys for the controller; OS disk versions | [boot-and-firmware.md](https://wiki.jamtronix.com/s-550/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 720 KB disk layout and 12-bit sample packing, from [s550util](https://github.com/giulioz/s550util); the tools that read it | [file-formats.md](https://wiki.jamtronix.com/s-550/file-formats/index.md) |
| S6 | Menu map | the six modes and how they are entered, from the manuals; no script navigation | [menu-map.md](https://wiki.jamtronix.com/s-550/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The OS is not in ROM.** A small boot ROM loads the sampler program from a system disk at every power-on, then the sound data from the same disk; the OS and the sounds share one 720 KB floppy, the program filling the first 63 KB | documented ([S-550 owner's manual](https://cdn.roland.com/assets/media/pdf/S-550_OM.pdf)); reported ([s550util](https://github.com/giulioz/s550util)) |
| F2 | **A key held at power-on picks the controller**: on the S-550 ten-key 1 (panel only), 2 (mouse) or 3 (RC-100); on the S-330 Left, Down or Right. With no key held the choice saved on the disk is used | documented (S-550 manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp), [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) for the S-330 |
| F3 | **The whole memory is reachable over Roland SysEx**: model `1E`, 4-byte addresses, data sent as nibbles; patches, function and MIDI settings, tones and the raw wave banks, by one-way `11`/`12` or the handshake `40`–`4F` set. There is no MIDI sample dump standard | documented ([S-330 owner's manual](https://cdn.roland.com/assets/media/pdf/S-330_OM.pdf), [S-550 owner's manual](https://cdn.roland.com/assets/media/pdf/S-550_OM.pdf)) |
| F4 | **MAME emulates the family** (S-50, S-550, W-30, S-330): S-330 and W-30 run, S-50 and S-550 are marked not working; its driver is the best public description of the chips (an MCS-96 CPU, Roland's RF5C36 or SA-16 sampler chip, a TMS3556 video chip) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)) |
| F5 | **The disk format is public**: [Gary Murakami's rs12.h (1992)](https://github.com/giulioz/s550util/blob/master/rs12.h) and [s550util](https://github.com/giulioz/s550util) give the layout and the 12-bit packing; [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp) reads the `.out` images that Roland's [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/) writes | reported |
| F6 | The W-30 runs programs loaded the same way, and an owner wrote his own (a game, an 8096 assembler and disk tools: [hsiboy/roland-w30-tools](https://github.com/hsiboy/roland-w30-tools)); nothing like it is published for the S-550 or S-330 | reported |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s-550/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
