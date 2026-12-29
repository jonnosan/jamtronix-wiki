# Yamaha TX81Z: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha TX81Z owner's manual (English) | 1987 | [Yamaha](https://usa.yamaha.com/files/download/other_assets/9/316769/TX81ZE.pdf); [Internet Archive](https://archive.org/details/TX-81Z_owners_manual) | modes, Utility, MIDI reception, SysEx format, remote switch |
| D2 | Yamaha TX81Z service manual | 1987; MIDI chart of 21 November 1986 | [Internet Archive](https://archive.org/details/TX-81Z_service_notes) | chips and parts, block diagram, test program, SysEx format |
| D3 | Yamaha service bulletins E-399, E-400, E-404, E-405, E-406, E-408, E-426, E-537 | May 1987 to July 1989 | [mgregory22.me](https://mgregory22.me/tx81z/files/TX81Z_Service_News.pdf); [Internet Archive](https://archive.org/details/Yamaha_TX-81Z_service_news) | every ROM version, its part number and fixes |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.6 (XB186J00) | 65,536 bytes | `ecd71519bd6d41a3b57cfdbd466133b3d30fedb933ca1acca93a5bb2d38f38de` | a dump shared by an owner; its SHA-1 `208a72c0dc615825c442240e520a6a3c5fe860ea` and CRC32 `ab9b7347` match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)'s 1.6 |

[MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) lists seven 64 KB builds, 1.0 to
1.6, with CRC and SHA-1. Yamaha never published an image.

## Tools

Text extraction and OCR of the scanned documents; Ghidra 12.2 with the community HC11 module (`HD6301:BE:16`) for the 1.6 image, checked against [raybellis/TX81Z](https://github.com/raybellis/TX81Z)'s disassembly.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's tx81z driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) | by AJR: the whole unit on an HD6303X core with the YM2414, LCD and panel; ROMs 1.0–1.6; marked imperfect sound only |
| A2 | [MAME's YM2414 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/ymopz.cpp) | the OPZ sound chip, built on ymfm |
| A3 | [aaronsgiles/ymfm](https://github.com/aaronsgiles/ymfm) | Aaron Giles's BSD-licensed Yamaha FM cores, OPZ (YM2414) included |
| A4 | [nukeykt/YM2414-LLE](https://github.com/nukeykt/YM2414-LLE) | a gate-level YM2414B emulator made from a die shot, integrated in [tildearrow/furnace](https://github.com/tildearrow/furnace) |
| A5 | [raybellis/TX81Z](https://github.com/raybellis/TX81Z) | Ray Bellis's disassembly of the firmware, split into code and data and reassembling with A09; memory map and port wiring |
| A6 | [alanmarcero/OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z) | a plug-in that runs the real ROM on an emulated HD63B03XP and YM2414 (via ymfm); its [architecture](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md) and [SysEx](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md) notes are read from version 1.6 |
| A7 | [mgregory22.me: TX81Z](https://mgregory22.me/tx81z/) and its [notes](https://mgregory22.me/tx81z/programmer/tx81z_notes.html) | Matt Gregory's TX81Z site: the version screen, the test program's reset, the greeting editor, the service bulletins |
| A8 | [mgregory22/tx81z-programmer](https://github.com/mgregory22/tx81z-programmer) | the TX81Z Programmer, a Windows editor (GPL-2.0) |
| A9 | [eclab/edisyn](https://github.com/eclab/edisyn) | Sean Luke's editor; its Yamaha 4-op module covers the TX81Z |
| A10 | [KnobKraft Orm: Yamaha_TX81Z adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Yamaha_TX81Z.py) | a librarian adaptation for the TX81Z |
| A11 | [plentyofnames/opshop](https://github.com/plentyofnames/opshop) | OP SHOP, a Web MIDI editor that recalls patches through the program change table and the remote switch ([live page](https://plentyofnam.es/opshop/)) |
| A12 | [layolayo/tx81z-clap](https://github.com/layolayo/tx81z-clap) | a Linux CLAP plug-in that edits the TX81Z over SysEx |
| A13 | [ngeiswei/deicsonze](https://github.com/ngeiswei/deicsonze) | a YM2414 software model (work in progress), from MusE; names the DX11 as the TX81Z's sibling |
| A14 | [cesaref/TX81Z](https://github.com/cesaref/TX81Z) | the examples of the ADC 2024 talk "Emulating the TX81Z", in Cmajor; ported to Faust in [sletz/faust-tx81z](https://github.com/sletz/faust-tx81z) |
| A15 | [gesellkammer/sc-tx81z](https://github.com/gesellkammer/sc-tx81z) | a SuperCollider model of the TX81Z |
| A16 | [gleb812/cs81z](https://github.com/gleb812/cs81z) | a Csound model; operator waveforms as tables in [jbeuckm/CSound-TX81Z](https://github.com/jbeuckm/CSound-TX81Z) |
| A17 | [BobanSpasic/MiniTX81z](https://github.com/BobanSpasic/MiniTX81z) | a bare-metal Raspberry Pi TX81Z engine on MiniDexed's base, using the YM2414 low-level emulation |
| A18 | [Wikipedia: Yamaha TX81Z](https://en.wikipedia.org/wiki/Yamaha_TX81Z) | history |
| A19 | [altstrument](https://altstrument.org/) and the [awesome firmware list: Yamaha](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) | neither lists firmware or a page for the TX81Z, as of 28 Dec 2026 |
| A20 | [masanaohayashi/vgm2syx](https://github.com/masanaohayashi/vgm2syx) | MIT Python script converting YM2151 voices from VGM/VGZ into TX81Z SysEx banks; encodes the operator ordering, the firmware's frequency lookup, output-level curve and algorithm-dependent carrier compensation |
