# Korg DDD-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Korg, DDD-1 owner's manual | original 1986; Korg's scan of Oct 2017 | [Korg download page](https://www.korg.com/us/support/download/manual/1/345/3700/) (all DDD-1 files: [Korg downloads](https://www.korg.com/us/support/download/product/1/345/)) | MIDI implementation and chart, function matrix, data transfer, system reset, specifications, the front panel drawing (pages 6 and 7) |
| D2 | Korg, DSB-1 owner's manual (Japanese and English) | Korg's scan | [Korg download page](https://www.korg.com/us/support/download/manual/1/345/3733/) | sampling board specifications |
| D3 | Korg, DDD-1 service manual | a scan by Manual Manor, 40 pages | [Polynominal](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf) (also on [ManualsLib](https://www.manualslib.com/manual/1199845/Korg-Ddd-1.html)) | chips, memory map, circuit explanation, block diagram; read from its text layer, the circuit diagrams not legible |

Facts are paraphrased from these documents, not quoted. D1 and D2 are scans; their tables were read from the page images.

## Firmware builds read

Both are third-party dumps of the program EPROMs, shared publicly by owners; not linked here, as Korg never issued them.

| ID | Build | Size | SHA-256 |
|---|---|---|---|
| R1 | DDD-1 program EPROM (27C256); no version string | 32,768 bytes | `3ecea85c03d23a0acc8ecb6590b710c5c7682f422e179519871a25b2dafcd526` |
| R2 | DDD-5 program EPROM (27C512); no version string | 65,536 bytes | `4733099d21392dd29169e787d84b5ff712d2421d490c2d6843a2cf1f55ab549c` |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 with the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare), `upd78:LE:16:default` | disassembly of R1 ([quick start](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#ghidra-quick-start)) |
| T2 | short byte-search scripts | strings, the SysEx templates, and the comparison of R2 with R1 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Wikipedia: Korg DDD-1](https://en.wikipedia.org/wiki/Korg_DDD-1) | history, specifications, the DDD-5 |
| A2 | [Polynominal: Korg DDD-1](https://www.polynominal.com/Korg-DDD-1) | specifications, the reset keys, related models |
| A3 | [Polynominal: DDD-1 repair](https://www.polynominal.com/repair/korg-ddd1/) | chips, sample rate, the output stage, battery |
| A4 | [Hollow Sun: Korg DDD-1](https://hollowsun.com/nostalgia/vintage/ddd1/index.html) | overview and sample set |
| A5 | [Music Technology, Nov 1986: Korg DDD1](https://www.muzines.co.uk/articles/korg-ddd1/970) | review: MIDI notes for decay and tune, memory, sampling |
| A6 | [Sound On Sound, Dec 1986: Dynamic Digital Drums](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442) | review: connectors, DIP switches, cards, the sampling board |
| A7 | [International Musician, Oct 1986: Korg DDD1](https://www.muzines.co.uk/articles/korg-ddd1-drum-machine/11162) | review |
| A8 | [Making Music, Sep 1986: Korg DDD-1](https://www.muzines.co.uk/articles/korg-ddd-1-drum-machine/6937) | review |
| A9 | [Making Music, Aug 1987: Korg DDD5](https://www.muzines.co.uk/articles/korg-ddd5/13146) | the DDD-5: 29 sounds, presets, two card slots |
| A10 | [Sound On Sound, Nov 2002: The History of Korg, part 2](https://www.soundonsound.com/music-business/history-korg-part-2) | company history |
| A11 | [Vintage Synth Explorer: Korg DDD-1](https://www.vintagesynth.com/korg/ddd-1) | overview |
| A12 | [R-Massive: Korg DDD Sound ROM Creator](https://zine.r-massive.com/korg-ddd-sound-rom-creator/) | builds sound-card ROM images for 27256 EPROMs from WAV files: about 1.5 s a ROM, split into up to eight samples |
| A13 | [Deftaudio/DDD1_DDD5_custom_PCM_card](https://github.com/Deftaudio/DDD1_DDD5_custom_PCM_card) | an open-source programmable PCM card for the DDD-1, DDD-5 and DRM-1: eight banks chosen by DIP switch, loaded over USB-C, sound names shown on the unit's display |
