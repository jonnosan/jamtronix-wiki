# Access Virus: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Access, Virus C series user manual (Access Virus OS5) | OS 5, undated | [virus.info](https://www.virus.info/download/170) | SysEx appendix, system menu, update and copy procedures, sequencer chapter |
| D2 | Access, Virus Rack XL manual (OS5 Manual English Web) | undated; file of October 2002 | [virus.info](https://www.virus.info/download/175) | outputs and inputs, rack menus |
| D3 | Access, Virus B series user manual (OS 4) and OS 4.0–4.5 addendum | undated; files of 2000 and 2001 | [virus.info](https://www.virus.info/download/181) | update procedure; S and T revisions; 1024-sound file |
| D4 | Access, Virus Rack (Classic) manual (OSR1) | undated; file of 2001 | [virus.info](https://www.virus.info/download/183) | the rack's own OS and its update |
| D5 | Access, Virus A manual (OS 2) and software addendum 2.5.2 | undated; files of 1999 and 2000 | [virus.info](https://www.virus.info/download/185) | the A's update: STORE at power-on |
| D6 | Access, list of user manuals | 2026 | [virus.info](https://www.virus.info/support/manuals) | where D1 to D5 are published |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Virus C flash, Am29F040B, OS 6.6, build `vc_650g` of 14 Dec 2009 | 524,288 bytes | `c2b75cd0cee8f42ebafc6f491227fb4d61edfa526760ac9f9a4f4d25dffcc199` | [DBWBP's synth EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) |
| R2 | Virus B flash, Am29F040B, OS 4.9 (build `VB_490T`, 23 Dec 2003), compared with R1 | 524,288 bytes | `7cced72a1465feca71163117934082386da5799eedd48150be2fa6e00962242f` | the same archive |

## Tools

None.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulator family; its Osirus plug-in runs the Virus A, B and C DSP program from an owner's image or update file, with the 8051's protocol reimplemented in C++ ([virusLib](https://github.com/dsp56300/gearmulator/tree/main/source/axel/virusLib)) |
| A2 | [The Usual Suspects: Osirus technical notes](https://theusualsuspects.io/technical/osirus-c) | chips, clocks, sample rate, flash layout, DSP boot, preset version bytes, SysEx summary |
| A3 | [Gearmulator: midiFileToRomData.cpp](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp) | decoder for Access's OS update packets |
| A4 | [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) | community notes and tools: hardware per model, flash banking and layout, the DSP boot stream and chunk commands, disassembly settings |
| A5 | [MAME acvirus.cpp](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) | by R. Belmont and Felipe Sanches: skeleton driver for all six models (not working, no sound); chips, clocks, maps, OS versions and dates |
| A6 | [dsp56300/dsp56300](https://github.com/dsp56300/dsp56300) | the DSP56300-family emulator library under Gearmulator |
| A7 | [christofmuc/KnobKraft-orm: access-virus](https://github.com/christofmuc/KnobKraft-orm/tree/master/synths/access-virus) | open-source librarian with a Virus adaptation |
| A8 | [Patch Base: Virus C editor](https://coffeeshopped.com/patch-base/editor/access/virus-c) | commercial editor for Mac and iPad |
| A9 | [Wikipedia: Access Virus](https://en.wikipedia.org/wiki/Access_Virus) | model history |
| A10 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Access device listed, 28 Dec 2026 |
| A11 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Access heading, 28 Dec 2026 |
| A12 | [reales/retromulator](https://github.com/reales/retromulator) | discoDSP's GPL v3 plug-in, built on [Gearmulator](https://github.com/dsp56300/gearmulator); its Virus A, B and C core is Gearmulator's, running the original firmware on the dsp56300 emulator |
| A13 | [christofmuc/MidiKraft-access-virus](https://github.com/christofmuc/MidiKraft-access-virus) | the Virus B adaptation for KnobKraft Orm |
| A14 | [MAME acvirus.cpp: the Virus A set](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) | lists a dump of Virus A OS 2.8, `virus_a_28.bin`, 512 KB, with its CRC32 and SHA-1: the A's program is public, not read here |
