# Linn LM-1 Drum Computer

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Linn Electronics |
| I2 | Model(s) covered | LM-1 versions 1, 2 and 3. Its successor, the [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md), is often called the "LM-2" but was not sold under that name (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |
| I3 | Firmware studied | v3.1, identified and hashed; its first instructions and memory use looked at, not disassembled |
| I4 | Units examined | none |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1980 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)) |
| I8 | Latest official firmware | 3.1, the newest in the maker's parts list (documented) |
| I9 | Program storage | three 2716 EPROMs, 6 KB in all (documented: [P2](https://wiki.jamtronix.com/lm-1/hardware/index.md#P2)); the program is sold as a part, one version per board revision ([V1](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#V1) to [V3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#V3), documented); whether the chips are socketed is not known |
| I10 | Update path | new EPROMs, the only way in (documented: [Firmware update](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#firmware-update)); drum sounds are changed by chip swaps too (documented) |
| I11 | Tools to start with | a Z80 disassembler for the µPD780C (documented: [H1](https://wiki.jamtronix.com/lm-1/hardware/index.md#H1)); no emulator for the whole unit is listed; [Luma-1](https://github.com/joebritt/luma1), an open hardware rebuild, runs the original program (reported: [A1](https://wiki.jamtronix.com/lm-1/sources/index.md#A1)); v3.1 is identified and hashed in [sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md) (code) |
| I12 | Hazards | not known: no ungated writes or erasing keys are documented; what the memory test does to stored patterns is not stated (documented: [K1](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#K1)); patterns are kept by NiCd cells (documented: [P3](https://wiki.jamtronix.com/lm-1/hardware/index.md#P3)) |
| I13 | How a custom build gets in | new EPROMs in place of the three program chips (documented: [Firmware update](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#firmware-update)); undone by refitting the originals (inferred); [Luma-1](https://github.com/joebritt/luma1) runs the original program on new hardware (reported: [A1](https://wiki.jamtronix.com/lm-1/sources/index.md#A1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: no MIDI. Clock, tape sync and footswitch sockets restated instead | [midi-documented.md](https://wiki.jamtronix.com/lm-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none; the firmware has not been read for other hidden functions | [midi-undocumented.md](https://wiki.jamtronix.com/lm-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, from the service manual's text and schematics | [hardware.md](https://wiki.jamtronix.com/lm-1/hardware/index.md) |
| S4 | Boot and firmware update | versions, the memory test, chip swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md) |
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

Side by side with its successors: [LM-1, LinnDrum and Linn 9000 compared](https://wiki.jamtronix.com/topics/compare-linn-lm1-linndrum-9000/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
