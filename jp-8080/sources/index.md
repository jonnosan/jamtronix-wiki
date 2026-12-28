# Roland JP-8080: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, JP-8080 owner's manual, with MIDI implementation and chart | implementation version 1.00; PDF of May 2001 | [Roland](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf) | sockets, panel, edit groups, bulk dump, factory reset, every MIDI table |
| D2 | Roland, JP-8000 owner's manual | scanned, no text | [Roland](https://static.roland.com/assets/media/pdf/JP-8000_OM.pdf) | listed; not read |
| D3 | Roland, JP-8000 updates and drivers: operating system 1.05 (PC and Mac) | 2026 | [Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/) | that 1.05 is the latest, and an SMF |
| D4 | Roland, JP-8080 support documents | 2026 | [Roland](https://www.roland.com/us/support/by_product/jp-8080/support_documents/) | patch and performance lists; no update listed |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Origin | Used for |
|---|---|---|---|---|---|
| B1 | JP-8000 1.05 | 524,288 bytes (`0x80000`) | `d2c7f2ccf457553c5c05b2095a187f700e481c67a4bbde1ef793f5241f7d3061` | an owner's EPROM dump, shared in a collection of synth ROM dumps | the main read: boot, self-test, factory test, updater, MIDI handling, memory map |
| B2 | JP-8080 1.04 | 917,504 bytes (`0xE0000`) | `9d923096c708a48d7d468107708ec76c41f26271addc5108fbd124f7575b227a` | an owner's EPROM dump, shared in a collection of synth ROM dumps | cross-check of B1; the JP-8080's SysEx header, its Card and Input Test pages |

Both are plain images with no wrapper. No Roland JP-8080 OS file is known; no MAME set exists to check them against. Neither image is published here.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, H8 processor support | disassembly and decompilation of both builds with the H8S decoder, advanced mode, big-endian, which also decodes the H8/300H's code |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulators; JE-8086 ([jeLib](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)) runs the JP-8000 and JP-8080 programs on an emulated H8/3002 (an H8/300H core with H8/3002 peripherals) and bit-accurate ESP chips ([esp](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/esp)) |
| A2 | [The Usual Suspects: JE-8086 technical notes](https://theusualsuspects.io/technical/je8086) | models, voices, ESP counts |
| A3 | [giulioz, 39C3: From Silicon to Darude Sand-storm](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps) | the talk on reverse-engineering the TC170C140 ESP from die images and its test routines, and the JP-8000 emulator |
| A4 | [Hackaday: 39C3, Recreating Sandstorm](https://hackaday.com/2025/12/29/39c3-recreating-sandstorm) | write-up of the talk; the super saw's seven saws |
| A5 | [giulioz/je8086-web](https://github.com/giulioz/je8086-web) | the JP-8000 emulator in a browser (GPL-3.0) |
| A6 | [williamhayesyoung/jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin) | a JP-8080 plug-in that runs the owner's 1.04 image with a working front panel |
| A7 | [sd88me/mpc-vst-je8086](https://github.com/sd88me/mpc-vst-je8086) | JE-8086 as a plug-in on Akai MPC standalone units |
| A8 | [charlesvestal/schwung-je8086](https://github.com/charlesvestal/schwung-je8086) | JE-8086 for Ableton Move |
| A9 | [giulioz/dsp56300](https://github.com/giulioz/dsp56300) | giulioz's fork of the DSP56300 emulator library behind Gearmulator |
| A10 | [distrakt/WebMidiEditors](https://github.com/distrakt/WebMidiEditors) | browser patch editors over Web MIDI, a JP-8000 one among them |
| A11 | [DanCrg80/JuP-80x0v-Patch-Converter](https://github.com/DanCrg80/JuP-80x0v-Patch-Converter) | converts JP-8000 and JP-8080 patches for Arturia's software |
| A12 | [Wikipedia: Roland JP-8000](https://en.wikipedia.org/wiki/Roland_JP-8000) | years, the JP-8080's additions |
| A13 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no JP-8000 or JP-8080 entry, 28 Dec 2026 |
| A14 | [awesome-music-gear-firmware: Roland](https://github.com/Lapin/awesome-music-gear-firmware#roland) | the list's Roland heading: no JP entry, 28 Dec 2026 |
| A15 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's GPL v3 plug-in, built on [Gearmulator](https://github.com/dsp56300/gearmulator) (the same upstream, not a separate effort); its JP-8000 core (JE-8086) runs the JP-8000 program on the emulated H8/3002 and four ESP chips; not the JP-8080 |
| A16 | [ÜBERSAW](https://github.com/house-of-houses/ubersaw) | MIT Eurorack (Daisy Patch Init) implementation of the supersaw from the 39C3 reverse engineering: seven phase accumulators, an asymmetric detune table {0, 128, -128, 816, -824, 1408, -1440} |
