# Akai S1000 family: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S1000 owner's manual | version 2.0 | [Internet Archive](https://archive.org/details/synthmanual-akai-s1000-owners-manual-v2.0) | listed; not read for these pages |
| D2 | Akai UK, S1000 version 2.0 software notes | 1989 | [Internet Archive](https://archive.org/details/s-1000-software-update-features) | what 2.0 added, OS on disk, boot rules, MIDI additions |
| D3 | Akai S1000 MIDI system exclusive document | undated | transcription by Frank Neumann, 25 Jan 2002, on [lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html); scan on the [Internet Archive](https://archive.org/details/Akai_S1000_SysEx_format) | SysEx messages and encoding (read in the transcription) |
| D4 | Akai S1100 service manual | undated | [Internet Archive](https://archive.org/details/akai_S1100_SERVICE_MANUAL) | specification, hardware test mode, parts list |
| D5 | Akai S1100 service notes | undated | [Internet Archive](https://archive.org/details/Akai_S1100_service_notes) | listed; not read |
| D6 | Akai S1000 brochure | undated | [Internet Archive](https://archive.org/details/Akai_S1000_brochure) | listed; not read |
| D7 | Review: Akai S3000 and S2800 | Sound On Sound, March 1993, David Mellor | [muzines.co.uk](https://www.muzines.co.uk/articles/raising-the-standard/10525) | the planned S1000/S1100 update for S3000 disks |
| D8 | Solving Akai sampler SCSI CD-ROM problems | Sound On Sound | [soundonsound.com](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems) | SCSI connector types |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | S1000 OS 4.40: IC9 (even bytes) | 65,536 | `7041837277f600850a9eee224d4c9f3747c27223c2add8ed644a7d9fe440766f` | a dump shared by an owner |
| R2 | S1000 OS 4.40: IC10 (odd bytes) | 65,536 | `7572eeb797ff69dd99c115b879d6f7b31c91040e45a96531cf53c317f69cada9` | the same |
| R3 | the two interleaved, as read ([J1](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#J1)) | 131,072 | `40f2f24ffc12a982726540b9df8697f719c20be7ee95943dc297ef4d7a6cef9c` | made from R1 and R2 |

The image has no version text; 4.40 is the name on the dump's files (inferred). The other builds named in
[boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md) are as listed by others.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `x86:LE:16:Real Mode` | the read of R3 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) | by Devin Acker: a preliminary emulation of the S1000, S1000PB and S1100; memory and I/O map, key matrix, ROM sets (marked not working) |
| A2 | [MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp) | the ITP-L6009 and FLR-L6009 voice chips, partly verified |
| A3 | [lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html) | Frank Neumann's transcription of Akai's SysEx documents, a floppy note and a Linux SCSI library ([source](https://sources.debian.org/src/lakai/0.1-3/lakai.c/)) |
| A4 | [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced) | a patched OS 4.40 with more MIDI control, and SysEx and samples over SCSI tried on an S1000 |
| A5 | [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay) | an alternative OS, patched from 4.40, that makes the S1000 a delay unit |
| A6 | [HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai](https://github.com/HardwareSecurityModule/recycle-scsi-wifi-piscsi-akai) | a bridge from ReCycle to an S1000 over SCSI, through a Raspberry Pi |
| A7 | [akaiutil](https://sourceforge.net/projects/akaiutil/) | by Klaus Michael Indlekofer: reads, writes and formats S900, S1000 and S3000 disks and images; WAV conversion |
| A8 | [kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode) | the same author: decodes the S1000/S3000 DAT backup format |
| A9 | [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/) | by Hiroyuki Ohsaki: disk tools over SCSI and the [format summary](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) used here |
| A10 | [akaifs](https://aeb.win.tue.nl/linux/fs/akaifs/akaifs.html) | a Linux kernel module for S1000, S2000 and S3000 media; credits Paul Kellett's format notes |
| A11 | [lentferj/s3ked](https://github.com/lentferj/s3ked) | a terminal editor over SysEx for the family, with [hardware notes](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) |
| A12 | [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md) | the S2000's disk layout, shared with the S1000 floppy |
| A13 | [KVR forum thread on Akai interpolation](https://www.kvraudio.com/forum/viewtopic.php?t=628777) | the interpolation in the S1000's voice chip |
| A14 | [Wikipedia: Akai S1000](https://en.wikipedia.org/wiki/Akai_S1000) | models, dates, options |
| A15 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes S1000 and S3000 volumes in disk and CD-ROM images |
| A16 | [martincurkovic/akaiutil-gui](https://github.com/martincurkovic/akaiutil-gui) | a Qt front end for [akaiutil](https://sourceforge.net/projects/akaiutil/): S900, S1000 and S3000 disk images |
| A17 | [chlorid/a_file_explorer](https://github.com/chlorid/a_file_explorer) | a web front end for [akaiutil](https://sourceforge.net/projects/akaiutil/): images, partitions, volumes and files of S900, S950, S1000, S1100 and S3000 |
| A18 | [dialtr/akai-fs](https://github.com/dialtr/akai-fs) | a FUSE filesystem for S900, S1000 and S3000 disks, built from [akaiutil](https://sourceforge.net/projects/akaiutil/) (alpha) |
| A19 | [yuyoi/AKAI-CD-ISO-MAKER](https://github.com/yuyoi/AKAI-CD-ISO-MAKER) | builds and reads S1000, S2000 and S3000 sample CDs; reading is reported tested, writing not |
| A20 | [juanpc2018/Akai-S1000-Project](https://github.com/juanpc2018/Akai-S1000-Project) | an owner's collection of S1000 information, toward a recreation |
| A21 | [reales/retromulator](https://github.com/reales/retromulator) | a plug-in whose "Akai S1000" is a sample engine that loads Akai disk images, not the S1000's firmware |
| A22 | [altstrument: S1000](https://altstrument.org/devices/akai-s1000/) | the custom-firmware directory's page: no custom firmware listed, one CD tool |
| A23 | [VinSamLib](https://github.com/lentferj/VinSamLib) | GUI librarian that reads E-mu E4B/EIII/ESI-32, Kurzweil KRZ and Akai S1000/S3000 content with its own parsers and builds loadable images |
