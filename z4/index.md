# Akai Z4 and Z8

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai Professional |
| I2 | Model(s) covered | Z4 and Z8 rack samplers, one OS and one user guide for both (documented). The Z8 has eight Q-Link knobs, a detachable front panel and the effects and S/PDIF boards fitted; the Z4 has four knobs and takes those boards as options (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)). The MPC4000 shares their SysEx and USB protocol (reported: [watzo/aksy](https://github.com/watzo/aksy)) and is mentioned only |
| I3 | Firmware studied | none read. Written from the Z4/Z8 User Guide version 1.0 and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | announced October 2001 (reported: [Sonicstate](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/)); reviewed in July 2002 with OS 1.10 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| I8 | Latest official firmware | OS 1.45, which added Roland and E-mu EIV CD-ROM reading; the newest found (documented: Akai's V1.45 update notes, copy at [manualmachine.com](https://manualmachine.com/akaï/z48/14938686-information-manual), seen in an excerpt) |
| I9 | Program storage | Flash ROM holding the OS (documented); the chip is not identified ([U1](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md#U1), [P2](https://wiki.jamtronix.com/z4/hardware/index.md#P2)) |
| I10 | Update path | Akai's ak.Sys over the rear USB port works as an OS updater (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)); the update file's format is not known ([U2](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Not known: no OS image has been read; [watzo/aksy](https://github.com/watzo/aksy) drives about 500 SysEx functions over USB, screen read included, and [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) moves files (reported, [A1, A2](https://wiki.jamtronix.com/z4/sources/index.md#A1)) |
| I12 | Hazards | SysEx clears memory and deletes samples or files on disk, without asking (reported: [watzo/aksy](https://github.com/watzo/aksy), [D1 to D3](https://wiki.jamtronix.com/z4/midi-documented/index.md#D1)); `06 10 01` locks the panel until unlocked by SysEx ([R1](https://wiki.jamtronix.com/z4/menu-map/index.md#R1)); `20 01` restarts an S5000, untried here ([U4](https://wiki.jamtronix.com/z4/midi-undocumented/index.md#U4)); whether a boot loader survives a failed update is not known |
| I13 | How a custom build gets in | Not known: the update file's format is open; so is whether a boot loader survives a failed update ([Q1, Q2](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md#open-questions)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the user guide's MIDI features, and Akai's SysEx specification as encoded in [watzo/aksy](https://github.com/watzo/aksy); the specification itself was not read | [midi-documented.md](https://wiki.jamtronix.com/z4/midi-documented/index.md) |
| S2 | Undocumented MIDI | a screen read over USB, reported by two projects; nothing else found | [midi-undocumented.md](https://wiki.jamtronix.com/z4/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and option boards from the guide; the CPU only as reported | [hardware.md](https://wiki.jamtronix.com/z4/hardware/index.md) |
| S4 | Boot and firmware update | flash OS, update routes and versions, reported | [boot-and-firmware.md](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | FAT16/FAT32 disks; the S5000/S6000's `.akp`, `.akm` and `.wav` | [file-formats.md](https://wiki.jamtronix.com/z4/file-formats/index.md) |
| S6 | Menu map | the mode keys, from the user guide; a script can press keys and, over USB, read the screen (reported) | [menu-map.md](https://wiki.jamtronix.com/z4/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A remote front panel in the SysEx set**: key hold and release, data wheel, Q-Link values, typed keys and even a click at a screen position (section `2C`); over USB the 248 × 60 screen can be read as well | reported ([watzo/aksy](https://github.com/watzo/aksy), the commands and the screen read) |
| F2 | The SysEx set has a **front-panel lock-out** (`06 10`); a script that sets it can leave the panel locked | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| F3 | The CPU is an Intel StrongARM, by the review; the part number was not found | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| F4 | The Utilities MEMORY page has a user memory test; no hidden test or service mode was found in any source | documented |
| F5 | It loads S1000, S3000, S5000/S6000 and E-mu EIII files, and from OS 1.45 Roland and E-mu EIV CD-ROMs | documented; documented (1.45, excerpt) |
| F6 | No floppy drive: USB host port for USB floppy, hard disk and CD-ROM drives, a USB keyboard for names; SCSI and an internal IDE bay | documented |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/z4/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
