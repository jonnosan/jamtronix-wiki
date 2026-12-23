# Behringer DSP1000P: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Virtualizer Pro DSP1000P User's Manual (English) | Version 1.0, October 1998 | Behringer's product page lists it as legacy with no download; an archived copy at [archive.org](https://archive.org/download/manualzilla-id-7351810/7351810.pdf) | the MIDI chart and controller table, the key combinations, the MIDI menu pages, the effect algorithms |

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
| T5 | [SDCC](https://sdcc.sourceforge.net/)'s `sdas8051` assembler and `sdld` linker | building [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) |
| T6 | A Python emulator of the board (8051 core, the DSP's host port, the EEPROM, display, keys and UART) | testing 2.0 off line before burning: every DSP program load compared word for word with stock |
| T7 | An EPROM programmer, a MIDI interface and a 48 kHz audio interface | burning 2.0, and the on-unit tests (19 Dec 2026) |
| T8 | [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) | the host side of 2.0's monitor, and the patcher |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | none found | no public reverse-engineering of the DSP1000P firmware or its SysEx was located; its sibling the DSP2024P appears in Behringer EPROM-dump collections such as [dbwbp.com](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps), which confirmed the shared data-line scramble |
