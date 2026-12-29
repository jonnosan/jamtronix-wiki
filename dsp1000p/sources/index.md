# Behringer DSP1000P: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer Pro DSP1000P User's Manual (English) | Version 1.0, October 1998 | Behringer's product page lists it as legacy with no download; an archived copy at [archive.org](https://archive.org/download/manualzilla-id-7351810/7351810.pdf) | the MIDI chart and controller table, the key combinations, the MIDI menu pages, the effect algorithms |
| D2 | Modulizer Pro DSP1200P User's Manual | Version 1.0, November 1998 | a copy at [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/behringer_dsp1200p_rev_d_manual.pdf) | comparing its specifications with the DSP1000P's |

## Firmware builds read

The program EPROM is not published by anyone; it was dumped from the chip on the bench. Images are never in this
repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | REV 1.0a, as read (a 27C256 read as a 27C512, two identical 32 KB halves) | 65,536 bytes | `574af63105dc22ba25d8feb7f3d77ab1df6ea5cf3eb0263e30471687863330d4` | dumped off the chip |
| B2 | REV 1.0a, the real 32 KB, D3/D4 un-crossed (the one read here) | 32,768 bytes | `5d110c465c5845a90e4f76900cb6d9c8007db6078e375a9329470c9910058715` | B1's first half with data bits 3 and 4 swapped back |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | An EPROM programmer | reading the socketed chip |
| T2 | A short Python filter | swapping data bits 3 and 4 back (the board's scramble) |
| T3 | Ghidra 12.2 with its built-in 8051 processor | decompiling the 32 KB image |
| T4 | [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) (its instruction list and host interface), with a short Python disassembler built on its instruction table | identifying the DSP and reading its programs |
| T5 | [SDCC](https://sdcc.sourceforge.net/)'s `sdas8051` assembler and `sdld` linker | building [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) and [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) |
| T6 | A Python emulator of the board (8051 core, the DSP's host port, the EEPROM, display, keys and UART) | testing 2.0 off line before burning: every DSP program load compared word for word with stock |
| T7 | An EPROM programmer, a MIDI interface and a 48 kHz audio interface | burning 2.0, and the on-unit tests (19 Dec 2026) |
| T8 | [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) | the host side of 2.0's monitor, and the patcher |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [dbwbp.com's EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) | a dump of the sibling DSP2024P, which confirmed the shared data-line scramble |
| P2 | [Circuitbenders' Behringulizer 2000](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html) | a hardware modification: the DSP1000P's and DSP1200P's programs on one switched EPROM, and a variable system clock; the source for how the [related models](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#related-models) differ |
| P3 | [bananu7/dsp1000p](https://github.com/bananu7/dsp1000p) | a desktop control app (Tauri, React) that sends Program Change and control changes; no SysEx |
| P4 | [altstrument: DSP1000P Virtualizer Pro](https://altstrument.org/devices/behringer-dsp1000p/) | the custom-firmware directory's page for the unit: notes on the EPROM's crossed data lines and the [virtualizer-303](https://github.com/jonnosan/virtualizer-303) entry |
| P5 | [awesome-music-gear-firmware: Behringer](https://github.com/Lapin/awesome-music-gear-firmware#behringer) | the list's Behringer heading, with an entry for [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) |

No public reverse-engineering of the DSP1000P's firmware or its SysEx was found.
