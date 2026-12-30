# Ensoniq SQ-R: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ensoniq, SQ-R musician's manual | 1.00, 1990 | [ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html); a scan | contents, rear panel, System bank, cards, reinitialise, the front-panel drawing (p. 1-6) |
| D2 | Ensoniq, SQ-1 Plus/SQ-2 musician's manual | 1.0 | [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/) | the family's MIDI chart, the operating-system size, the keyboards' reinitialise |
| D3 | Ensoniq, MIDI System Exclusive Implementation Specification (SQ-1 family) | 1.43 | not held here; transcribed by [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) | the header, message types and virtual buttons, as reported |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.02, lower EPROM | 65,536 bytes | `a6c89e2a91d72327a4b520d9ff36ca071a3c131bbf9f13f490475a36a3473642` | a dump shared by an owner; CRC32 matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) |
| R2 | 1.02, upper EPROM | 65,536 bytes | `52ac500f071bb3ae88dba64129c8eaf992334216630adb15b3a88b6f36ec4b89` | as R1 |

Ensoniq never published an image.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, built-in 68000 | the 1.02 read |
| T2 | `m68k-elf-objdump` (GNU binutils) | checking the type handlers in the raw code |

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
| A10 | [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) | Terminal SysEx browser for the SQ-R Plus: transcribes Ensoniq's SysEx specification v1.43, measures the virtual buttons on an SQ-R Plus, reads the SQ-R/32's OS 2.03 for its key map; documents that the SQ-R has no Bank Select and the group (Internal/ROM/Card A/Card B) is chosen by program changes 124-127 |
