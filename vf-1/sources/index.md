# BOSS VF-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | VF-1 Owner's Manual (image scan, 146 pp; the Speaker Modeling leaflet and the preset list at the back) | its MIDI chart is version 1.00, 31 Aug 1999 | Roland's file: https://static.roland.com/assets/media/pdf/VF-1_OM.pdf (listed on [BOSS's VF-1 support page](https://www.boss.info/us/support/by_product/vf-1/owners_manuals/)) | the panel, every page and menu, the MIDI chart, channel, omni, device ID, PC map, bulk dump and load, factory reset, specifications |
| D2 | VF-1 MIDI Implementation (56 pp) | version 1.10, 17 Apr 2000 | Roland's file: https://static.roland.com/assets/media/pdf/VF-1_MI.pdf | the SysEx conventions, the address map and every parameter and lookup table |
| D3 | VF-1 TurboStart (one page, Roland Corporation U.S.) | PDF of Dec 1999 | Roland's file: https://static.roland.com/assets/media/pdf/vf1ts_turbo.pdf | the quick reference; the algorithm count it gives |
| D4 | Roland Corporation U.S. readme for the SMF update | (c) 2000; a (c) 2001 copy has the same text | the owners' group archive: https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/1_Updates/5_Readme.txt | the update procedure, `Flash Update` and the version check at power-on, the file count |
| D5 | Roland Germany readme for the 1.13 update (German), in the 1.13 package | undated | not online; read beside the files of the archived package (B1–B15) | the update procedure, the file count, the screen during the update, that the update initialises the unit |
| D6 | [BOSS VF-1 product page](https://www.boss.info/us/products/vf-1/) | current | boss.info | specifications, processing word length |
| D7 | [BOSS VF-1 updates and drivers page](https://www.boss.info/us/support/by_product/vf-1/updates_drivers/) | checked 18 Dec 2026 | boss.info | that no update is offered today |
| D8 | [Sound On Sound review of the VF-1](https://www.soundonsound.com/reviews/boss-vf1) | Dec 2000 | soundonsound.com | the panel and display in use |
| D9 | [Ryan's VF-1 Editor Manual](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf) (27 pp) | v0.10.3, Sep 2011 | the owners' group archive | dump sizes and when the unit takes requests and writes |
| D10 | [BOSS VF-1 owners' group](https://synth-diy.org/yg-archives2/group/BOSSVF1/) (a Yahoo group, 2001–2019, archived by synth-diy.org) | archive index of 28 Apr 2026 | synth-diy.org | every *reported* fact, each linked to its thread where it is used |

## Firmware builds read

The fifteen files of the **1.13** update, from an archived copy of Roland Germany's 1.13 package, shared in a firmware
archive. Roland issued them, but no Roland download page for them survives, so no link is given; the hashes are
here so you can check a copy you obtain yourself. They were decoded and disassembled off line. There is no
`vf1-15.mid` (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)). The 1.10 and 1.12 sets were not read.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.13, `vf1-01.mid` | 138,828 bytes | `7b915faca2dbf92110735490fbb31aa2c4e2086239f8a078d6a4f896fe3da5d4` | as above |
| B2 | 1.13, `vf1-02.mid` | 138,828 bytes | `3f1a5f40d59c08a05fda7551ff85606424ce4e52ef56bb1afedd2c9cd29fb225` | as above |
| B3 | 1.13, `vf1-03.mid` | 138,828 bytes | `8ce646e74d38d1fdd28e1ef21f1f6ca98142bec5d3ee356a836b01b7ec16577e` | as above |
| B4 | 1.13, `vf1-04.mid` | 138,828 bytes | `a53ef5c7d5b3a8bd61f4c322284e5b917284382e8273d8488fd1aa38d69ad71c` | as above |
| B5 | 1.13, `vf1-05.mid` | 138,828 bytes | `f3880e78563577b7287595967e3fd7fbe6def5c98aab77221e715f8100f04afb` | as above |
| B6 | 1.13, `vf1-06.mid` | 138,828 bytes | `69f7a416ed83e52dc7450480d0fc98801f61835a0c3aeaa16be2d7ac610b6c09` | as above |
| B7 | 1.13, `vf1-07.mid` | 138,828 bytes | `71df8b526e7ba1f057367debd0634044469ef339ef4fded78abd121cb2cc49cd` | as above |
| B8 | 1.13, `vf1-08.mid` | 138,828 bytes | `a762d79886fdbac4245121124937febff86fe4d136456e282792ad45af9f951c` | as above |
| B9 | 1.13, `vf1-09.mid` | 138,828 bytes | `f2b3a9725932d0c431106c0422e0f5d65caec7fd5ab02e5bf6862f7690221e66` | as above |
| B10 | 1.13, `vf1-10.mid` | 138,828 bytes | `bee5a85afd1bd2324a6345b03163e80704dc16e8a86a341cc11643d820986b03` | as above |
| B11 | 1.13, `vf1-11.mid` | 138,828 bytes | `9e7b49331284471a7b6b44ca9de0d817996c2f163723ee818fc965294fa44eda` | as above |
| B12 | 1.13, `vf1-12.mid` | 138,828 bytes | `74579d9e44ef299ba4d3099c2901ae6516f91a228556eef148d1549f6de020bd` | as above |
| B13 | 1.13, `vf1-13.mid` | 138,828 bytes | `1b846bf0a33766285733ea03c9b46141e22f03374b341fa177e0ce0c0d19633b` | as above |
| B14 | 1.13, `vf1-14.mid` | 138,828 bytes | `6c8b3944dee23bdca1ab28494a649f56b8d2e6eb8a5017353cb4418b33b783c9` | as above |
| B15 | 1.13, `vf1-16.mid` | 138,828 bytes | `4ffaf81fe02c48a41a3aeed9b1684de72f8a5b5d597dfbfb6a653a2c6f9241f1` | as above |
| B16 | 1.13 flash image, assembled from B1–B15 (not published) | 1,048,576 bytes | `f5f70d7d0634c4d47dc761f36f46e9e3364b0f82ca1e805c26f01d52d4287d7b` | made here: the pieces joined by piece number, block 15 filled with `FF` ([J1](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#J1)) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small Standard MIDI File and SysEx reader (Python, standard library) | splitting the update files into messages, checking every checksum, decoding the nibbles and recomputing the check values; parsing a shared patch file |
| T2 | `pdftotext` and tesseract OCR | text of the MIDI Implementation and of the scanned owner's manual (checked against the page images where it mattered) |
| T3 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 with the H8 module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (release 1.1.0, `ghidra_12.2_PUBLIC_20261105_H8.zip`, SHA-256 `b089ee86f468398d2b09fe8bb3df07ba04daecc8e310e00dbf7ef913d7e8f563`), languages `h8_300h:BE:32:advanced` and `h8s:BE:32:advanced` | disassembling and decompiling the program: the SysEx parser and dispatch, the update loader, the power-on modes |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| R1 | [Ryan's VF-1 Editor](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/3_VF-1-Editor-MANUAL-0.10.3.pdf) (Windows, 2010–2011, versions 0.8–0.11; the link is its manual) | live editing of every algorithm by SysEx, patch requests, a 202-patch librarian; written for system 1.12. No source code published |
| R2 | [Emagic SoundDiver adaptations for the VF-1](https://synth-diy.org/yg-archives2/group/BOSSVF1/files) (versions 1.2 and 1.5, by owners' group members) | editor and librarian profiles for SoundDiver; 1.5 adds KEYBOARD MULTI |
| R3 | [Cakewalk instrument definition for the VF-1](https://synth-diy.org/yg-archives2/raw/BOSSVF1/files/16_VF1_Cakewalk.zip) (2002) | patch names by program change, for the factory PC MAP |
| R4 | [VF1Edit and a Japanese VF-1 editor](https://synth-diy.org/yg-archives2/group/BOSSVF1/files) (2001 and later) | basic patch editors, Windows only |

No public source code for the VF-1 was found: a search of GitHub repositories and code for the VF-1's name and SysEx
found nothing (18 Dec 2026). No earlier write-up of the update file format or of the power-on keys beyond Roland's
own readme was found.
