# Yamaha TG77: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha, TG77 owner's manual, three parts | — | [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/) | panels, modes, Utility, cards, outputs |
| D2 | Yamaha, TG77 MIDI Data Format | — | [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/) | SysEx headers, bulk dumps, parameter change, program-change modes |
| D3 | Yamaha, manual library | — | [yamaha.com](https://usa.yamaha.com/support/manuals/index.html) | lists both documents |
| D4 | Yamaha, synth chronology: TG77 | — | [yamaha.com](https://usa.yamaha.com/products/contents/music_production/synth_chronology/modal/modal_tg77.html) | the maker's product page |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | program 1.02 | 262,144 bytes | `f390e4cc006aa5f98a359ac89e6b345df2413a1dc3e6b34ec7b8b2d6dd23d418` | a dump shared by an owner; no MAME set to check it against |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra with [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) (`H8:BE:16:H8520Max`) | the 1.02 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77) | editor and librarian for the SY77, SY99 and TG77, with notes on the SysEx formats |
| A2 | [chriswareham/sy77](https://github.com/chriswareham/sy77) | SY77 editor in Java, unfinished |
| A3 | [abudd1094/TG77_Interface](https://github.com/abudd1094/TG77_Interface) | Max for Live interface for the TG77 |
| A4 | [wohali/sy99_8mbex](https://github.com/wohali/sy99_8mbex) | an 8 MB expansion board for the SY99 |
| A5 | [Yamaha Musicians: a not-totally-dead TG77](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/) | the CPU part, the program EPROMs and their jumpers, the buffers, the battery |
| A6 | [Yamaha Musicians: SY77 reset question](https://yamahamusicians.com/forum/threads/sy77-reset-question.8001/) | an SY77 test-menu key combination |
| A7 | [Sound On Sound, Feb 1990: SY77, the power behind the buttons](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757) | the SY77's boards, chips, OS versions, AFM and AWM2 |
| A8 | [Sound On Sound: Yamaha SY77](https://www.muzines.co.uk/articles/yamaha-sy77/5737) | review |
| A9 | [soundprogramming.net: TG77](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/) | Yamaha chip part numbers, specifications, the manuals |
| A10 | [MAME h8500](https://github.com/mamedev/mame/tree/master/src/devices/cpu/h8500) | H8/500 CPU cores, the H8/532 among them, with a disassembler |
| A11 | [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) | an H8/500 processor module for Ghidra |
| A12 | [nukeykt/Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) | a working H8/532 emulation, for Roland's SC-55 |
| A13 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no TG77, SY77 or SY99 page |
| A14 | [awesome-music-gear-firmware: Yamaha](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) | the list's Yamaha heading; no SY77-family entry |
| A15 | [dtech.lv, Yamaha chips](https://www.dtech.lv/techarticles_yamaha_chips.html) | Yamaha's own names for the SY77's sound chips, among hundreds of others |
