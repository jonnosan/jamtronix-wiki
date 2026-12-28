# Lexicon PCM 80: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Lexicon PCM 80 User Guide | 070-11263 Rev 1, 1997 | mirror ([archive.org, ManualsOnline copy](https://archive.org/download/manualsonline-id-9cc2a6c4-689d-431b-8629-716a4edf9117/9cc2a6c4-689d-431b-8629-716a4edf9117.pdf)); no Lexicon/Harman download exists | the documented MIDI implementation, the MIDI chart, program change, Dynamic MIDI, clock, the dump surface, I/O specs |
| D2 | Lexicon PCM 80 List Book (preset listings) | — | the same User Guide family of documents | cross-reference for the bank / program layout |
| D3 | Lexicon PCM 80 service manual | Lexicon part number 070-10348 | a scan; **not stored in this repo** | the architecture, the chip set, the host memory map, interrupts and the power-on diagnostics |
| D4 | a separate Lexicon "MIDI Implementation Details" document | — | not available | would carry the exact SysEx command and dump bytes; cited only to mark the gap |

## Firmware builds read

Images are never in this repo, and there is no maker download to link; the files came from a community EPROM-dump
source. Version, size and SHA-256 are given so a copy can be checked.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | Host ROM OS **V1.10** (`pcm80-os-1.10.bin`), build "Aug 10 1995" | 262,144 bytes (one 27C020 / 27C2001, 256 K×8) | `1a39088e79269e770d666ae1a001393d568f8c0d3b01bc1d0414470a695f3d92` | a community EPROM-dump source; no maker download |
| B2 | Host ROM OS **V1.00** (`pcm80-os-1.00.bin`), kept for comparison | 262,144 bytes | `4b5731b4b1c2ba66a385d3ad4862304b7a523e62c13e9f0d454004db98f04099` | as B1 |

Both images 8-bit-sum to `0x00` exactly (the POST ROM Checksum Test). Neither image is distributed here.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra (built-in x86 16-bit real-mode processor module) | reading the V40 host code; about 1132 functions recovered, the SysEx commands and the reset path located |
| T2 | the disassembler of [dsp56300](https://github.com/dsp56300/dsp56300), the open Motorola DSP563xx emulator, and a small block extractor of ours | reading the DSP56002 programs; the older chip's peripheral names and interrupt vectors were put right by hand |

## Prior art

| ID | Project | Relevance |
|---|---|---|
| R1 | [Cycling '74 "Lexicon PCM90 Editor + SysEx Tools"](https://cycling74.com/tools/lexicon-pcm90-editor) (Max/MSP, Olivier Sebillotte, 2013) | the only open prior art that encodes Lexicon's SysEx request/dump format, for the **PCM 90** (the PCM 80's sibling). Its patch files give the family frame `F0 06 08 00 7F <cmd> … F7` and the command bytes listed in [midi-undocumented.md](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md). Read as data, never run |
| R2 | [MidiQuest](https://www.squest.com/Products/MidiQuest13/Instruments/LexiconPCM-80/index.html) / [PrimeBlue](https://payhip.com/PrimeBlue) (commercial librarians/editors) | list the PCM 80 among supported devices, so a fuller SysEx map exists in closed software; not consulted for bytes |
| R3 | [MAME](https://github.com/mamedev/mame) | checked for an existing emulation of this hardware: MAME has **no Lexicon PCM driver**, so there was no prior low-level model to build on |
| R4 | [andyweiss/LexiconPCM80displayReplacement](https://github.com/andyweiss/LexiconPCM80displayReplacement) | a replacement for the PCM 80's display: an ESP32 reads the unit's parallel display bus and drives an SSD1322 OLED |
| R5 | [MattiaB01/LexiconPCM_Oled_AP](https://github.com/MattiaB01/LexiconPCM_Oled_AP) | ESP32 firmware for an OLED that replaces the display of the PCM 8x and 9x, updated over Wi-Fi (discontinued) |

No earlier public write-up of the PCM 80's x86 host or its SysEx commands was found.
