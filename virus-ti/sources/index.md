# Access Virus TI: sources

## Documents

None read for the TI. The classic models' manuals, whose SysEx frame the TI keeps, are listed on the
[Access Virus](https://wiki.jamtronix.com/virus/sources/index.md) page.

## Firmware builds read

| ID | Build | Size | SHA-256 | Origin |
|---|---|---|---|---|
| B1 | Virus TI, TI2 and Snow USB update package, OS 5.1.7.00 | 8,569,757 bytes | `8e3daea8552f9ecb1b7205bb5f81e7391dcf406e86af81fc7124dba00fb5cd6a` | Access's update package, from a community upload |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | our own decoder for the update package's three IFF layers | unpacking and re-packing [B1](#B1) |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 with a DSP56300 processor module | disassembling and decompiling the TI, TI2 and Snow DSP programs |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator) | The Usual Suspects' emulator family; its OsTIrus plug-in runs the Virus TI's DSP programs with the control MCU's protocol reimplemented in C++ ([virusLib](https://github.com/dsp56300/gearmulator/tree/main/source/axel/virusLib)); the reference for the update container, its loader and the TI's command surface. discoDSP's [Retromulator](https://github.com/reales/retromulator) is built on it |
| A2 | [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex) | the Virus TI's SysEx, with work on its control MCU: live-edit bytes, the MCU's DSP mailboxes and framing, how its flash can be obtained |
| A3 | [danielhuebert/access-virus-ti-preset-format](https://github.com/danielhuebert/access-virus-ti-preset-format) | the Virus TI's preset bank format, with tools to read and write banks |
| A4 | [christofmuc/MidiKraft-access-virus](https://github.com/christofmuc/MidiKraft-access-virus) | the Virus B adaptation for KnobKraft Orm, over the SysEx frame the TI keeps |
| A5 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Access device listed, 28 Dec 2026 |
| A6 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Access heading, 28 Dec 2026 |
| A7 | [derpsn/ti-revive](https://github.com/derpsn/ti-revive) (MIT) | TI Revive: a from-scratch replacement for Access's Virus Control plug-in and USB audio driver on current Windows, macOS and Linux, talking to a real TI over USB |
| A8 | [foxx, "Access Virus TI Firmware Reverse Engineering" (2012)](https://github.com/foxx/foxx.github.io/blob/master/_posts/2012-10-26-access-virus-ti-firmware-reverse.markdown) | an early attempt at cutting the TI update package apart with binwalk and IDA |
| A9 | [Adrian Gin, "Virus TI Hardware Firmware" (2018)](https://adriangin.wordpress.com/2018/09/27/virus-ti-hardware-firmware/), with [AdrianGin/misc VirusFW](https://github.com/AdrianGin/misc/tree/master/dspcode/VirusFW) | the chunk layout of the TI, TI2 and Snow images (32 KB records with section IDs and offsets, patch, init and firmware files), with a C++ parser |

The classic models' prior art, among it [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) and
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), is on the [Access Virus](https://wiki.jamtronix.com/virus/sources/index.md) page.
