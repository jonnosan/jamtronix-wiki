# Yamaha SPX990: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Yamaha, SPX990 Service Manual | 1993; MIDI chart 26 Jan 1993, version 1.0 | [Internet Archive](https://archive.org/details/yamaha_yamaha_spx990) | specifications, block diagram, LSI pins, parts, test program, RAM initialise, error codes, MIDI data format, chart |
| D2 | Yamaha, SPX990 Operation Manual | — | [Internet Archive](https://archive.org/details/manualzz-id-1326386); listed in Yamaha's manual library | panel, modes and pages, MIDI operation, controllers, bulk out, battery, system initialise |
| D3 | Internet Archive, Vintage synth & midi firmware collection, file list and the F zip's note | checked 29 Dec 2026 | [archive.org](https://archive.org/details/vintage-synth-firmware-collection) | the two images' names, sizes and zips; version F, 1.4, its date and chip |
| D4 | MAME, m6801 CPU device | current | [GitHub](https://github.com/mamedev/mame/blob/master/src/devices/cpu/m6800/m6801.h) | that an HD6303Y (with HD63B03YP) is emulated |

Facts are paraphrased from these documents, not quoted. Both manuals are scans without a text layer; they were read
from images and by OCR.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | earlier revision, filed as B; **partial** (upper 64 KB blank) | 131,072 bytes | `7976be87af77bdbd2a3c30ef22a6bad345330cd42a9485e311d8d0d8243a3930` | `Yamaha SPX990.zip` (31,172 bytes, SHA-1 `3e146b0fec11ae3aed297fa3b278cdfc0ef7a9ed`), file `Yamaha SPX990/Yam_spx990_xm249_B.BIN`, in the [collection](https://archive.org/details/vintage-synth-firmware-collection) |
| B2 | XM249 revision F, 1.4 of 25 Feb 1994; complete, the one read | 131,072 bytes | `4c4438393b8b619a7aa8170f5f8ccf26fcfb0b57444811689f23e0c0db33b678` | `yamaha_spx990.zip` (385,255 bytes, SHA-1 `15bc02e2c6a16e3e9df2c5113a1f1769f2e80006`), file `yamaha_spx990_mx249f.bin`, in the same collection; dump and notes by [Edward d-tech](https://www.dtech.lv) |

## Tools

A stand-alone 6303 disassembler written for this read (not published). For Ghidra, see
[J2](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#J2).

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME m6801](https://github.com/mamedev/mame/blob/master/src/devices/cpu/m6800/m6801.cpp) | the HD6303Y core; no SPX990 driver |
| A2 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no SPX990 entry (29 Dec 2026) |
| A3 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: its Yamaha heading has no SPX entry (29 Dec 2026) |
| A4 | [GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) | a Ghidra extension with an HD6301 language |
| A5 | [Edward d-tech](https://www.dtech.lv) | the complete revision F image |
