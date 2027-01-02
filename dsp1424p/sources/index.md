# Behringer Ultramizer Pro DSP1424P: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Behringer, Ultramizer Pro DSP1424P User's Manual | version 1.0, September 2002 | [ManualsDir](https://www.manualsdir.com/manuals/55236/behringer-dsp1424p.html) | panel, MIDI menu, controller table, chart, specifications |
| D2 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | Behringer's ID `00 20 32` |
| D3 | Behringer, DSP1424P product page 0817-AAN | read 2 Jan 2027 | [behringer.com](https://www.behringer.com/en/products/0817-AAN) | the official front photo: the controls' places and printed names |

Facts are paraphrased from these documents, not quoted. The manual's section 1.3.3 on restoring factory defaults was
not legible in the text copy read.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from | Tag |
|---|---|---|---|---|---|
| B1 | 1.3 (label "DSP1424P Ver1.3" on a Holtek HT27C256) | 32,768 bytes | `5b27eda282f990c6f541b725bdb5fb335ad5ce3f4c31becac129d3b8a0ae9060` | dumped by [Edward d-tech](https://www.dtech.lv), with a chip list and a board photo, in the [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) | reported (the label); code |

The image is the bytes as read from the chip, with data bits 3 and 4 crossed; swap them back before reading the code.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), 8051 processor | decompiling the unscrambled image |
| T2 | a recursive-descent 8051 disassembler of our own | separating code from tables, the jump tables at `0x0D4B` and `0x0DD3` |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jtx-undocumented-midi-details: DSP1000P](https://github.com/jonnosan/jtx-undocumented-midi-details/tree/main/dsp1000p) | the closest relative studied: its 8051 + TMS57002 design, the same MIDI menu, the same undocumented SysEx set with model byte `07` |
| A2 | [Circuitbenders: Behringulizer](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html) | how the DSP1000P, DSP1200P, DSP1024P and DSP1224P share boards and differ only in their EPROMs; not the DSP1424P |
| A3 | [altstrument](https://altstrument.org) | the custom-firmware directory: lists the DSP1000P, not the DSP1424P (28 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DSP1424P entry; among its Behringer entries, the DSP1000P's firmware 2.0 (28 Dec 2026) |
| A5 | [Edward d-tech](https://www.dtech.lv) | the public image, its chip list, label and board photo; which boxes of the family take the same program chip |
