# Linn LM-1 Drum Computer

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Linn Electronics |
| I2 | Model(s) covered | LM-1 versions 1, 2 and 3. Its successor, the [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md), is often called the "LM-2" but was not sold under that name (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |
| I3 | Firmware studied | v3.1, disassembled: start-up, memory map, I/O use and the main RAM variables read; the key scan, the sequencer and tape storage not read through |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1980 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)) |
| I8 | Latest official firmware | 3.1, the newest in the maker's parts list (documented); the build read here ([R1](https://wiki.jamtronix.com/lm-1/sources/index.md#R1)) |
| I9 | Program storage | three 2716 EPROMs, 6 KB in all (documented: [P2](https://wiki.jamtronix.com/lm-1/hardware/index.md#P2)); the program is sold as a part, one version per board revision ([V1](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#V1) to [V3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#V3), documented); whether the chips are socketed is not known |
| I10 | Update path | new EPROMs, the only way in (documented: [Firmware update](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#firmware-update)); drum sounds are changed by chip swaps too (documented) |
| I11 | Tools to start with | Ghidra's `z80:LE:16:default`, the image at `0x0000` and `0x8000` ([J3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#J3), code); the program runs from the second copy; labels in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/lm-1/ghidra-labels.csv); no emulator for the whole unit is listed; [Luma-1](https://github.com/joebritt/luma1), an open hardware rebuild, runs the original program and publishes notes on its code (reported: [A1](https://wiki.jamtronix.com/lm-1/sources/index.md#A1)) |
| I12 | Hazards | not known: no ungated writes or erasing keys are documented; what the memory test does to stored patterns is not stated (documented: [K1](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#K1)); patterns are kept by NiCd cells (documented: [P3](https://wiki.jamtronix.com/lm-1/hardware/index.md#P3)) |
| I13 | How a custom build gets in | new EPROMs in place of the three program chips (documented: [Firmware update](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#firmware-update)); undone by refitting the originals (inferred); [Luma-1](https://github.com/joebritt/luma1) runs the original program on new hardware (reported: [A1](https://wiki.jamtronix.com/lm-1/sources/index.md#A1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: no MIDI. Clock, tape sync and footswitch sockets restated instead | [midi-documented.md](https://wiki.jamtronix.com/lm-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none, and no remote panel: the code has no port I/O and no serial code. No hidden key combination found beyond the documented memory test; the key scan not read through | [midi-undocumented.md](https://wiki.jamtronix.com/lm-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, from the service manual's text and schematics; the memory map and I/O bytes checked in the v3.1 code, and the main RAM variables listed | [hardware.md](https://wiki.jamtronix.com/lm-1/hardware/index.md) |
| S4 | Boot and firmware update | versions, the start-up sequence from the code, the memory test, chip swaps, a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage and the tape signal; the data layout is not decoded | [file-formats.md](https://wiki.jamtronix.com/lm-1/file-formats/index.md) |
| S6 | Menu map | the main modes, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/lm-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Every drum has its **own clock, counter, sample chips and converter**, so each has its own pitch knob and output, and samples are never mixed digitally | documented |
| F2 | Version 1 has **no filters**, only smoothing. Versions 2 and 3 add a CEM3320 low-pass with a decaying cutoff on the bass and on the toms and congas | documented |
| F3 | Version 1 can sound ten drums at once, versions 2 and 3 nine: the redesign put toms and congas on one generator | documented |
| F4 | The samples are 8-bit **companded** (AM6070, µ-law), closer to 13 bits in range than to linear 8 | documented (the part); reported ([ivop/am6070towav](https://github.com/ivop/am6070towav)) |
| F5 | The hi-hat loops its sample all the time; an analogue envelope opens and closes it | documented |
| F6 | The 6 KB program is seen at **both `0x0000` and `0x8000`**, and runs from the second copy: the reset calls `0x812D` at once, and every other routine is at `0x8xxx`–`0x9xxx` ([A1](https://wiki.jamtronix.com/lm-1/hardware/index.md#A1)) | code |
| F7 | **All I/O is 16 memory bytes at `0xD800`–`0xD80F`**: the program has no `IN` or `OUT` instruction, and no interrupt mode or interrupt return either ([memory map](https://wiki.jamtronix.com/lm-1/hardware/index.md#memory-map)) | code; the addresses reported ([Luma-1](https://github.com/joebritt/luma1)) |
| F8 | Start-up keeps the pattern memory unless the marker byte `0x5A` at `0xA035` is missing ([B3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#B3)) | code; what the routine does inferred |

Side by side with its successors: [LM-1, LinnDrum and Linn 9000 compared](https://wiki.jamtronix.com/topics/compare-linn-lm1-linndrum-9000/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
