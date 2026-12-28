# Clavia Nord Rack 2: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Clavia, Nord Lead 2 user manual (covers the Nord Rack 2) | OS version 1.0, print edition 1 | [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads) | sockets, panel, Shift functions, MIDI implementation and SysEx, cards |
| D2 | Clavia, Nord Lead 2X user manual | v1.0, edition 1.1 | [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads) | the 2X's ten banks in SysEx |
| D3 | Nord Keyboards, Nord Lead 2 legacy downloads page | 2026 | [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads) | OS 1.06 as the last, its date, the chip replacement |
| D4 | Nord Keyboards, Nord Lead 2X legacy page | 2026 | [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads) | years made, 20 voices, final OS 1.00 |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Image | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| B1 | Nord Lead 2X and Nord Rack 2X OS 1.00 (the version string in the image) | the whole 512 KB ROM as a raw image (no packing or encryption); the OS, the boot and bootstrap loader code, and both DSP programs | 524,288 bytes | `5256d2ebe23c39ef01590a78e2f9718ae3d356394f9a82f476ffecc302282f63` | an owner's dump of the ROM, shared in a public archive |

The Nord Lead 2 and Rack 2's OS (1.06 the last) was not obtained, and was not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | the 68331 code, with the OS relocated to RAM as the boot code places it |
| T2 | a DSP56300 disassembler | the two DSP programs, extracted from the ROM |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulators; Nodal Red 2x ([n2xLib](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)) runs the Nord Lead 2X OS on emulated MC68331 and two DSP56362 |
| A2 | [Gearmulator: Nord Lead 2x firmware SysEx analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md) | disassembly of the 2X OS: boot, memory map, the MIDI and SysEx handlers, undocumented message types, protected system bytes |
| A3 | [The Usual Suspects: Nodal Red 2x technical notes](https://theusualsuspects.io/technical/nodalred2x) | chips, clocks, memory map, EEPROM, ROM signature, SysEx sizes |
| A4 | [MAME nordlead.cpp](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp) | skeleton driver for the Nord Lead 2X (not working): memory map and ROM; notes the original Nord Lead's DSP56002 |
| A5 | [christofmuc/KnobKraft-orm: Clavia Nord Lead adaptation](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Clavia_Nord_Lead.py) | librarian support for the Nord Lead 1, 2 and 2X, with notes on the request types |
| A6 | [andreastandalone/nl2x-editor](https://github.com/andreastandalone/nl2x-editor) | free editor and librarian plug-in for the Nord Lead 2X (AGPL-3.0) |
| A7 | [photogeen/maschine-vst-nodalred2x](https://github.com/photogeen/maschine-vst-nodalred2x) | Nodal Red 2x ported to the standalone Maschine+ |
| A8 | [Sound On Sound, December 1996: Clavia Nord Lead 2.0](https://www.soundonsound.com/reviews/clavia-nord-lead-20) | the first Nord Lead's 56002 DSP and 68331 host, and its software EPROM |
| A9 | [Sound On Sound, September 1997: Clavia Nord Lead 2](https://www.soundonsound.com/reviews/clavia-nord-lead-2) | review: 16 voices, four parts, four outputs, rack version, card for performances |
| A10 | [sequencer.de: Clavia Nord Lead](https://sequencer.de/syns/clavia/NordLead.html) | the Nord Lead 2's four DSP56002, the 2X's differences |
| A11 | [electro-music.com: Nord Lead 2 OS 1.06](https://electro-music.org/forum/post-294871.html) | owners on OS 1.03 and 1.04 in the field, 1.06 as a chip swap or a reflash, its minor memory fix |
| A12 | [Wikipedia: Nord Lead](https://en.wikipedia.org/wiki/Nord_Lead) | years, voices, memory per model |
| A13 | [altstrument](https://altstrument.org/) | the custom-firmware directory: Clavia entries only for the [Nord Lead 4](https://altstrument.org/devices/clavia-nord-lead-4/) and [Nord Lead A1](https://altstrument.org/devices/clavia-nord-lead-a1/), 28 Dec 2026 |
| A14 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Clavia heading, 28 Dec 2026 |
| A15 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's plug-in; its Nordic 2 is a clean-room reimplementation of the Nord Lead 2/2X DSP program that needs no firmware, proprietary and only in commercial builds, not in the GPL repository |
