# Alesis QSR: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, QSR reference manual | — | [soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/) | connections, modes, Global, cards, transfers, the MIDI chart, reinitialise and version keys |
| D2 | Alesis, QS series SysEx specification | — | not found online; read here only through [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control) | the opcodes |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. MAME names the QS7's 1.02 EPROM with its checksum in its
[driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp); Alesis never published an image.

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61) | hardware-level QS6.1 emulator plug-in: clean-room H8/510, the SG, FX and keyscan ASICs, the LCD; the [hardware notes](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md) give the memory map, registers and FX microcode |
| A2 | [peatlabs/project-q](https://github.com/peatlabs/project-q) | QEngine (player, editor, librarian and emulation) and QForge (card building and burning) for the QS series and QSR; [serial cable notes](https://github.com/peatlabs/project-q/blob/main/serial/README.md) |
| A3 | [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control) | browser control app for the QS series over Web MIDI, implementing the QS SysEx opcodes |
| A4 | [jzemeocala/PatchWertk-QS](https://github.com/jzemeocala/PatchWertk-QS) | patch tool for the QuadraSynth series |
| A5 | [MAME qs.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp) | a QS7 skeleton: the H8/510, its clocks and the 1.02 EPROM; no sound |
| A6 | [MAME h8500](https://github.com/mamedev/mame/tree/master/src/devices/cpu/h8500) | H8/500 CPU cores, the H8/510 among them |
| A7 | [Vintage Synth Explorer: QSR](https://www.vintagesynth.com/alesis/qsr) | overview, release year, relation to the QS7 and QS8 |
| A8 | [soundprogramming.net: QSR](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/) | specifications, the manual |
| A9 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no QS-series page |
| A10 | [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis) | the list's Alesis heading; no QS-series entry |
