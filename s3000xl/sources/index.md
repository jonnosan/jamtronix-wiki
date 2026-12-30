# Akai S3000XL family: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S2000/S3000XL/S3200XL MIDI system exclusive document | undated | transcription by Frank Neumann, 26 Jan 2002, on [lakai](https://lakai.sourceforge.net/docs/s2000_sysex.html); a scan in the [Internet Archive's S3000XL item](https://archive.org/details/S3000XLOM) | the multi messages, the eleven modes, program change |
| D2 | Akai S2800/S3000/S3200 and S1000 SysEx documents | undated | [lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html), [lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html) | the inherited sets |
| D3 | Akai S3000XL owner's manual | undated | [Internet Archive](https://archive.org/details/S3000XL_owners_manual) | listed; not read |
| D4 | Akai S2000 owner's manual | undated | [Internet Archive](https://archive.org/details/synthmanual-akai-S2000ownersmanual) | listed; not read |
| D5 | Akai S3200XL owner's manual | undated | [Internet Archive](https://archive.org/details/synthmanual-akai-S3200XLownersmanual) | listed; not read |
| D6 | Review: Akai S2000 | Sound On Sound, November 1995, Paul White | [soundonsound.com](https://www.soundonsound.com/reviews/akai-s2000) | specifications, options, OS loading |
| D7 | Review: Akai S3000XL | Sound On Sound, December 1995, Paul Ward | [soundonsound.com](https://www.soundonsound.com/reviews/akai-s3000xl) | specifications, effects, MIDI |
| D8 | Review: Akai CD3000XL | Sound On Sound, January 1997, Paul Ward | [soundonsound.com](https://www.soundonsound.com/reviews/akai-cd3000xl) | the CD3000XL, flash, SMF playback |
| D9 | Solving Akai sampler SCSI CD-ROM problems | Sound On Sound | [soundonsound.com](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems) | SCSI connectors |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | S3000XL OS 2.00, the whole ROM | 524,288 | `67917482d2a26163d8aee4de676ecbce4fd42859a3f6223c5442426998a086c5` | a dump shared by an owner; the same as [MAME's s3000xl set](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) (SHA-1 `ace009953aeccff4dfbee0ccfa091a0fea39a386`, CRC32 `26a00ddd`) |

The other builds named in [boot-and-firmware.md](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md) are as listed by others.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `x86:LE:16:Real Mode` | the read of R1 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) | by R. Belmont: S2000, S3000XL and CD3000XL emulation (marked not working), memory and I/O maps, ROM sets, wave memory test keys, how to make an S2000 boot disk |
| A2 | [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) | the voice chip's registers |
| A3 | [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) | a patched S2000 OS 2.00 with effects on the voice chip's delay line, and a [lab notebook](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md) of the hardware, the boot chip, the disk format and the stock SCSI remote, tried on an S2000 |
| A4 | [yuyoi/Akai-S2000-Rosetta-OS-Legacy](https://github.com/yuyoi/Akai-S2000-Rosetta-OS-Legacy) | the earlier floppy-only Rosetta OS |
| A5 | [LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL) | an extended S3000XL OS started from a SCSI disk image, made from the owner's OS 2.00 |
| A6 | [lentferj/s3ked](https://github.com/lentferj/s3ked) | a SysEx editor for the family, driven against an S3000XL with OS 2.00; its [notes](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) record every measurement |
| A7 | [michaelsanois/mesa2-research](https://github.com/michaelsanois/mesa2-research) | Akai's MESA II editor's SCSI traffic to an S2000 |
| A8 | [michaelsanois/s2000-bridge](https://github.com/michaelsanois/s2000-bridge) | sends programs from a Mac to an S2000 over a SCSI emulator |
| A9 | [Tuth/S3000XL-VST](https://github.com/Tuth/S3000XL-VST) | the MAME S3000XL emulation as a plug-in instrument; no ROMs included |
| A10 | [HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai](https://github.com/HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai) | a ReCycle bridge with untested S2000 and S3000XL profiles |
| A11 | [akaiutil](https://sourceforge.net/projects/akaiutil/) ([GitHub page](https://github.com/kmi9000/akaiutil)) | Klaus Michael Indlekofer's disk tool; lists the S2000, S3000XL, CD3000XL and S3200XL |
| A12 | [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) | Hiroyuki Ohsaki's format summary and tools |
| A13 | [pageorge/Akai-S3000-Floppy-Disk-Editor](https://github.com/pageorge/Akai-S3000-Floppy-Disk-Editor) | reads and writes S3000-format floppy images |
| A14 | [Wikipedia: Akai S3000XL](https://en.wikipedia.org/wiki/Akai_S3000) | models, options |
| A15 | [altstrument: S3000 / S3000XL](https://altstrument.org/devices/akai-s3000/) and [S2000](https://altstrument.org/devices/akai-s2000/) | no custom firmware for the S3000XL; the S2000 page lists [Rosetta OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS), [Rosetta OS Legacy](https://github.com/yuyoi/Akai-S2000-Rosetta-OS-Legacy) and [Akai CD ISO Maker](https://github.com/yuyoi/AKAI-CD-ISO-MAKER) |
| A16 | [yuyoi/AKAI-CD-ISO-MAKER](https://github.com/yuyoi/AKAI-CD-ISO-MAKER) | builds, reads and exports S1000, S2000 and S3000 sample CDs; not yet tried on hardware by its author |
| A17 | [lakai](https://lakai.sourceforge.net/) | Frank Neumann's Linux tools for exchanging data with Akai samplers; hosts the SysEx transcriptions in D1 and D2 |
| A18 | [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) | a MAME-based plug-in (AU, VST3) whose machines include the S2000, S3000, S3000XL and CD3000XL |
| A19 | [stevereaver/S3000XL-VST3](https://github.com/stevereaver/S3000XL-VST3) | a CMake fork of [Tuth/S3000XL-VST](https://github.com/Tuth/S3000XL-VST); no ROMs included |
| A20 | [martincurkovic/akaiutil-gui](https://github.com/martincurkovic/akaiutil-gui) | a Qt front end for [akaiutil](https://sourceforge.net/projects/akaiutil/) |
| A21 | [dialtr/akai-fs](https://github.com/dialtr/akai-fs) | a FUSE file system for Akai disks, built on [akaiutil](https://sourceforge.net/projects/akaiutil/) |
| A22 | [kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode) | Klaus Michael Indlekofer's tool for the S1000 and S3000 DAT backup format |
| A23 | [oletizi/audio-tools](https://github.com/oletizi/audio-tools) (archived; continued in [oletizi/ol_dsp](https://github.com/oletizi/ol_dsp)) | TypeScript S3000XL program, keygroup and sample header structures generated from a written specification |
| A24 | [Akainoid](https://atariuptodate.de/en/15510/akainoid) | an Atari ST editor for S-series samples, programs and multis, mainly for the S3000XL |
| A25 | [egasimus/dawless](https://github.com/egasimus/dawless) | a viewer and editor for S3000XL binary formats, among other instruments' |
| A26 | [michaelsanois/recycle2-akai-s2000-research](https://github.com/michaelsanois/recycle2-akai-s2000-research) | Same author as the already-linked mesa2-research: static analysis of ReCycle 2's S2000 SCSI path. Concrete: 6-byte CDBs with MODE 09, SEND 0C, STATUS 0D, RECEIVE 0E; STATUS returns a 3-byte big-endian available count |
| A27 | [S3000XL-VST](https://github.com/Tuth/S3000XL-VST) | GPLv3 VST3/AU that runs the user's own S3000XL firmware in headless MAME 0.288 (panel from MAME artwork, UART MIDI, ten outputs, working A/D sampling); no ROMs included |
