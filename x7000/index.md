# Akai X7000 and S700

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Professional) |
| I2 | Model(s) covered | X7000 Sampling Keyboard (61 keys) and S700 MIDI Digital Sampler (2U rack, the same sampler without keys). The X3700, listed beside them by the [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) page, is mentioned only |
| I3 | Firmware studied | X7000 1.2 and 1.6, S700 1.6 and 2.1, read off line: the SysEx parser and the hidden RAM test; the hardware-latch addresses are [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1986, both (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)); the S700 in 1987 by [Sound On Sound](https://www.soundonsound.com/reviews/akai-s700) |
| I8 | Latest official firmware | S700 2.1, X7000 1.6, the newest [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) carries (reported); [polynominal.com](https://www.polynominal.com/akai-s700) names 1.6 as the S700's latest |
| I9 | Program storage | one 16 KB EPROM, a TMM27128 on the S700 (reported: [V4](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#V4), [P2](https://wiki.jamtronix.com/x7000/hardware/index.md#P2)); the X7000's keyboard processor has a 4 KB mask ROM inside the chip (reported: [V3](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#V3)); whether the EPROM is socketed is not known |
| I10 | Update path | EPROM swap; there is no loader, and the keyboard processor's program can't be changed (reported, inferred: [U1](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | a Z80 disassembler (reported: [P1](https://wiki.jamtronix.com/x7000/hardware/index.md#P1)); [MAME's `x7000` driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) emulates the S612, S700 and X7000 but is not yet working (reported: [A1](https://wiki.jamtronix.com/x7000/sources/index.md#A1)); [HxC](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) and [FlashFloppy](https://github.com/keirf/FlashFloppy/wiki/Quick-Disk) Quick Disk firmware stand in for the drive (reported: [A2](https://wiki.jamtronix.com/x7000/sources/index.md#A2), [A3](https://wiki.jamtronix.com/x7000/sources/index.md#A3)) |
| I12 | Hazards | the hidden RAM test runs without end until power-off (code, inferred: [T4](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#T4)); what it leaves in sample memory is not stated; SysEx can set global parameters and program and voice data (code: [F8](#F8)) |
| I13 | How a custom build gets in | a new 16 KB EPROM in place of the program chip (reported, inferred: [U1](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#U1)); undone by refitting the original (inferred); the four read builds' checksums match MAME's (code: [Firmware images](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#firmware-images)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channel messages and the nine MIDI modes, from the S700 manual; SysEx only as Akai's statement that it shares the S900's sample dump | [midi-documented.md](https://wiki.jamtronix.com/x7000/midi-documented/index.md) |
| S2 | Undocumented MIDI | the shared Akai `F0 47` SysEx state machine (ops `01`,`04`,`05`,`06`,`08`,`0A`) and the Universal Sample Dump Standard, read from the code; no screen-read or key-inject path over MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/x7000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, memory banks and the X7000's keyboard processor, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) | [hardware.md](https://wiki.jamtronix.com/x7000/hardware/index.md) |
| S4 | Boot and firmware update | ROM versions; EPROM swap only; a hidden RAM test, read from the program | [boot-and-firmware.md](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md) |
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
| F7 | **A hidden RAM test**: on the X7000 1.2, entered by holding six notes (37, 39, 42, 44, 46, 49), on the S700 by holding Play Back; it tests every voice bank without end. X7000 1.6 drops it | code ([boot-and-firmware.md](https://wiki.jamtronix.com/x7000/boot-and-firmware/index.md#hidden-ram-test)); the entry details partly inferred |
| F8 | **One SysEx parser for both models**: an Akai `F0 47` state machine (ops `01`,`04`,`05`,`06`,`08`,`0A`) that requests and sets global parameters and program/voice data, plus the S900's pre-standard `F0 7E` sample dump (a request is sub `00`, where the later standard uses `03`; `F0 7F` not accepted). Ops `05`/`06` write a flag that is never read back — inert here, the ancestor of the S900/S950 dump gate. No remote-panel path over MIDI | code ([midi-undocumented.md](https://wiki.jamtronix.com/x7000/midi-undocumented/index.md#messages)); the flag's purpose inferred |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/x7000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
