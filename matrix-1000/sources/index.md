# Oberheim Matrix-1000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Oberheim, Matrix-1000 owner's manual | second edition, July 1988, part no. 950071 | [Audiofanzine scan](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf) | panel, modes, extended functions, test mode, reinitialisation, MIDI summary, SysEx opcodes and layouts, Identity Reply |
| D2 | Curtis, CEM3396 data sheet | June 1984 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/cem_3396_manual.pdf) | the voice chip (cited) |
| D3 | Tauntek, redrawn Matrix-1000 schematics | Rev 1.0, October 2015 | [untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/) | cited, not read |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Oberheim 1.11, the system EPROM (27C256); its sustain byte at `0xDE48` holds the factory value given by [sequencer.de](https://www.sequencer.de/syns/oberheim/Matrix1000.html), so it is unmodified | 32,768 bytes | `5bdb7f842479b10ddf1f781a6356baef8fc52df5fe3781fba1c74ed21e2a31c2` | a third-party archive of Matrix-1000 builds |
| R2 | GliGli 1.16, for the comparison only | 32,768 bytes | `dccc94aee2fdafc625e9658e3543416bf754a75fb6e43a81f92b55b9eee12c31` | the same archive |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, built-in 6809 | disassembling and decompiling 1.11, loaded at 8000, big-endian |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000) | CC BY 4.0 documentation of the hardware and a Ghidra analysis of 1.11: memory and I/O map, boot, MIDI parser, the tick engine, autotune and self-test, the packed patch format, Ghidra scripts |
| A2 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's plug-in; its Matrix-1000 core is a clean-room controller that needs no firmware, driving six CEM3396 models; the original EPROMs, if present, only fill banks 2 to 9 (GPL v3) |
| A3 | [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k) | MTRX-1K, a fork of an earlier Retromulator Matrix-1000 core with a patch editor; runs the original firmware 1.20 on an emulated 6809 board ([Synthtopia](https://synthtopia.com/content/2026/11/27/open-source-mtrx-1k-recreates-the-classic-oberheim-matrix-1000)) |
| A4 | [gligli/m1k-emu](https://github.com/gligli/m1k-emu) | GliGli's silent emulator of MIDI, keys, CVs, display and LEDs, for firmware work ([blog post](https://gliglisynth.blogspot.com/2014/08/matrix-1000-emulator.html)) |
| A5 | [GliGli: Matrix 1000 ROM-only upgrade v116](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html) | firmware 1.16: changes and installation |
| A6 | [GliGli: faster CPU and firmware mod](https://gliglisynth.blogspot.com/2014/08/new-synth-hacking-project-faster-cpu.html) | the HD63C09 at double clock, the MIDI loop change, turbo mode on + at power-on |
| A7 | [Tauntek: Matrix 1000 firmware update](http://www.tauntek.com/Matrix1000Firmware.htm) | Bob Grieb's 1.20: what is faster, ECO 1207, the reassign-rob byte |
| A8 | [Tauntek: code notes](http://www.tauntek.com/codeinfo.txt) | how the Matrix-6/1000 program updates voices and why parameter changes are slow; how 1.20 was made |
| A9 | [untergeek: Matrix-1000](https://www.untergeek.de/howto/oberheim-matrix-1000/) and [Brain Surgery](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/) | battery and reset, the version shown at power-on, sockets on the board, the CPU swap |
| A10 | [tensquaresoftware/matrix-control](https://github.com/tensquaresoftware/matrix-control) | SysEx editor for the Matrix-1000, 6 and 6R |
| A11 | [coffeeshopped/matrix-editor](https://github.com/coffeeshopped/matrix-editor) | Max patch editor for the Matrix-1000, 6 and 6R |
| A12 | [dirkk0/oberheim-matrix1000-editor](https://github.com/dirkk0/oberheim-matrix1000-editor) | browser editor ([page](https://dirkk0.github.io/oberheim-matrix1000-editor/)) |
| A13 | [denmakesmusic/ObieEditorMac](https://github.com/denmakesmusic/ObieEditorMac) | Mac editor |
| A14 | [christofmuc/MidiKraft-oberheim-matrix1000](https://github.com/christofmuc/MidiKraft-oberheim-matrix1000) | the Matrix-1000 adaptation of the [KnobKraft Orm](https://github.com/christofmuc/KnobKraft-orm) librarian |
| A15 | [christofmuc/bcr2000_for_oberheim_matrix1000](https://github.com/christofmuc/bcr2000_for_oberheim_matrix1000) | a BCR2000 controller template |
| A16 | [fredconte-code/matrix-6000](https://github.com/fredconte-code/matrix-6000) | firmware for the M-VAVE FM-1 after the Matrix-1000 and 6, not for this unit |
| A25 | [chlfeijao/CFMatrix-6000-MPC](https://github.com/chlfeijao/CFMatrix-6000-MPC) | a plug-in for standalone Akai MPCs after the Matrix-6 and 1000, adapted from the FM-1's Matrix 6000; not for this unit ([altstrument](https://altstrument.org/devices/akai-mpc-live/)) |
| A17 | [CMU: Matrix-6 SysEx](https://www.cs.cmu.edu/~eli/music/m6-sysex.html) and [patch format](https://www.cs.cmu.edu/~eli/music/m6-patch.html) | Eli Brandt's summary of the 1987 Matrix-6/6R MIDI specification |
| A18 | [youngmonkey: Matrix-1000 SysEx](http://www.youngmonkey.ca/nose/audio_tech/synth/Oberheim-Matrix1000.html) | parameter, source and destination tables |
| A19 | [Stereoping: Matrix programmer manual](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_Programmer_Matrix_Manual.pdf) and [1016R addendum](https://cdn.shopify.com/s/files/1/0024/2352/1341/files/Stereoping_1016R_Manual_Addendum_Oberheim_Matrix.pdf) | a hardware programmer's notes on the Matrix firmwares, including the Envelope 1 sustain fix in 1.16 |
| A20 | [Don Solaris: Matrix-1000 patch book](https://donsolaris.com/m1000/) | names for the factory patches |
| A21 | [altstrument: Matrix-1000](https://altstrument.org/devices/oberheim-matrix-1000/) | the custom-firmware directory's page: Tauntek 1.20, MTRX-1K, Dirk Krause's editor. The [awesome list](https://github.com/Lapin/awesome-music-gear-firmware) has no Oberheim entry (28 Dec 2026) |
| A23 | [Vintage Synth Explorer: Matrix-1000](https://www.vintagesynth.com/oberheim/matrix-1000), [Sound On Sound review](https://www.soundonsound.com/reviews/oberheim-matrix-1000), [Music Technology review](https://www.muzines.co.uk/articles/oberheim-matrix-1000/350) | overview and reviews |
| A24 | [MAME's Matrix-6 driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) | the 6 and 6R only; notes that the Matrix-1000 shares the family but has no driver |
| A26 | [Edisyn Oberheim Matrix 1000 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/oberheimmatrix1000) | open-source patch and global (OberheimMatrix1000Global) editors; an independent decode of the 1000 parameter map to compare with the page |
