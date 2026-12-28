# Roland TR-909: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-909 Owner's Manual | Dec 1983 (a scan, 43 PDF pages; the MIDI implementation chart is PDF p.41) | [Roland's manual archive](https://cdn.roland.com/assets/media/pdf/TR-909_OM.pdf) | specifications (p.39), patterns and tracks (p.10–17, p.24–32), tape (p.19–23), cartridge (p.33), sync (p.34–36), EXT INST (p.37), MIDI (p.38), the chart |
| D2 | TR-909 Service Notes | first edition, 15 Jun 1984, 16 pp. | [attachment on the RE-909 build wiki](https://dsl-man.atlassian.net/wiki/download/attachments/1147636/Roland-tr-909-service-notes.pdf?version=1&modificationDate=1674386617727&cacheVersion=1&api=v2) | specifications (p.1), parts and ICs (p.2), block diagram (p.4), port table and circuit text (p.5–6), factory reload, version check and change information (p.7), CPU board and decoder (p.8), voicing board (p.11), jacks and cartridge (p.12–13), MIDI implementation (p.14–15), SysEx (p.16) |
| D3 | Roland Service Information No. 100236 | 6 Feb 1985 | [synthfool.com scan](http://www.synthfool.com/docs/Roland/Roland_Service_bulletins/Roland_TR-909_100236_02061985.gif) | the v1.0 → v4.0 update and its reason |
| D4 | M-16C / M-64C memory cartridge instruction sheet | — | [synthfool.com](http://www.synthfool.com/docs/Roland/Roland_M16C_M64C_Instructions.pdf) | the cartridge |
| D5 | TR-909: how to restore the factory settings | Roland support article | [support.roland.com](https://support.roland.com/hc/en-us/articles/201937699-TR-909-How-to-Restore-the-Factory-Settings) (answers scripts with 403; read from a search snippet only) | the power-on factory reload |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-909 program ROM **v1.0** (IC609) | 8,192 | `a072469e7448c4a6096e007297e0467233bbe8563c1d40ae4e43c48cd6834501` | a community dump; [MAME's ROM set](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) lists it as `tr909_v1.ic609` (SHA-1 `bcd754900574d1861034af8056574ffa77db3067`, CRC32 `bfb9682b`) |
| B2 | TR-909 program ROM **v4.0** (IC609) | 8,192 | `447998369992383e8e13748167f3bddcf597fd86ddaac7f65328ee8332bbbda3` | a community dump; [MAME's ROM set](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) lists it as `tr909_v4.ic609` (SHA-1 `b94374e2cd6b5a6c405da4fa7793c98c0a6015c4`, CRC32 `a9b45f30`). Two independent dumps are byte-identical |

Roland never issued these as files; they are EPROM or mask-ROM contents. The three voice PCM ROMs (HN61256P C42,
C43, C44) were not studied. No firmware image, decoded image, dump or factory pattern data is included in this
repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 | disassembly and decompilation of both images as a µPD7810 |
| T2 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) v1.1.0, UPD78XX module | the µPD7810 processor module for Ghidra |
| T3 | a small µPD7810 disassembler written for this read, from the opcode tables of [MAME](https://github.com/mamedev/mame) | an independent check of every Ghidra instruction |
| T4 | an instruction-level diff written for this read | the 44 v1.0 → v4.0 code regions |
| T5 | a bank decoder written for this read | decoding banks, `.syx` dumps and cartridge images into the layout in [file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md); rebuilding v1.0's factory-loader output; comparing them byte for byte |

## Prior art

Each was read, none was run.

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909) (AGPL-3.0; read at commit `808eb8c`) | an emulator that runs the real v1.0 and v4.0 ROMs on a model of the board, and the deepest public read: a firmware write-up ([firmware.md](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md), with a bank layout) and a research digest ([research.md](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md): the test cartridge, v1.0 drift when slaved, flam timing measured on a unit). Some labels used in our disassembly came from it; the facts here were read again from the code |
| R2 | [Jacquot-SFE/tr-909-analysis](https://github.com/Jacquot-SFE/tr-909-analysis) | annotated disassembly listings of v1.0 and v4.0 |
| R3 | [MAME's TR-909 driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) (skeleton, at commit `782b046`) | the memory map, the key matrix, the I/O latches, the ROM set and its hashes |
| R4 | [DDV 909 Librarian](https://sites.google.com/ddv.com/ddv-909-librarian) v1.52 | a SysEx bank-dump tool using the same opcodes and checksum; ships a factory `.syx` |
| R5 | [matrixsynth, "Roland TR-909 SysEx data patch tool" (2009)](https://www.matrixsynth.com/2009/11/roland-tr-909-sysex-data-patch-tool.html) | AudioRealism's `sysex909` and its 8,368-byte files |
| R6 | [matrixsynth, "Roland TR-909 with Ver 4 EPROM" (2008)](https://www.matrixsynth.com/2008/06/roland-tr-909-with-ver-4-eprom.html) | owners' comments on the v1, v2 and v4 ROMs |
| R7 | [R-Massive, the RZ-1 article](https://zine.r-massive.com/?p=4597) | the µPD7811 mode-pin table (MODE0/MODE1 high = ROM-less) |
| R8 | [Attack Magazine, interview with Atsushi Hoshiai](https://www.attackmagazine.com/features/interview/atsushi-hoshiai-the-man-behind-the-tr-909/) | who wrote the program, and the design team |
| R9 | [Addictive Instruments, Revolution 909](https://addictiveinstruments.fr/en/kits/1-revolution909.html) | an aftermarket replacement board (2024) with new firmware, keeping v1/v4 selectable |
| R10 | [MAME's µPD7810 family core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/upd7810/upd7810.cpp) | the CPU core the TR-909 driver uses (it models the µPD7811 too) |
| R11 | [Roland, TR-909 Software Rhythm Composer](https://www.roland.com/us/products/rc_tr-909/) | Roland's own plug-in recreation, modelled from units and circuit diagrams (ACB) |

On every other page, each of these is linked directly where it is mentioned.
