# Akai Z4 and Z8: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Z4/Z8 User Guide | version 1.0 was read; the archive copy's version was not checked | [Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN) | panel, ports, modes, specifications, file compatibility |
| D2 | Z4/Z8/MPC4000 MIDI System Exclusive Protocol Specification | — | copy at [manualmachine.com](https://manualmachine.com/akai/z4/14938661-protocol-specification) | not read; known through [watzo/aksy](https://github.com/watzo/aksy) |
| D3 | Z4/Z8 V1.20 addendum | V1.20 | copy at [manualmachine.com](https://manualmachine.com/akai/z4/27595352-120-addendum/) | the project compatibility note (excerpt only) |
| D4 | Z4/8 V1.45 OS update notes | V1.45 | copy at [manualmachine.com](https://manualmachine.com/akaï/z48/14938686-information-manual) | Roland and E-mu EIV CD-ROM reading (excerpt only) |
| D5 | Akai MPC4000 Service Manual | 54 pp., undated | [ManualsLib](https://www.manualslib.com/manual/773397/Akai-Mpc4000.html) | the CPU board shared with the Z8: its chips, CPLD decoding, boot ROM and ROM card, the test mode and the Boot Overwrite loader |
| D6 | Intel SA-1110 Developer's Manual | 278240-003, June 2000 | [bitsavers](https://bitsavers.mirrorservice.org/components/intel/ARM/SA-111x/278240-003_SA-1110_Developers_Manual_200006.pdf) | the CPU's fixed memory map and boot bank |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Models | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| B1 | OS 1.45 (internal date 30 Apr 2003) | Z4 and Z8, one image | 4,194,304 bytes | `ae56bc9525cbe220d0bf2dfe84f566d0b6bef3765ce3233cedce0574bafbd22a` | a community firmware collection |

The image itself is not published or linked here.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), its built-in ARM module (`ARM:LE:32:v4`), image loaded at `0x0` | disassembly and decompilation of OS 1.45: the layout, the updater, the start-up check, the ak.Sys USB code and the SysEx entry |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [watzo/aksy](https://github.com/watzo/aksy) | by Walco van Loon: a Python API for the Z4, Z8 and MPC4000 over USB, with about 500 SysEx functions, file transfers and the Aksui editor with an LCD view. The source of the SysEx tables here |
| A2 | [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) | browse a Z4's disks and copy files from Windows over USB; written from aksy's description, tried only on a simulator by its own account |
| A3 | [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools) | macOS file manager and EXS24-to-AKP converter for the MPC4000, on the same protocol |
| A4 | [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000) | lets Akai's ak.Sys run on 64-bit Windows over WinUSB; names the USB IDs, drivers and the LCD stream |
| A5 | [Sound On Sound: Akai Z8](https://www.soundonsound.com/reviews/akai-z8) | by Nicholas Rowland, July 2002: prices, Z4/Z8 differences, OS 1.10, the CPU |
| A6 | [Sonicstate: Z follows S for Akai's new samplers](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/) | the October 2001 announcement |
| A7 | [MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) | the MPC4000's chips, among them the voice LSI's part number and the USB function controller |
| A8 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes `.akp`/`.akm`; [AKP notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_AKP_FORMAT.md) |
| A9 | [altstrument: Z4 / Z8](https://altstrument.org/devices/akai-z4-z8/) | the custom-firmware directory's page: no custom firmware, [watzo/aksy](https://github.com/watzo/aksy) only |
| A10 | [Aksui on SourceForge](https://sourceforge.net/projects/aksui/) | the graphical front end of [watzo/aksy](https://github.com/watzo/aksy) for the Z4, Z8 and MPC4000, as its own project |
| A11 | [MPC-Forums: MPC4000 tips thread](https://www.mpc-forums.com/viewtopic.php?p=1191959) | owners quoting the MPC4000 service manual on the Boot Overwrite loader, and an account of a jig for the boot block |
