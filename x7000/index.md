# Akai X7000 and S700

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Professional) |
| I2 | Model(s) covered | X7000 Sampling Keyboard (61 keys) and S700 MIDI Digital Sampler (2U rack, the same sampler without keys). The X3700, listed beside them by the [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) page, is mentioned only |
| I3 | Firmware studied | none read. X7000 versions 1.2 and 1.6 and S700 versions 1.6 and 2.1 are known from others' work; no addresses in this folder are ours, they are [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1986, both (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)); the S700 in 1987 by [Sound On Sound](https://www.soundonsound.com/reviews/akai-s700) |
| I8 | Latest official firmware | S700 2.1, X7000 1.6, the newest [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) carries (reported); [polynominal.com](https://www.polynominal.com/akai-s700) names 1.6 as the S700's latest |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channel messages and the nine MIDI modes, from the S700 manual; SysEx only as Akai's statement that it shares the S900's sample dump | [midi-documented.md](https://wiki.jamtronix.com/x7000/midi-documented/index.md) |
| S2 | Undocumented MIDI | a sample dump and a parameter message, from [ConvertWithMoss's notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md) (reported) | [midi-undocumented.md](https://wiki.jamtronix.com/x7000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, memory banks and the X7000's keyboard processor, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) | [hardware.md](https://wiki.jamtronix.com/x7000/hardware/index.md) |
| S4 | Boot and firmware update | ROM versions; EPROM swap only | [boot-and-firmware.md](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the Quick Disk medium; its data layout not decoded | [file-formats.md](https://wiki.jamtronix.com/x7000/file-formats/index.md) |
| S6 | Menu map | the S700's buttons and their screens, from its manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/x7000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The same sound hardware as the [S612](https://wiki.jamtronix.com/s612/index.md)**: a Z80 sets up two 8237-type DMA controllers that feed six 12-bit DACs, paced by 8253 timers, with six MF6 filters | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| F2 | **Memory is three banks of 64 K 12-bit words, eight with the ASK70**: each voice sees its own bank, which is why memory is shared out evenly rather than by need | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); the consequence inferred. Others give 256, 288 or 448 KB |
| F3 | The X7000 has a second processor, a mask-programmed NEC µPD78C11, that scans the keys and wheels and passes them to the Z80 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| F4 | It shares the S900's pre-standard sample dump, so samples move to and from an S900 or S950 over MIDI | documented (Akai's S900 addendum) |
| F5 | At power-on every program is filled with a sine-wave test tone until a sample replaces it | documented |
| F6 | The built-in 2.8" Quick Disk drive holds one sample a side; working replacements are Gotek-type emulators with the [HxC](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) or [FlashFloppy](https://github.com/keirf/FlashFloppy/wiki/Quick-Disk) Quick Disk firmware | documented; reported |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/x7000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
