# Roland U-220 and U-110: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, U-220 owner's manual, with its MIDI implementation | 1989 | [Roland](https://static.roland.com/assets/media/pdf/U-220_OM.pdf); [manualslib.com](https://www.manualslib.com/manual/693258/Roland-U-220.html) | the front panel drawing (p. 8, for [panel.json](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/u-220/panel.json)), the ROM Play demo songs; the SysEx facts are cited through the editors that implement it |
| D2 | Roland, U-220 service notes (89-10) and U-110 service notes (89-01) | 1989 | not linked; the U-220's initialise steps cited by [llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html), the U-110 map carried in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp) | test modes; the U-110 memory map |

Facts are paraphrased, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | U-220 1.02 (version text `U220 V1.02 90/02/16 1002` at `0x2845`) | 131,072 bytes | `e46221934f1cb7d194f9f496af71c94ce75971810a51c1b12f2ba8030eb35bac` | a dump shared by an owner; its SHA-1 `9d72b1688a173505b5e1c5ddac01efa78ee76c7f` matches MAME's `u220` 1.02 set ([roland_u20.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, `MCS96:LE:16` | the 1.02 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME roland_u20.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp) | by AJR: skeleton driver for U-110, U-20 and U-220; versions, chips, the U-110 map from the service notes |
| A2 | [Helge666/ostrich220](https://github.com/Helge666/ostrich220) | Ostrich 220, a U-220 emulator running its own firmware (archived; continued in [Helge666/ostrich-not-emu](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-220)); [U220-HARDWARE.md](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md): board, map, keys, effects DSP, SysEx |
| A3 | [Helge666/mame, branch u220](https://github.com/Helge666/mame/tree/u220) | the U-220 MAME driver with CPU, PCM chip and the IC25 mixer |
| A4 | [eliggett/emu110](https://github.com/eliggett/emu110) | Voltaire 110, by Elliott H. Liggett: a U-110 emulator on the original firmware, and the analyses Ostrich 220 builds on |
| A5 | [rjburrows/U220-Emulator](https://github.com/rjburrows/U220-Emulator) | an independent U-220 emulator on the original firmware (AU, VST3, standalone) |
| A6 | [rjburrows/U110-Emulator](https://github.com/rjburrows/U110-Emulator) | the same for the U-110 |
| A7 | [Edisyn, Roland U-110](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110) | by Sean Luke: patch editor and the reverse-engineered U-110 patch format |
| A8 | [Edisyn, Roland U-20 / U-220](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu220) | patch, timbre and drum editors for the U-220 |
| A9 | [Kowloyd/controlleru110](https://github.com/Kowloyd/controlleru110) | U-110 Command Center: editor, controller and librarian over RQ1/DT1 |
| A10 | [yuyoi/u110-romhex-studio](https://github.com/yuyoi/u110-romhex-studio) | builds SN-U110 PCM cards from WAV files; the card format, tested on a U-110, D-70 and Rhodes 660 |
| A11 | [yuyoi/esp32-maskrom-programmer](https://github.com/yuyoi/esp32-maskrom-programmer) | an ESP32 that writes card images to flash chips |
| A12 | [yuyoi/D70-Rosetta-Os](https://github.com/yuyoi/D70-Rosetta-Os) | a custom OS for the D-70, a sibling that reads the same cards |
| A13 | [llamamusic: U-20 battery replacement](https://llamamusic.com/u20/u-20_battery_replacement.html) | test-mode keys for the U-110, U-20 and U-220; Memory Initialize for the U-20 and U-220 |
| A14 | [Sweetwater: U-110 initialising](https://www.sweetwater.com/sweetcare/articles/roland-u-110-initializing-restoring-factory-settings/) | the U-110's factory-reset keys |
| A15 | [altstrument: U-220](https://altstrument.org/devices/roland-u-220) | the custom-firmware directory's page: the U-220 emulator |
| A16 | [altstrument: U-110](https://altstrument.org/devices/roland-u-110) | the U-110 page: its emulator and the card builder |
| A17 | [awesome-music-gear-firmware, Roland](https://github.com/Lapin/awesome-music-gear-firmware#roland) | no entry for these units |
| A18 | [dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html) | the SN-U110 cards: internal names, wave counts, the demo songs |
