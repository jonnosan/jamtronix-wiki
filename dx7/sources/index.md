# Yamaha DX7: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha, DX7 owner's manual (English) | not dated; 34 pages, a scan with the MIDI pages partly retyped | [usa.yamaha.com](https://usa.yamaha.com/files/download/other_assets/9/333979/DX7E1.pdf) | panel drawing (p. 2) and key legends (pp. 3, 6, 7, 12), modes, functions, cartridges, MIDI and its data format (pp. 21–22, 30–32); read by OCR |
| D2 | Yamaha, DX7/DX9 service manual | with parts list and schematics, 42 pages | [Internet Archive](https://archive.org/details/yamaha_dx7_9_service_manual) | specifications, panel layout, CPU and sub-CPU duties, RAM and ROM map, ROM parts by serial number, test program use in adjustments |
| D3 | Yamaha Canada, The Vintage DX7 Special Edition instruction guide | version 1.3, 14 Feb 1989, 43 pages | [Dave Benson's site](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf) | the Special Edition ROM's features and its fitting at IC14 |
| D4 | DX7 data format note (Usenet post, 1993) | — | [Dave Benson's site](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/sysex-format.txt) | the packed 32-voice layout |
| D5 | E! function list and MIDI specification | 1993 posts | [function list](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/e-board.txt), [MIDI specification](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/E-midispec.txt) | what the E! board adds |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. The builds known are listed with MAME's hashes in [boot-and-firmware.md](https://wiki.jamtronix.com/dx7/boot-and-firmware/index.md#dumps-that-mames-dx7-set-names).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | tesseract | OCR of D1, D2 and D3 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's DX7 driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp) | David Viens's and R. Belmont's preliminary driver: the CPUs, peripheral map, ROM sets IG11469 (V1.8), IG11464, IG11461 and the sub-CPU; not working, no sound |
| A2 | [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) | a complete annotated disassembly of V1.8 that reassembles with dasm: memory map, MIDI, test program |
| A3 | [ajxs: Yamaha DX7 technical analysis](https://ajxs.me/blog/Yamaha_DX7_Technical_Analysis.html) and [Hacking the DX9 to turn it into a DX7](https://ajxs.me/blog/Hacking_the_Yamaha_DX9_To_Turn_It_Into_a_DX7.html) | the hardware, the sub-CPU handshake, the DAC volume; the DX9's relation to the DX7 |
| A4 | [ajxs/yamaha_dx97](https://github.com/ajxs/yamaha_dx97) and [ajxs/yamaha_dx9_rom_disassembly](https://github.com/ajxs/yamaha_dx9_rom_disassembly) | an alternative DX9 program that restores DX7 features; the DX9 disassembly |
| A5 | [chiaccona/VDX7](https://github.com/chiaccona/VDX7) | a bit-accurate emulation of the whole DX7 that runs the V1.8 or Special Edition ROM; lists V1.8's MIDI bugs |
| A6 | [Ken Shirriff: reverse-engineering the DX7's chips](https://www.righto.com/2021/11/reverse-engineering-yamaha-dx7.html) and [the control registers](https://www.righto.com/2022/02/yamaha-dx7-chip-reverse-engineering_7.html) | die-level analysis of the OPS |
| A7 | [asb2m10/dexed](https://github.com/asb2m10/dexed) and [google/music-synthesizer-for-android](https://github.com/google/music-synthesizer-for-android) | the DX7 FM engine as a plug-in, and Raph Levien's engine it is built on |
| A8 | [probonopd/MiniDexed](https://github.com/probonopd/MiniDexed) | eight DX7 engines on a bare-metal Raspberry Pi |
| A9 | [Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html) | manuals, the data format note, the E! documents, battery replacement, the test-mode key combination |
| A10 | [Music Technology: Grey Matter Response E!](https://www.muzines.co.uk/articles/grey-matter-response-e/2082) | a 1987 review of the E! board |
| A11 | [christofmuc/KnobKraft-orm](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/YamahaDX7.py) and [eclab/edisyn](https://github.com/eclab/edisyn) | librarian and editor support for the DX7 |
| A12 | [rogerallen/dxsyx](https://github.com/rogerallen/dxsyx) | a C++ library for DX7 SysEx files |
| A13 | [altstrument: DX7](https://altstrument.org/devices/yamaha-dx7) | the directory lists six editors and tools and no firmware; the [awesome list's Yamaha heading](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) has no DX7 entry (31 Dec 2026) |
| A14 | [Wikipedia: Yamaha DX7](https://en.wikipedia.org/wiki/Yamaha_DX7) and [Vintage Synth Explorer: DX7](https://www.vintagesynth.com/yamaha/dx7) | overview |
