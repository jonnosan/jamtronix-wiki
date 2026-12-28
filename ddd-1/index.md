# Korg DDD-1 (and DDD-5)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the DDD-1 "Dynamic Digital Drums", with its DSB-1 sampling board. The DDD-5 (1987), a cheaper model with presets and no sampling, is noted where sources cover it |
| I3 | Firmware studied | none read. Korg's owner's manual (MIDI implementation, chart, system reset) and the DSB-1 manual; Korg's service manual (chips, memory map, sound path) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1986 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1); reviews from Sep 1986, e.g. [Making Music](https://www.muzines.co.uk/articles/korg-ddd-1-drum-machine/6937)); DDD-5 1987 (reported: [Making Music, Aug 1987](https://www.muzines.co.uk/articles/korg-ddd5/13146)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | One 27C256 program EPROM, IC5, 32 KB (documented: service manual); whether it is socketed is not stated ([V1](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#V1), [P2](https://wiki.jamtronix.com/ddd-1/hardware/index.md#P2)) |
| I10 | Update path | none from Korg found: a new program EPROM is the only route (inferred: [U1](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#U1)); no version list or loader |
| I11 | Tools to start with | the uPD78xx module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) for the µPD78C10 (documented: service manual names the CPU); [MAME's upd7810 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/upd7810) runs the CPU; no emulator of the whole unit is known |
| I12 | Hazards | Sequence data received in MIDI LOAD replaces patterns, songs and settings (documented: [S1](https://wiki.jamtronix.com/ddd-1/midi-documented/index.md#S1)); +1/YES with −1/NO at power-on resets everything ([K1](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#K1)); cards must not go in or out with the power on ([B2](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#B2)) |
| I13 | How a custom build gets in | a replacement program EPROM, undone by refitting the original (inferred); save memory to a RAM card, tape or SysEx first, though the battery-backed RAM should survive ([U2](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#U2), inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from Korg's owner's manual: notes with decay and tune notes, per-key transmit channels, program change to instrument settings, song select and position, clock, and **six SysEx messages** for dumps and a device ID | [midi-documented.md](https://wiki.jamtronix.com/ddd-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found | [midi-undocumented.md](https://wiki.jamtronix.com/ddd-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | connectors from Korg; chips, memory map and sound path from the service manual | [hardware.md](https://wiki.jamtronix.com/ddd-1/hardware/index.md) |
| S4 | Boot and firmware update | a system reset at power-on; the program on a 27C256 EPROM; no test mode in the service manual | [boot-and-firmware.md](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media and what each moves; the SysEx block framing; the card layouts in outline, from the service manual; contents not decoded | [file-formats.md](https://wiki.jamtronix.com/ddd-1/file-formats/index.md) |
| S6 | Menu map | complete at the level of Korg's six-by-eight function matrix; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/ddd-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | SysEx is `F0 42 30 12 …`: Korg ID, format `30` with no channel in it, model `12` (the SQD-1's model `07` takes its place when the DDD-1 saves to an SQD-1). A computer can ask for the whole memory with `F0 42 30 12 10 F7` and send it back; it travels as `48` blocks of up to 56 bytes (57 in the first), closed by a `4F` block | documented ([Korg, DDD-1 owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)) |
| F2 | It answers Korg's old device inquiry, `F0 42 40 F7`, with `F0 42 30 12 F7` | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)) |
| F3 | Notes 25–71 play the voices; notes 9–24 set the decay and 72–96 the tuning of the next notes, a scheme the review compares with Sequential's | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)); reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) |
| F4 | Each instrument key can transmit on its own MIDI channel, though the unit receives on one | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)) |
| F5 | **+1/YES and −1/NO held at power-on** erase all patterns, songs and instrument settings | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)) |
| F6 | The DSB-1 board samples at 12 bits with analogue companding, 23.3–100 kHz, up to 1.87 s, and keeps its samples about ten days on its own battery; reviews give 3.2 s | documented ([Korg, DSB-1 manual](https://www.korg.com/us/support/download/manual/1/345/3733/)); reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) |

Related: [DSM-1](https://wiki.jamtronix.com/dsm-1/index.md), Korg's sampler of the same period, with the same `F0 42 4n` device inquiry; [SR-16](https://wiki.jamtronix.com/sr-16/index.md) and [RZ-1](https://wiki.jamtronix.com/rz-1/index.md), other drum machines of the time.

## Sources

[sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
