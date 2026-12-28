# Waldorf Microwave: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Waldorf, Microwave system exclusive documentation | software 2.00 revision 00, 1 March 1994 | Microwave documentation set at [waldorfmusic.com](https://waldorfmusic.com/legacy-microwave/) | every Microwave I message, the button message, wave rules |
| D2 | Waldorf, Microwave SysEx documentation 1.0, and the 1.25 and 2.00 addenda | 1.0, 1.25, 2.00 | as D1 | version history of the messages |
| D3 | Waldorf, Microwave OS 2 manual, performance manual, programming manual | OS 2 | as D1 | listed; scanned without text, not read for this page |
| D4 | Waldorf, Microwave technical documentation and service information, with the digital-board schematic | undated (scanned 2008) | [polynominal.com](https://www.polynominal.com/site/studio/gear/synth/waldorf_microwave/waldorf_microwave-service-manual.pdf) | service mode, EPROMs, chips, the OS 2.0 board fix, outputs |
| D5 | Waldorf, Microwave 2 system exclusive specification | software 2.16 | Microwave II documentation set at [waldorfmusic.com](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/) | every Microwave II message, remote panel and display |
| D6 | Waldorf, MicroWave II, XT, XTk user's manual | OS 2.18 | as D5 | sockets, power, dumps, OS update, sound conversion |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Image | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| B1 | Microwave II/XT/XTk OS 2.33 update file | `mw2_xt_xtk_sys_v233.mid`, the file as issued: a standard MIDI file of SysEx, which arrives inside `System.zip` (SHA-256 `fdd794e51c864b919dc7529b49c4495f3d011c1bcfb221f4138c711457e63138`) | 172,029 bytes | `4960b839027ba96024ca3cd75fe7cddd066b16f277b5a4c72d9716c84a7cc882` | Waldorf's own update file, as Waldorf issues it for its legacy products |
| B2 | Microwave II/XT/XTk OS 2.33 (banner: compiled 28 January 2000) | the OS overlay for 0x100000, decoded from B1's SysEx ([boot-and-firmware.md](https://wiki.jamtronix.com/microwave/boot-and-firmware/index.md#update-file-format-microwave-ii)) | 128,600 bytes | `e0b6dfe976252d0cf34c002f99733c414aa5ccf41975b551279fb1fb29703ccc` | decoded from B1; the same SHA-256 as the stock overlay [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) publishes |

The Microwave I's EPROMs were not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | the 68331 code and the DSP56303 program |
| T2 | a decoder of our own for the update file, following [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition)'s browser patcher | the 5-to-4 unpacking of the SysEx packets |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulators; Xenia ([xtLib](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib)) runs the Microwave II/XT OS on emulated MC68331, DSP56303 and panel PIC; its boot entry agrees with the one read here |
| A2 | [The Usual Suspects: Xenia technical notes](https://theusualsuspects.io/technical/xenia) | the Microwave II/XT chips, clocks, memory map, flash, DSP boot, voice expansion, SysEx sizes |
| A3 | [brandon-tallent/microwave-xt-tallent-edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) | Tallent Edition, an unofficial OS extension for the Microwave II, XT and XTk: a browser patcher for Waldorf's 2.33 update ([page](https://brandon-tallent.github.io/microwave-xt-tallent-edition/)), written in 68k assembly; the most complete public reverse engineering of the II. Its patcher gave the update file's unpacking and its stock-OS interface file the 68331-to-DSP interface used here, and it publishes the stock overlay's SHA-256 |
| A4 | [altstrument: Microwave II / XT / XTk](https://altstrument.org/devices/waldorf-microwave-xt/) | the custom-firmware directory's page: stock OS 2.33, the update route, [Tallent Edition](https://altstrument.org/firmware/waldorf-microwave-xt/tallent-edition) |
| A5 | [eclab/edisyn: Waldorf Microwave](https://github.com/eclab/edisyn/tree/master/edisyn/synth/waldorfmicrowave) | Edisyn's editor for the Microwave I, sounds and multis |
| A6 | [eclab/edisyn: Waldorf Microwave XT](https://github.com/eclab/edisyn/tree/master/edisyn/synth/waldorfmicrowavext) | Edisyn's editor for the Microwave II, XT and XTk |
| A7 | [christofmuc/KnobKraft-orm: Waldorf MicroWave adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Waldorf_MicroWave.py) | librarian support for the Microwave I |
| A8 | [jeanette-c/mwsd](https://github.com/jeanette-c/mwsd) | shows the Microwave II/XT display on a computer with the documented display dump, made for blind users |
| A9 | [Szphynx/puxenia](https://github.com/Szphynx/puxenia) | Xenia on the Ableton Push 3 standalone; listed under Push 3 in [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#push-3-standalone) |
| A10 | [sd88me/mpc-vst-xenia](https://github.com/sd88me/mpc-vst-xenia) | Xenia as a plug-in for Akai MPC standalone units |
| A11 | [ScyllaHide/mwxt_notes](https://github.com/ScyllaHide/mwxt_notes) | collected notes and tricks for the Microwave II/XT |
| A12 | [Waldorf: Microwave 1 plug-in](https://waldorfmusic.com/microwave/) | the maker's software Microwave I, which Waldorf says is built on the original ASIC design and wavetables |
| A13 | [Wikipedia: Waldorf Music](https://en.wikipedia.org/wiki/Waldorf_Music) | model years, the OS 2.0 upgrade, hardware revisions |
| A14 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Waldorf heading, 28 Dec 2026; [puxenia](https://github.com/Szphynx/puxenia) appears under Ableton |
| A15 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's GPL v3 plug-in ([product page](https://www.discodsp.com/retromulator/)), built on [Gearmulator](https://github.com/dsp56300/gearmulator): its Microwave XT core is Gearmulator's Xenia, running the original OS |
| A16 | [mw1utils](https://sourceforge.net/projects/mw1utils/) | Microwave I tools: mw1cardlist, mw1wav, mw1userwaves, USERWAV4 (card listing, wave to/from WAV, user waves); GitHub mirror kmi9000/mw1utils is a stub |
