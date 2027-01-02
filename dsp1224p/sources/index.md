# Behringer Modulizer Pro DSP1224P: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Behringer, Modulizer Pro DSP1224P Technical Specifications | version 1.0, March 2001 | [Internet Archive](https://archive.org/details/manualsbase-id-119784) | features, effects, specifications |
| D2 | Behringer, Modulizer Pro DSP1200P User's Manual | version 1.0, November 1998 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/behringer_dsp1200p_rev_d_manual.pdf) | the predecessor's panel, MIDI menu, controller table, chart, factory reset |
| D3 | Behringer, Virtualizer Pro DSP1024P User's Manual, MIDI page | — | [ManualsDir](https://www.manualsdir.com/manuals/48519/behringer-dsp1024p.html?page=16) | that the DSP1024P keeps the DSP1000P's store controller |
| D4 | Behringer, DSP1224P product page | current, legacy | [behringer.com](https://www.behringer.com/en/products/0828-ACI) | that no file is offered |
| D5 | Internet Archive, Vintage synth & midi firmware collection: the image and its uploader's note | checked 29 Dec 2026 | [archive.org](https://archive.org/details/vintage-synth-firmware-collection) | the image, read here; the chips and label from the note |
| D6 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | Behringer's ID `00 20 32` |

Facts are paraphrased from these documents, not quoted. The DSP1224P's own user's manual is listed on several manual
sites; none could be read by automated means on 29 Dec 2026.

## Firmware builds read

Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | label `DSP12XXP_BS_V12_512`, dated 0801, as on the chip (scrambled; the program twice) | 65,536 bytes | `a562c95d54081956fcaa54bec9e10d52f6202b2836d6536b1c5d25344f171afb` | `behringer_dsp1224p_modulizer_pro.zip` (406,252 bytes, SHA-1 `570fb679e914348b3a53cf33db678c1d24637a18`), file `behringer_dsp1224p_modulizer_pro.bin`, in the [collection](https://archive.org/details/vintage-synth-firmware-collection); dump, notes and photo by [Edward d-tech](https://www.dtech.lv) |
| B2 | the same, unscrambled, first 32 KB (the one read here) | 32,768 bytes | `7e9bd8a8fb3696958c043590d880de955ddc3f7aa0dd9fb42d2fbb11180532ae` | B1's first half with data bits 3 and 4 swapped back in every byte |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | A short Python filter | swapping data bits 3 and 4 back, as for the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/sources/index.md#tools) |
| T2 | Ghidra with its built-in 8051 processor | decompiling the image |
| T3 | [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) (its instruction list), with the DSP1000P's Python disassembler built on it | reading the DSP programs |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jtx-undocumented-midi-details: DSP1000P](https://github.com/jonnosan/jtx-undocumented-midi-details/tree/main/dsp1000p) | the same design, read and tried on a unit: the 8051 + TMS57002, the scramble, the DSP load commands, the SysEx set; the comparison here is against it |
| A2 | [Circuitbenders: Behringulizer](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html) | the DSP1024P and DSP1224P: 24-bit converters, the program twice on the EPROM, a program-switch kit |
| A3 | [Circuitbenders: Behringulizer kits](https://www.circuitbenders.co.uk/forsale/behringulizer/B2000.html) | the kits for the DSP1000P/DSP1200P pair and the DSP1024P/DSP1224P pair |
| A4 | [virtualizer-303](https://github.com/jonnosan/virtualizer-303) | custom firmware for the DSP1000P, on the same 8032 + TMS57002 chips; its DSP programs suit this unit, its 8051 side needs re-basing |
| A5 | [altstrument](https://altstrument.org/) | the custom-firmware directory: lists the DSP1000P, not the DSP1224P (29 Dec 2026) |
| A6 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no DSP1224P entry (29 Dec 2026) |
| A7 | [Edward d-tech](https://www.dtech.lv) | the public image, its chip list and label |
