# Yamaha RX5: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha, RX5 owner's manual | 1986–87; MIDI chart version 1.0, 1986 | [Yamaha's PDF](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf) | panel and its drawing (the positions in panel.json), modes and jobs, cartridge and cassette jobs, MIDI jobs and chart, power-on preset reload, error messages, specifications |
| D2 | Yamaha, RX5 overall circuit diagram | one sheet with parts list and address map | [Polynominal's copy](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf) | CPU, chips and their roles, address and I/O map, clocks, the ROMS line and the YM3802's port wiring |

Both are scans; they were read by OCR and the parts list and address map checked on the page image. Facts are
paraphrased, not quoted.

## Firmware builds read

An owner's dump of both program EPROMs, shared in a community archive of EPROM images; the files are marked with
Yamaha's part numbers XB722 (IC21) and XB723 (IC77). Read off line on 30 Dec 2026; never redistributed.

| ID | Image | Build | Size | SHA-256 |
|---|---|---|---|---|
| R1 | IC21 (ROM #1, 512AV100) | V1.12 (the version string is in IC77) | 32,768 bytes | `598d2f4dec3f7c3b6db04e72b94019b1ddfac9bce5d924c9f9e09db222c1f1bf` |
| R2 | IC77 (ROM #2, 512BV100) | V1.12, 20 Dec 1986 | 32,768 bytes | `2f38bf05c9584f717b2996b14d8038805a08c59c85dbd5e25c773c50ee5a5077` |

MAME has no RX5 driver, so there is no MAME set to compare with. The wave ROMs (M5M23C100) were not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [radare2](https://github.com/radareorg/radare2), m680x in 6809 mode | the disassembly of both images, mapped at `0x8000` |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `6809:BE:16:default` | the alternative given in the [Ghidra quick start](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#ghidra-quick-start) |
| T3 | [MAME's YM3802 model](https://github.com/mamedev/mame/blob/master/src/devices/machine/ym3802.h) | the YM3802's register names and interrupt bits, matched against the code |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [gligli/rx5usb](https://github.com/gligli/rx5usb) | a programmable Waveform Data Cartridge and bank editor, with the cartridge format |
| A2 | [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom) | tools to list, split, build and program RX5 wave ROM images; its [blog post](https://blog.jacobvosmaer.nl/0064-rx5usb-software/) |
| A3 | [MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg) | an STM32 standing in for the RX5's, RX11's or RX15's SRAM, for programming over USB |
| A4 | [MaxPastushkov/rx5cart](https://github.com/MaxPastushkov/rx5cart) | a RAM4 cartridge replacement based on rx5usb; marked untested |
| A5 | [nanakochi123456/sf2_yamaha_rx5](https://github.com/nanakochi123456/sf2_yamaha_rx5) | a SoundFont of RX5 voices, with a note map |
| A6 | [MAME's RX15 driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymrx15.cpp) | a skeleton of the related RX15: HD6303X, YM2154, its memory map; not the RX5 |
| A7 | [Polynominal, Yamaha RX5](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html) | overview, CPU and DAC, cartridges, a reset key combination, the battery |
| A8 | [Wikipedia: Yamaha RX-5](https://en.wikipedia.org/wiki/Yamaha_RX-5) | history, voices, cartridges, references |
| A9 | [Vintage Synth Explorer: Yamaha RX5](https://www.vintagesynth.com/yamaha/rx5) | overview, voices, cartridges |
| A10 | [Sound On Sound, Apr 1987: Yamaha RX5](https://www.muzines.co.uk/articles/yamaha-rx5/1956) | review |
| A11 | [Music Technology, Apr 1987: Yamaha RX5](https://www.muzines.co.uk/articles/yamaha-rx5/1993) | review |
| A12 | [Solving two RX5 mysteries](https://blog.jacobvosmaer.nl/0065-rx5-mysteries/) | (1) 12-bit samples are packed two words to three bytes, and the ROM header sets an extra flag bit on sample addresses to tell even from odd word addresses; without it, reverse playback of even-length samples is noise |
| A13 | [Circuitbenders: Yamaha RX5](https://circuitbenders.co.uk/newsarchive/RX5.html) | circuit-bending mod: 24-way patchbay in an external box over a 25-pin D-sub; notes the RX5's internals differ greatly from the RX7's; functional only, no IC or pin detail |
