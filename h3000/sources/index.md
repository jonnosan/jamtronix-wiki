# Eventide H3000 family: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Eventide H3000 Ultra-Harmonizer manual | OS 2.x (with its "Version 2.X Enhancements" appendix) | [Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Manual.pdf) | panel, menus, MIDI, the dump requests, clearing memory, the family's models |
| D2 | Eventide H3000 service manual | undated; covers the S, B and SE models | [Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Service.pdf) | the architecture, every block's circuit, EPROM sets and jumpers, SELFTEST, modifications, resetting the OS |
| D3 | Eventide H3000 D/SX manual | undated | [Eventide](https://cdn.eventideaudio.com/uploads/2024/05/04252024113325-0001-1.pdf) | named only; not read in detail |
| D4 | Eventide, H3000 series page and timeline | current | [H3000 series](https://www.eventideaudio.com/products/rackmount/ultra-harmonizer/h3000-series), [timeline](https://www.eventideaudio.com/timeline/) | the models and their years |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | H3000-SE operating system 2.16 (SEROM1, a 27C512) | 65,536 bytes | `52f715a0747e218df2924c4dcf4150cf42c4861ca85b6c732fe31c5e52ad499e` | a dump shared by an owner; Eventide never published an image |

## Tools

Text extraction and OCR of the scanned manuals; arithmetic on the published dump-request bytes; Ghidra (6809) for R1.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) | an emulation of the whole H3000/H3500 board as an AU/VST3 plug-in (GPL-3.0): the 6809 brain with its page latch, NVRAM, LCD, keypad and MIDI ACIA, the three TMS32010 PELs on the global bus, delay memory and boot PROM descrambling, running the original OS 2.17 and effect EPROMs. The source of the memory map here |
| A2 | [true-hybrid-systems/hxxx-project](https://github.com/true-hybrid-systems/hxxx-project) | HXXX, a macOS controller for the H3000 and H3500 over MIDI (beta), tested with OS 2.17 |
| A3 | [saulclap/eventide-h3000-editor](https://github.com/saulclap/eventide-h3000-editor) | a web editor that sets parameters by NRPN, with per-algorithm parameter tables ([live page](https://saulclap.github.io/eventide-h3000-editor/)) |
| A4 | [Eventide forum: H3000 system exclusive format](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/) | owners' analysis of program dumps and NRPN behaviour; used for the dump layout and MIDI limits |
| A5 | [Eventide H3000 Factory](https://www.eventideaudio.com/plug-ins/h3000-factory/) | Eventide's own plug-in of the H3000's algorithms |
| A6 | [altstrument](https://altstrument.org/) and the [awesome firmware list](https://github.com/Lapin/awesome-music-gear-firmware) | neither lists firmware or a page for the H3000 family, as of 28 Dec 2026 |
| A7 | [Internet Archive: eventide-h3500-full-data](https://archive.org/details/eventide-h3500-full-data) | a third-party set of H3500 chip dumps: OS 2.17 (`OPSYS_2.17_ROM1.U53`, 64 KB), ROM 2 to 4, PEL PROMs and PALs; OS 2.17 also runs on H3000 units; not read here |
