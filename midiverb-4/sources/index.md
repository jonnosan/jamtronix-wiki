# Alesis MidiVerb 4: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Alesis, MidiVerb 4 reference manual | PDF of Jan 1997 | [alesis.com](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf) | panel, connectors, Utility pages, MIDI, reinitialise, version, specifications |
| D2 | Alesis, MidiVerb 4 System Exclusive Format | software version 1.03, 17 Mar 1995 | [alesis.com](https://www.alesis.com/rscdn/982/documents/m4syx103.doc) | every SysEx message and record |
| D3 | Alesis, MidiVerb 4 program chart | | [alesis.com](https://www.alesis.com/rscdn/982/documents/midiverb4_programchart.pdf) | the preset list; listed, not used |
| D4 | Alesis, MidiVerb 4 product page | | [alesis.com](https://www.alesis.com/products/view/midiverb4) | where D1–D3 are published |
| D5 | Alesis, MidiVerb IV service manual | | [ManualsHive](https://manualshive.com/manual/alesis/midiverb-iv/2894302) | could not be opened; listed, not used |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.04, the program EPROM (its Identity Reply reports 1.04) | 65,536 bytes | `e991f02627af8351be84fa5ff7453dbe1b0c5d787215c90783d85d6f553fa3ac` | a third-party archive of EPROM images |

A 1.03 image is held in the same archive; it was not read.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, built-in 8051 (`8051:BE:16:default`) | disassembling and decompiling 1.04 (166 functions), loaded flat at `0x0000` |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [dtech.lv: Alesis M4 and M4C DSP ASIC](https://dtech.lv/techarticles_alesis_m4c.html) | the effects chip: part numbers, which units use it, both pinouts, clocks, the 64-instruction microcode, CPU-bus decoding |
| A2 | [ovelhaaa/midiverb4editor](https://github.com/ovelhaaa/midiverb4editor) | a Web MIDI editor and librarian ([live page](https://ovelhaaa.github.io/midiverb4editor/)) over the documented SysEx |
| A3 | [MichaelGJennings/midnamaker: MidiVerb 4 patch file](https://github.com/MichaelGJennings/midnamaker/blob/main/patchfiles/Alesis_MIDIVerb_4.midnam) | the program names as a MIDNAM file for DAWs |
| A4 | [Sound On Sound, Feb 1995: Alesis MidiVerb IV](https://www.soundonsound.com/reviews/alesis-midiverb-iv) | review: 18-bit converters, programs, MIDI |
| A5 | [Vintage Synth Explorer: MidiVerb 4](https://www.vintagesynth.com/alesis-midiverb-4) | overview |
| A6 | [emeb/MIDIVerb_RE](https://github.com/emeb/MIDIVerb_RE) | reverse engineering of the first MidiVerb, a different design; for comparison only |
| A7 | [thement/midiverb_emulator](https://github.com/thement/midiverb_emulator) | an emulator of the MidiVerb I and II, not the 4 |
| A8 | [lemus-dev/lemus: QuadraVerb machine](https://github.com/lemus-dev/lemus/tree/main/machines/qv) | an emulated 80C31 running Alesis effects firmware, for a sibling with another effects chip ([quadraverb](https://wiki.jamtronix.com/quadraverb/index.md)) |
| A11 | [MAME: alesis/midiverb.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/midiverb.cpp) | a working driver for the first MIDIverb and the MIDIFEX (1986): their 80C31 firmware and DSP microcode; a sibling, not the 4 |
| A9 | [altstrument.org](https://altstrument.org/) | the custom-firmware directory: no MidiVerb 4 entry (28 Dec 2026) |
| A10 | [Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) | the custom-firmware list: no MidiVerb 4 entry under Alesis (28 Dec 2026) |
