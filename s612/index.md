# Akai S612

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai |
| I2 | Model(s) covered | S612 MIDI Digital Sampler, 2U rack, with its MD280 Quick Disk drive |
| I3 | Firmware studied | 1.0 and 1.1 (Z80, 8 KB each), read off line from the EPROM images. The hardware addresses are [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp); the SysEx dispatch and the sample-RAM write are from the read |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1985 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [Vintage Synth Explorer](https://vintagesynth.com/akai/s612)); reviewed in May 1985 ([Electronics & Music Maker](https://www.muzines.co.uk/articles/akai-s612/9029)) |
| I8 | Latest official firmware | 1.1, the newer of the two [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) carries (reported) |
| I9 | Program storage | One 8 KB EPROM holding the Z80 program (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); whether it is socketed is not stated; sample memory is empty at power-on ([P2](https://wiki.jamtronix.com/s612/hardware/index.md#P2), [B2](https://wiki.jamtronix.com/s612/boot-and-firmware/index.md#B2)) |
| I10 | Update path | EPROM swap, no loader (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), inferred); detail in [U1](https://wiki.jamtronix.com/s612/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)'s s612 driver, not yet working, holds the hardware map (reported); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads its SysEx sample blocks; the [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) stands in for the MD280 ([A1](https://wiki.jamtronix.com/s612/sources/index.md#A1), [A5](https://wiki.jamtronix.com/s612/sources/index.md#A5)) |
| I12 | Hazards | SysEx `@` overwrites the sample RAM, gated only by the MIDI channel (code); no mode, handshake or edit lock stops it ([K3, K4](https://wiki.jamtronix.com/s612/midi-undocumented/index.md#K3)) |
| I13 | How a custom build gets in | A new 8 KB EPROM, undone by refitting the old one (inferred); untried; there is no loader ([U1](https://wiki.jamtronix.com/s612/boot-and-firmware/index.md#U1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channel messages, channels and modes, from the owner's manual; SysEx is listed as received but not described | [midi-documented.md](https://wiki.jamtronix.com/s612/midi-documented/index.md) |
| S2 | Undocumented MIDI | the Akai-proprietary sample-dump command set, read from the firmware (code) and matching [ConvertWithMoss's notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md); a third-party board adds control by MIDI CCs | [midi-undocumented.md](https://wiki.jamtronix.com/s612/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, memory map and the analogue controls' converter, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) | [hardware.md](https://wiki.jamtronix.com/s612/hardware/index.md) |
| S4 | Boot and firmware update | two versions; EPROM swap only | [boot-and-firmware.md](https://wiki.jamtronix.com/s612/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | Quick Disk and cassette as media; the data layout not decoded | [file-formats.md](https://wiki.jamtronix.com/s612/file-formats/index.md) |
| S6 | Menu map | complete at the level of modes, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/s612/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **One sample at a time, played on six voices**, 12-bit, 1 to 8 seconds; the key held before sampling sets the rate (C2 4 kHz to C5 32 kHz) | documented |
| F2 | **Its sound hardware is the S700's and X7000's in small**: a Z80, two DMA controllers, timers and six 12-bit DACs, with 32 K words of sample memory in one bank | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| F3 | **The panel's knobs and sliders are read by an 8-channel converter**: tune, start, end, the LFO's speed, depth and delay, filter, decay. They are not stored with the sample except the tuning | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); documented (tuning) |
| F4 | Besides the MD280 Quick Disk, both firmware versions can save to a Commodore cassette recorder; the socket was dropped early in production | documented (the cassette); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| F5 | MIDI reception is channels 1 to 9 or omni, shown on a single digit | documented |
| F6 | Third-party upgrades: the [Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info) puts start, end, filter and vibrato under MIDI control; a drive emulator replaces the MD280 | reported |
| F7 | **The SysEx is Akai's own pre-SDS set**: commands `@ A B D E`, replies `M N D`, headed `F0 47 dev <letter>` and gated by the MIDI channel only; `@` overwrites the sample RAM. No Universal Sample Dump Standard, and no memory poke/execute/peek (those are the later S900 and S950) | code |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s612/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
