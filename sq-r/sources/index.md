# Ensoniq SQ-R: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ensoniq, SQ-R musician's manual | 1.00 | [ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html) | contents, rear panel, System bank, cards, reinitialise |
| D2 | Ensoniq, SQ-1 Plus/SQ-2 musician's manual | 1.0 | [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/) | the family's MIDI chart, the operating-system size, the keyboards' reinitialise |
| D3 | Ensoniq, SQ-1 Plus/SQ-2 external MIDI specification | — | not found; Ensoniq posted it on request | — |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. MAME names the SQ-R 1.02 EPROM pair with its checksums in its
[driver](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp); Ensoniq never published an image.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) | the VFX, SD-1, EPS, SQ-1, SQ-R, SQ-2 and KS-32: memory map, chips, panel link; the SQ machines not working |
| A2 | [MAME es5506.cpp](https://github.com/mamedev/mame/blob/master/src/devices/sound/es5506.cpp) | the ES5505 (OTIS) and ES5506 |
| A3 | [MAME es5510](https://github.com/mamedev/mame/tree/master/src/devices/cpu/es5510) | the ES5510 (ESP) effects DSP |
| A4 | [JamesHagerman/Ensoniq-VFX-Transwave-Dump](https://github.com/JamesHagerman/Ensoniq-VFX-Transwave-Dump) | extracting the VFX's transwaves, the same platform's |
| A5 | [mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md) | the EPS's SysEx, with its virtual button press: the nearest documented relative |
| A6 | [soundprogramming.net: SQ-R](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/) | OS versions per model, specifications, the KSEdit editor for the SQ family |
| A7 | [Vintage Synth Explorer: SQ-R](https://www.vintagesynth.com/ensoniq/sq-R) | the three models, voices, effects |
| A8 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no SQ page |
| A9 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the list: no Ensoniq heading |
| A10 | [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) | Terminal SysEx browser for the SQ-R Plus (340 sounds, 80 presets, MULTI): documents that the SQ-R has no Bank Select and the group (Internal/ROM/Card A/Card B) is chosen by program changes 124-127 |
