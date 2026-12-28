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

None.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulators; Xenia ([xtLib](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib)) runs the Microwave II/XT OS on emulated MC68331, DSP56303 and panel PIC |
| A2 | [The Usual Suspects: Xenia technical notes](https://theusualsuspects.io/technical/xenia) | the Microwave II/XT chips, clocks, memory map, flash, DSP boot, voice expansion, SysEx sizes |
| A3 | [brandon-tallent/microwave-xt-tallent-edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) | Tallent Edition, an unofficial OS extension for the Microwave II, XT and XTk: a browser patcher for Waldorf's 2.33 update ([page](https://brandon-tallent.github.io/microwave-xt-tallent-edition/)) |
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
| A15 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's GPL v3 plug-in; its Microwave XT core runs the original OS on the dsp56300 emulator |
