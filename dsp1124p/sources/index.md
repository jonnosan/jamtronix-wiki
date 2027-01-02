# Behringer Feedback Destroyer Pro DSP1124P: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Behringer, Feedback Destroyer Pro DSP1124P User's Manual | version 1.0, February 2001 | [Internet Archive](https://archive.org/details/manualzilla-id-5948861) | panel, filters, presets, MIDI menu, controller table, chart, factory reset, specifications |
| D2 | Behringer, Feedback Destroyer Pro DSP1124P Technical Specifications | version 1.0, June 2001 | [Internet Archive](https://archive.org/details/manualsonline-id-4a539b93-ec0a-4799-afb0-6827a638f962) | features, specifications |
| D3 | Behringer, DSP1124P product page | current, legacy | [behringer.com](https://www.behringer.com/en/products/0822-AAB) | its description; that no file is offered |
| D4 | Internet Archive, Vintage synth & midi firmware collection | checked 29 Dec 2026 | [archive.org](https://archive.org/details/vintage-synth-firmware-collection) | the 1.4 image, read here |
| D5 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | Behringer's ID `00 20 32` |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 1.4, for a 27C256, as on the chip (scrambled) | 32,768 bytes | `71374d2852b52bb5077ec87445af8c30d625a5903403e48626fec5a3d63869e0` | `Behringer_DSP1124_V14.zip` (38,290 bytes, SHA-1 `a8df43b4bb88afe37710b9e1a28d26a43398e1f4`), file `DSP1124_V14_27C256.BIN`, in the [collection](https://archive.org/details/vintage-synth-firmware-collection) |
| B2 | 1.4, for a 27C512: B1 twice | 65,536 bytes | `23d41cf19dd491e471bee16c4fa98fe3c140f22dec1a50bc2a58ad79363ab0a3` | the same zip, file `DSP1124_V14_27C512.bin` |
| B3 | 1.4, unscrambled (the one read here) | 32,768 bytes | `5ba4b026273408918e852d1af27221f2f4d3218a038b344dfae568b0bac53601` | B1 with data bits 3 and 4 swapped back in every byte |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python filter | swapping data bits 3 and 4 back, as for the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/sources/index.md#tools) |
| T2 | Ghidra with its built-in 8051 processor, and a short recursive-descent 8051 disassembler in Python | decompiling and tracing the image |
| T3 | [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) (its instruction list), with the DSP1000P's Python disassembler built on it | identifying the DSP and reading its programs |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jtx-undocumented-midi-details: DSP1000P](https://github.com/jonnosan/jtx-undocumented-midi-details/tree/main/dsp1000p) | the same platform, read and tried on a unit: the 8051 + TMS57002 design, the scramble, the DSP load commands; the comparison here is against it |
| A2 | [Circuitbenders: Behringulizer](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html) | the DSP1000P, DSP1200P, DSP1024P and DSP1224P boards and EPROMs; not the DSP1124P |
| A3 | [altstrument](https://altstrument.org/) | the custom-firmware directory: lists the DSP1000P, not the DSP1124P (29 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DSP1124P entry (29 Dec 2026) |
| A5 | [virtualizer-303](https://github.com/jonnosan/virtualizer-303) | custom firmware for the DSP1000P, whose DSP programs and loader suit this platform |
| A6 | [Edward d-tech](https://www.dtech.lv) | dumps of the sibling units; reports that this one has no DRAM for its DSP, and asks for help to modify it |
