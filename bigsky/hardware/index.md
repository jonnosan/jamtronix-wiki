# Strymon BigSky: hardware

No unit has been opened and no service document, schematic or board photo has been found. This page is the
maker's specifications.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LEFT IN | in | 1/4" | mono (balanced/unbalanced not stated) | Use for mono. 1 MΩ, max +8 dBu |
| IO2 | RIGHT IN | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ, max +8 dBu |
| IO3 | LEFT OUT | out | 1/4" | mono (balanced/unbalanced not stated) | Use alone for mono out. 100 Ω |
| IO4 | RIGHT OUT | out | 1/4" | mono (balanced/unbalanced not stated) | 100 Ω |
| IO5 | EXP | in | 1/4" TRS | expression pedal or footswitch | Tap or MultiSwitch |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO7 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO8 | 9VDC | in | DC barrel (9 V) | DC power | Centre negative, at least 300 mA |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | an Analog Devices **SHARC**, 366 MHz, quoted as 2.4 GFLOPS peak ([product page](https://www.strymon.net/product/bigsky/), [Strymon: DSP anyway](https://www.strymon.net/dsp-anyway/)); the part number is not given | documented |
| H2 | Converters | 24-bit, 96 kHz A/D and D/A | documented |
| H3 | Dry path | analogue, never converted; global choice of relay true bypass or analogue buffered bypass | documented |
| H4 | Audio I/O | two high-impedance inputs (1 MΩ), two outputs (100 Ω), maximum input +8 dBu, S/N 115 dB | documented |
| H5 | Other jacks | EXP (TRS: expression pedal or footswitch), MIDI IN and OUT (5-pin DIN), CAB FILTER switch | documented |
| H6 | Power | 9 V DC centre negative, at least 300 mA | documented |
| H7 | Platform | the TimeLine and Mobius are built on the same SHARC platform and share the updater, the boot-loader protocol and the preset message format | reported (Strymon support pages); code ([strymon/spl](https://github.com/strymon/spl)) |
| H8 | Not the MX | the BigSky MX (2023) replaced the SHARC with an 800 MHz tri-core ARM processor ([Guitar World](https://www.guitarworld.com/news/strymon-bigsky-mx-reverb-pedal)); nothing on this page applies to it | reported |

## Chips

None identified. Whether the SHARC is an ADSP-214xx part (the family the [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc)
Ghidra module covers) or an earlier SHARC generation is open. The boot loader's two firmware banks (see [boot-and-firmware.md](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md))
point to a flash memory holding two images (inferred).

## Memory map

Not known: no image has been unpacked.

## Sources

The product page, Strymon's DSP article and the user manual's specifications page; see [sources.md](https://wiki.jamtronix.com/bigsky/sources/index.md).
