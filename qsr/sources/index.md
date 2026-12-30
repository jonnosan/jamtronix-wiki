# Alesis QSR: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, QSR reference manual | — | [soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/) | connections, modes, Global, cards, transfers, the MIDI chart, reinitialise and version keys |
| D2 | Alesis, QS6, 7, 8, R MIDI SysEx specification | 3 February 1997 | [jzemeocala/Alesis-Archive-Project](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/synthzoneftp-dump/QS8/Alesis-QS678R.txt) | the opcodes, packing, checksum and device inquiry |
| D3 | Alesis, QS Series Keyboards Service Manual | V1.00 | [jzemeocala/Alesis-Archive-Project](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/Alesis%20QS%20Service%20Manual.pdf) | the QSR self test (section 3.13) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | QSR 1.02 (April 22, 1997), the dump as read | 524,288 bytes | `f138ec4081c0710980a0e7813c648e630ed6b378ba1aa4b6701e34fbc8171d75` | a dump shared by an owner; MAME has no QSR set to check against |
| R2 | the same with every 16-bit word's bytes swapped (the image the CPU sees) | 524,288 bytes | `82aabc5a5fd9eb1aa760d16b8759db0f40de191403ee3127814b2155287ce48d` | made from R1 |

MAME names the QS7's 1.02 EPROM with its checksum in its
[driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp); Alesis never published an image.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 with the H8/500 module [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) | the 1.02 read |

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
