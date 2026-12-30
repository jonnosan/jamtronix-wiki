# Roland JV-880: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland JV-880 owner's manual | 1992; MIDI implementation 1.00 | [Roland](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf) | panel and connectors (p. 9-10), modes, Utility, SysEx and the address map, specifications |
| D2 | Roland JV-880 service notes | September 1992 | [Internet Archive](https://archive.org/details/Roland_JV-880_Service_Notes_1992) | parts list, the test mode and its keys |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | internal ROM (IC16), Roland R15199810 | 32,768 bytes | `aabfcf883b29060198566440205f2fae1ce689043ea0fc7074842aaa4fd4823e` | a dump shared by an owner; matches MAME's `jv880` internal ROM |
| R2 | IC17, version 1.01 | 262,144 bytes | `ed437f1bc75cc558f174707bcfeb45d5e03483efd9bfd0a382ca57c0edb2a40c` | a dump shared by an owner; matches MAME's `jv880` 1.01 set (CRC32 `5f19c95f`) |

Roland never published either image.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 with [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) | disassembly of both ROMs as one CPU-space image ([J1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#J1)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's roland_jv80 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) | a skeleton JV-880 driver, not working, no sound: memory map, gate array, ROM sets |
| A2 | [MAME's Roland GP device](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_gp.cpp) | the JV-880's sound chip |
| A3 | [nukeykt/Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) | a low-level emulator of Roland's H8/532 sound modules; runs the JV-880's firmware (support by giulioz) |
| A4 | [giulioz/jv880_juce](https://github.com/giulioz/jv880_juce) | a JV-880 plug-in on Nuked-SC55 with the original ROMs; its `mcu.cpp` gives the memory map used here |
| A5 | [giulioz/mini-jv880](https://github.com/giulioz/mini-jv880) | a bare-metal Raspberry Pi JV-880 on Nuked-SC55 |
| A6 | [gmcnaught/JV-880-MiSTer](https://github.com/gmcnaught/JV-880-MiSTer) | an FPGA core running the original firmware, checked against Nuked-SC55 |
| A7 | [eclab/edisyn](https://github.com/eclab/edisyn) | Sean Luke's editor: JV-880 patch, multi and drum editors |
| A8 | [KnobKraft Orm: Roland_JV80](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Roland_JV80.py) | a librarian adaptation for the JV-80 family |
| A9 | [charlesvestal/jv880-multisample](https://github.com/charlesvestal/jv880-multisample) | builds sampler instruments from JV-880 ROMs |

More related work, shared with the JV-1080, is in [jv-1080/sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md).
