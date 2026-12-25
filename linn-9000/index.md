# Linn 9000

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Linn Electronics; later supported by Forat Electronics |
| I2 | Model(s) covered | Linn 9000. The LinnSequencer (same disk format, a related program) and Forat F9000 are mentioned only |
| I3 | Firmware studied | 5.17 (1985) and 6.62 (1986): text, start-up and MIDI input read; the rest not disassembled |
| I4 | Units examined | none |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1984 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)) |
| I8 | Latest official firmware | 5.17 is the last sent out by Linn (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)); 6.62 names Forat as its contact (code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | notes, tracks, options, from the manual; no chart exists in it | [midi-documented.md](https://wiki.jamtronix.com/linn-9000/midi-documented/index.md) |
| S2 | Undocumented MIDI | clock, start and song position read from both programs; no SysEx handling | [midi-undocumented.md](https://wiki.jamtronix.com/linn-9000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, options included | [hardware.md](https://wiki.jamtronix.com/linn-9000/hardware/index.md) |
| S4 | Boot and firmware update | EPROM layout, reset, memory clear | [boot-and-firmware.md](https://wiki.jamtronix.com/linn-9000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk, sounds, sequences and tape, reported by [linn9000fs](https://sourceforge.net/projects/linn9000fs/) and [linn9000cass](https://sourceforge.net/projects/linn9000cass/) | [file-formats.md](https://wiki.jamtronix.com/linn-9000/file-formats/index.md) |
| S6 | Menu map | the main screens; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/linn-9000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Version 5.17 ignores MIDI clock, start and stop; 6.62 follows them, and song position too** | code; untried on a unit |
| F2 | Both programs ignore SysEx, so nothing can be edited or dumped over MIDI | code |
| F3 | It returns to the LM-1's plan of a converter and clock for every voice, now with computer-controlled pitch and level | documented |
| F4 | Sampled sounds play from RAM by DMA through the same converter as the built-in sound; no processor touches the audio | documented |
| F5 | Its hi-hat sound chips hold the [LinnDrum's](https://wiki.jamtronix.com/linndrum/index.md) hi-hat byte for byte | code (dumps compared) |

Side by side: [LM-1, LinnDrum and Linn 9000 compared](https://wiki.jamtronix.com/topics/compare-linn-lm1-linndrum-9000/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/linn-9000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
