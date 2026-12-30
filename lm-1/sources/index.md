# Linn LM-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | LM-1 Drum Computer service manual | versions 1, 2 and 3; undated | [polynominal.com](https://www.polynominal.com/roger-linn-lm1/) | circuit, both sets of schematics, parts list, tests |
| D2 | LM-1 Drum Computer instruction manual | undated | [polynominal.com](https://www.polynominal.com/roger-linn-lm1/) | panel, sockets, sounds |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | v3.1, the three EPROMs in one file; disassembled (Ghidra finds 96 routines) | 6,144 bytes | `f1a2081da8fd73d05ad4f10ec711326f153a0560f50c10d62ade252eda6d4814` | distributed with an open-source rebuild, the [Luma-1](https://github.com/joebritt/luma1) project, whose code names this file; not found in that project's current repository (reported; not verified) |

A set of 17 sample chips (2,048 bytes each) from a public archive was also looked at: bass, conga, claps, hi-hat, snare, tambourine and tom as
pairs; cabasa, cowbell and a rimshot as singles. No clave was among them.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), its built-in Z80 language | disassembly of v3.1, with the image mapped twice ([J3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#J3)) |
| T2 | a hex viewer and our own scripts | operand and opcode counts, the start-up bytes |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [joebritt/luma1](https://github.com/joebritt/luma1) | the Luma-1, an open-source rebuild by Joe Britt: schematics, a header file with the original's I/O addresses (the source of our memory map), and notes and patches on the v3.1 program (key scan, pattern choice, RAM variables) |
| A2 | [Deftaudio/Luma](https://github.com/Deftaudio/Luma) | software, sound banks and a tape-sync tone generator for the Luma-1 |
| A3 | [ivop/am6070towav](https://github.com/ivop/am6070towav) | converts AM6070 sample chips to WAV and recognises known Linn sound chips |
| A4 | [polynominal.com: LM-1](https://www.polynominal.com/roger-linn-lm1/) | photos, specifications, sounds, both manuals |
| A5 | [Wikipedia: Linn LM-1](https://en.wikipedia.org/wiki/Linn_LM-1) | history, dates, numbers built |
| A6 | [Synthesizer firmware collection, midisoft.de](https://www.midisoft.de/firmware/Synthesizer_Firmware_Update_Eproms.html) | a public archive with Linn sound chips |
| A7 | [Synth EPROM dumps, dbwbp.com](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) | a public archive with Linn chips |
| A8 | [Aly James Lab VProm](https://www.alyjameslab.com/alyjameslabvlinn.html) (first released as VLinn LM-1) | a commercial plug-in that models the LM-1's per-voice clocks and filters and plays sound-chip data, the owner's own chips included, in real time |
| A9 | [MAME linndrum.cpp](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | driver for the [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md), the successor (not the LM-1): its Z80 firmware, voice cores and filters |
| A10 | [Drum Machine Sound ROM Decoder Suite v0.2](https://zine.r-massive.com/?p=6196) | converts ROM/EPROM binaries of the Linn LM-1 (also Linn 9000, Oberheim DMX/DX, SCI Drumtraks/TOM, Simmons SDS) to 16-bit WAV, with a universal mu-law decoder; download is a Google Drive file, no source given |
