# Roland D-110: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, D-110 owner's manual | 1988 | [roland.com](https://static.roland.com/assets/media/pdf/D-110_OM.pdf) | panel, modes, cards, data transfer, the Roland exclusive frame, MIDI tables |
| D2 | Roland, D-110 service notes | first edition, June 1988 | [soundprogramming.net](https://soundprogramming.net/synthesizers/roland/roland-d-110/) | parts list, chip roles, test mode, version display keys, change information |
| D3 | Roland, D-110 product support page | — | [roland.com](https://www.roland.com/global/support/by_product/d-110/owners_manuals/) | where the manual is published |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.06 (version string " D-110  ver1.06   Apr.  5, 1988" at `0x2206`) | 32,768 bytes | `497172915d5464772dab5243f7e8e33c7c419696d1220129b086bd084c744351` | a dump shared by an owner; its SHA-1 `73b155fb0a8adc2362e73cb0803dafba9ccfb508` and CRC32 `3dd5b6e9` match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)'s 1.06 |

MAME also names 1.01 and 1.10 with their checksums; Roland never published an image.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://ghidra-sre.org/), built-in `MCS96:LE:16` | the 1.06 read: receive path, exclusive parser, test-mode strings |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11) | custom OS built from the owner's own 1.10 dumps; maps of IC19 and IC15, chip and socket notes, an MCS-96 assembler, disassembler and simulator |
| A2 | [yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom) | decodes the wave ROMs and the wave table; flash in place of the mask ROMs; a GUI wave editor |
| A3 | [MAME roland_d10.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) | D-10 and D-110 drivers, not working and silent: CPU, banks, panel, LCD, card; builds 1.01–1.10 |
| A4 | [MAME roland_mt32.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mt32.cpp) | the MT-32 and CM-32L, the same CPU family and LA32 |
| A5 | [munt/munt](https://github.com/munt/munt) | emulates the MT-32, CM-32L and LAPC-I, including the LA32 and reverb; not the D-110 |
| A6 | [nukeykt/Nuked-MT32](https://github.com/nukeykt/Nuked-MT32) | low-level MT-32 emulation: MAME's MCS-96 core, the LA32 from a die photo, the reverb chip from a decap |
| A7 | [MAME roland_d50.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d50.cpp) | the D-50 and D-550, the LA family's larger synth |
| A8 | [Synthworks editors](https://thedigitallifestyle.com/w/TDL-editors.html) | browser editors and librarians, a D-110 one among them |
| A9 | [sfryers/MT32Editor](https://github.com/sfryers/MT32Editor) | editor for the MT-32 family's SysEx, the nearest relative of the D-110's |
| A10 | [altstrument: D-110](https://altstrument.org/devices/roland-d-110/) | the custom-firmware directory's page: both Rosetta projects |
| A11 | [awesome-music-gear-firmware: Roland](https://github.com/Lapin/awesome-music-gear-firmware#roland) | the list's Roland heading; no D-110 entry |
| A12 | [Sweetwater: D-110 initialising](https://www.sweetwater.com/sweetcare/articles/roland-d-110-initializing-restoring-factory-settings/) | the factory-restore keys |
| A13 | [Vintage Synth Explorer: D-110](https://www.vintagesynth.com/roland/d-110) | overview |
| A14 | [gmcnaught/synthcores: MT-32 core](https://github.com/gmcnaught/synthcores/tree/main/cores/mt32) | an FPGA (MiSTer) second-generation MT-32: the 8098 CPU, LA32 and reverb, checked against Nuked-MT32 instruction for instruction and sample for sample; not the D-110 |
| A15 | [Ostrich 32](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-32) | a plug-in MT-32, CM-32L and CM-32LN in [Helge666/ostrich-not-emu](https://github.com/Helge666/ostrich-not-emu), on gearmulator's 88emu: the unit's firmware with the LA32 and reverb emulated; not the D-110 |
| A16 | [D-110 to CM-32L ROM patch](https://github.com/richb93/d-110_to_cm-32l_patch) | bspatch binary patch that adapts the CM-32L v1.02 control firmware to run on a modified D-110: gate-array, reverb-return and audio routing changed so sound stays on the stereo Mix outs, 16x2 LCD init |
