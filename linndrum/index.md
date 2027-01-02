# LinnDrum

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Linn Electronics |
| I2 | Model(s) covered | LinnDrum, often called the "LM-2", which was not its name (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |
| I3 | Firmware studied | 3.1 and 2.1: start-up, pattern choice, memory layout and tape loading read; the rest not disassembled |
| I4 | Units examined | none |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1982 (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |
| I8 | Latest official firmware | 3.1, the newest listed (reported: [Music Technologies Group](http://www.musictechnologiesgroup.com/mtg_eproms.htm)) |
| I9 | Program storage | Two 2732 EPROMs, U14 (A) and U13 (B), 8 KB in all (documented, code); sounds in separate sample EPROMs ([P2](https://wiki.jamtronix.com/linndrum/hardware/index.md#P2), [H4](https://wiki.jamtronix.com/linndrum/hardware/index.md#H4)) |
| I10 | Update path | EPROM swap, no loader (documented, code: [U1](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md#U1)); the maker sold replacement chips for programs and sounds ([U2](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra Z80 for the Z80A, images at `0x0000` and `0x1000` (code); [MAME linndrum](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) emulates the unit, analogue circuits too, with 2.1 only (reported); [linndrumcass](https://sourceforge.net/projects/linndrumcass/) for tapes; labels for Ghidra in the [quick start](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | ERASE + LOAD erases every pattern and song with no question (documented: [K1](https://wiki.jamtronix.com/linndrum/menu-map/index.md#K1)); an "everything" tape replaces them all ([K3](https://wiki.jamtronix.com/linndrum/menu-map/index.md#K3)); if `0x2022` isn't `0xA5` at start-up the pattern memory is set up afresh ([B2](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md#B2), code) |
| I13 | How a custom build gets in | two new 2732 EPROMs at U14 and U13, undone by refitting the originals (inferred); there is no loader to go through ([U1](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md#U1), documented); no custom program is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: no MIDI. Sync, trigger and CV sockets restated instead | [midi-documented.md](https://wiki.jamtronix.com/linndrum/midi-documented/index.md) |
| S2 | Undocumented MIDI | none; one undocumented panel function found | [midi-undocumented.md](https://wiki.jamtronix.com/linndrum/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, from the service manual and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp) | [hardware.md](https://wiki.jamtronix.com/linndrum/hardware/index.md) |
| S4 | Boot and firmware update | two builds, the start of the code | [boot-and-firmware.md](https://wiki.jamtronix.com/linndrum/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | memory and tape layout, reported by [linndrumcass](https://sourceforge.net/projects/linndrumcass/), partly confirmed in the code | [file-formats.md](https://wiki.jamtronix.com/linndrum/file-formats/index.md) |
| S6 | Menu map | the main modes; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/linndrum/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **There are 98 patterns, not 49**: keep the second digit held after choosing a pattern and the program adds 49 to its number. The owner's manual read here describes 49; the total of 98 (42 preset, 56 user) is reported by [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum) | code (2.1, 3.1); untried on a unit |
| F2 | Tapes in an older 49-pattern layout are recognised and converted as they load | code (2.1, 3.1) |
| F3 | **Eight drums share one converter and one clock**, taking turns, so they share one pitch. The LM-1 has a converter and clock for each | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| F4 | Only snare and sidestick, and the toms and congas, have clocks of their own, so only these can be tuned | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| F5 | Version 3.1 also looks for memory above the standard 8 KB; 2.1 does not | code |

Side by side: [LM-1, LinnDrum and Linn 9000 compared](https://wiki.jamtronix.com/topics/compare-linn-lm1-linndrum-9000/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/linndrum/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
