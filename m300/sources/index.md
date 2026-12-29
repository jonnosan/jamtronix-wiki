# Lexicon 300 (M300): sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Lexicon, 300 Digital Effects System V3.0 Owner's Manual, part 070-09678 rev 2 | software 3.0; copyright 1997 | [Internet Archive](https://archive.org/details/Lexicon_300_V3.0_owners_manual); [mirror](https://freeverb3-vst.sourceforge.io/doc/Lexicon/300_v3.0.pdf) | panel, I/O, modes, Control pages, MIDI, chart, algorithms, specifications |
| D2 | Lexicon, 300L Digital Effects/LARC Interface Owner's Manual, part 070-10673 rev 1 | copyright 1997 | [freeverb3 mirror](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lex300L-om.pdf) | the 300L, the COMM port and LARC, power-up state |
| D3 | Lexicon, Model 300 MIDI Implementation Details | — | named by D1; a copy is listed at [ManualMachine](https://manualmachine.com/lexicon/m300/6489905-user-manual) | not read |
| D4 | Internet Archive, Vintage synth & midi firmware collection, file list and the M300 zip's note | checked 29 Dec 2026 | [archive.org](https://archive.org/details/vintage-synth-firmware-collection) | the images' names and sizes; the 3.5, 3.5L and GAL facts |
| D5 | MIDI Association, manufacturer SysEx ID table | current | [midi.org](https://midi.org/sysexidtable) | Lexicon's ID `06` |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

All in `Lexicon M300 Firmware [see note].zip` (237,880 bytes, MD5 `d5a0933e99a9ecfbe276576429065b34`, SHA-1
`27a4eb731dff91aea1231de3b3a5e28e05ee902b`, matching the collection's metadata) in the
[collection](https://archive.org/details/vintage-synth-firmware-collection).

| ID | Build | Size | SHA-256 | Read |
|---|---|---|---|---|
| B1 | main 3.00, U23 | 131,072 bytes | `3c7729f90d7880e0381285e5d59ad6cc680187d7dd03989d53e2a8e146e3a365` | yes |
| B2 | main 3.00, U22 | 131,072 bytes | `5c9cf9f844252faa4ba60f95218136f7caf8557aa06256032760e66d549d4725` | yes |
| B3 | main 3.00, U23 then U22 joined | 262,144 bytes | `5d02f69a95d71447a89f72282c5c5edad1d3921f8515254676a4267da1ad6b33` | yes |
| B4 | main 3.5L, U23 | 131,072 bytes | `1ecc9b4a707adf7cdaa91f3ad000dae1de636202161b1c9538d432ac855d40db` | strings only |
| B5 | main 3.5L, U22 | 131,072 bytes | `09e3aeaec883258c4e67a6d7cfd98838cb6013b2b993dd4d2b5015fcb0ffeef3` | strings only |
| B6 | front panel 1.00 | 16,384 bytes | `017c86027335f6de2f26fff89661f96baebd495e3031d240e128b66baa68bd03` | start only |
| B7 | front panel 2.01 | 16,384 bytes | `b75d52cb539a4d10039073d5af27e9f7bdfb73e52906feb9f0e0af6258955438` | start and strings |

## Tools

[Ghidra](https://ghidra-sre.org/) with its own 68000 language; see the
[Ghidra quick start](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#ghidra-quick-start).

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [jtx-undocumented-midi-details: PCM 80](https://github.com/jonnosan/jtx-undocumented-midi-details/tree/main/pcm80) | a later Lexicon unit with Dynamic MIDI, read from its firmware |
| A2 | [Gearspace: Lexicon 300 problem](https://gearspace.com/threads/lexicon-300-problem-please-help.706751/) | owners on 3.5, the version 2.0 GAL and the 300L's software |
| A3 | [altstrument](https://altstrument.org/) | the custom-firmware directory: no Lexicon 300 entry (29 Dec 2026) |
| A4 | [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the firmware list: no Lexicon heading (29 Dec 2026) |
