# Akai Z4 and Z8: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Z4/Z8 User Guide | version 1.0 was read; the archive copy's version was not checked | [Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN) | panel, ports, modes, specifications, file compatibility |
| D2 | Z4/Z8/MPC4000 MIDI System Exclusive Protocol Specification | — | copy at [manualmachine.com](https://manualmachine.com/akai/z4/14938661-protocol-specification) | not read; known through [watzo/aksy](https://github.com/watzo/aksy) |
| D3 | Z4/Z8 V1.20 addendum | V1.20 | copy at [manualmachine.com](https://manualmachine.com/akai/z4/27595352-120-addendum/) | the project compatibility note (excerpt only) |
| D4 | Z4/8 V1.45 OS update notes | V1.45 | copy at [manualmachine.com](https://manualmachine.com/akaï/z48/14938686-information-manual) | Roland and E-mu EIV CD-ROM reading (excerpt only) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No image was downloaded or read for this page.

## Tools

None: no tool was run for this page.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [watzo/aksy](https://github.com/watzo/aksy) | by Walco van Loon: a Python API for the Z4, Z8 and MPC4000 over USB, with about 500 SysEx functions, file transfers and the Aksui editor with an LCD view. The source of the SysEx tables here |
| A2 | [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) | browse a Z4's disks and copy files from Windows over USB; written from aksy's description, tried only on a simulator by its own account |
| A3 | [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools) | macOS file manager and EXS24-to-AKP converter for the MPC4000, on the same protocol |
| A4 | [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000) | lets Akai's ak.Sys run on 64-bit Windows over WinUSB; names the USB IDs, drivers and the LCD stream |
| A5 | [Sound On Sound: Akai Z8](https://www.soundonsound.com/reviews/akai-z8) | by Nicholas Rowland, July 2002: prices, Z4/Z8 differences, OS 1.10, the CPU |
| A6 | [Sonicstate: Z follows S for Akai's new samplers](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/) | the October 2001 announcement |
| A7 | [MAME's Akai notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) | the MPC4000's chips, for comparison |
| A8 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes `.akp`/`.akm`; [AKP notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_AKP_FORMAT.md) |
| A9 | [altstrument: Z4 / Z8](https://altstrument.org/devices/akai-z4-z8/) | the custom-firmware directory's page: no custom firmware, [watzo/aksy](https://github.com/watzo/aksy) only |
| A10 | [Aksui on SourceForge](https://sourceforge.net/projects/aksui/) | the graphical front end of [watzo/aksy](https://github.com/watzo/aksy) for the Z4, Z8 and MPC4000, as its own project |
