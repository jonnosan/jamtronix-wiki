# Korg M1R: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Korg, M1R owner's manual (English) | 1988 | [soundprogramming.net](https://soundprogramming.net/synthesizers/korg/korg-m1r/) | panels, modes, Global functions, MIDI implementation, specifications |
| D2 | Korg, M1R owner's manual (Japanese) | Korg library, 2016 upload | [korg.com](https://www.korg.com/jp/support/download/manual/1/198/3164/) | the maker's own copy; listed for completeness |
| D3 | Korg, M1 owner's manual | — | [korg.com](https://cdn.korg.com/us/support/download/files/e223761dc7dee38a7c3c76983ddf2ea1.pdf) | the keyboard, for comparison |
| D4 | Korg, M1/PCM card list | — | [korg.com](https://cdn.korg.com/us/support/download/files/d2bc9ad55e2fec9e5084f522d230cd41.pdf) | which cards go together |
| D5 | Korg, M1 factory preload | — | [korg.com](https://www.korg.com/us/support/download/software/1/139/3374/) | the factory data as SysEx |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | M1R 1.06: IC23 high (880506) and IC32 low (880606), interleaved | 2 × 65,536 bytes; 131,072 interleaved | IC23 `206560a7e264832d4fc053124193588095fcfffd79516229e78251a1d2fefe8d`, IC32 `8668da03775fc85b386600c8148d32923566684359df280a1a5733b13534fcfd`, interleaved `9e7a803a71a5541b058014fefab8b47b5c08c57ab10ddd2a53b7ca84a1b145ce` | a dump shared by an owner; the chips' SHA-1s `30579364d224e8422941acd15b8c7cfc5ffc0e8d` and `6f0e4778edc48017dcd813c2688967e362c14328` match MAME's `korgm1r` set |

MAME lists the M1R 1.06 and M1R EX 1.12 EPROM pairs with their checksums in its
[driver](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp); Korg never published an image.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, `x86:LE:16:Real Mode` | the 1.06 read |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME korgm1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp) | M1, M1 EX, M1R, M1R EX and M1 Plus+1 drivers, not working: V50, the I/O map in comments, panel keys, EPROM sets |
| A2 | [tfraudet/za0](https://github.com/tfraudet/za0) | M1 emulator plug-in running OS Rev 19 on an emulated V50 with modelled sound chips; cards; the M1 only |
| A3 | [Lemus: Korg M1](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1) | M1 emulator in the Lemus plug-in set: MAME's V50 core and rebuilt TG, VDF and MDE chips |
| A4 | [luginf/Me-1-synth](https://github.com/luginf/Me-1-synth) | the M1 engine of [Michi71/PicoVintageSynthCollection](https://github.com/Michi71/PicoVintageSynthCollection) as a plug-in: a reimplementation, not a chip emulation; all 33 effects |
| A5 | [hsiboy/Korg-Librarian](https://github.com/hsiboy/Korg-Librarian) | early browser librarian for the M1's SysEx; notes on Korg's MIDI implementation |
| A7 | [Sweetwater: M1R and M1R EX initialising](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/) | power-on initialise and ROM check keys |
| A8 | [Syntaur forum: M1 self-test](https://forums.syntaur.com/t/does-the-korg-m1-have-a-self-test-diagnostic-mode/7941) | no self-test mode found in the M1 service manual |
| A9 | [altstrument: M1](https://altstrument.org/devices/korg-m1/) | the custom-firmware directory's page: no firmware, the za0 emulator and a librarian |
| A10 | [awesome-music-gear-firmware: Korg](https://github.com/Lapin/awesome-music-gear-firmware#korg) | the list's Korg heading; no M1 entry |
| A11 | [KnobKraft Orm Korg M1 adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Korg_M1.py) | working Python SysEx adaptation (Korg 0x42, M1 id 0x19; program, bank 0x1c/0x4c and all-data 0x50 dump request/response, generic device-detect) |
| A12 | [Korg-M1-Loader](https://github.com/jdowson/Korg-M1-Loader) | Arduino Mega sketch (MIT) that streams factory-reset SysEx to an M1; a code reference for sending a whole-memory dump with pacing |
| A13 | [korgutils](https://sourceforge.net/projects/korgutils/) | includes m1pcmcard2t, a converter from M1 PCM card data to the T-series format, plus tfloppylist/wav2t/tformat for T1/T2/T3 floppies (GitHub mirror kmi9000/korgutils is a stub, code is on SourceForge) |
| A14 | [dtech.lv, Korg chips](https://www.dtech.lv/techarticles_korg_dsps.html) | Korg's sound and effects chips, M1 to Radias: names, parts, sample rates, photos |
