# Drumtraks

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Sequential Circuits |
| I2 | Model(s) covered | the Model 400 Drumtraks |
| I3 | Firmware studied | none read. Sequential's operation manual (November 1983), its MIDI implementation of 17 December 1983 and the service data of December 1983; versions 0.4 and 0.5 claimed only by a seller of copied EPROMs, unverified |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | early 1984, at US$1,295 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Drumtraks)); manual dated November 1983 (documented) |
| I8 | Latest official firmware | not confirmed; a seller of copied EPROMs claims 0.5 (unverified); no Sequential document names a version |
| I9 | Program storage | One 2764 EPROM (8 KB), U206, in a socket (documented: [service data](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)); read from address 0 at reset ([boot-and-firmware.md](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#firmware-images)); songs and patterns in four battery-backed 2 KB RAMs ([P3](https://wiki.jamtronix.com/drumtraks/hardware/index.md#P3)) |
| I10 | Update path | A new EPROM from Sequential, swapped by hand (documented: [service data](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)); old chips went back with an RMA form ([U1](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#U1)); the versions are unconfirmed ([firmware images](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#firmware-images)) |
| I11 | Tools to start with | Ghidra's Z80 setting for the EPROM (inferred from the documented CPU, [P1](https://wiki.jamtronix.com/drumtraks/hardware/index.md#P1)); the documented program dump gives the memory layout ([file-formats.md](https://wiki.jamtronix.com/drumtraks/file-formats/index.md)); [DrumTraqs](https://www.fullbucket.de/music/drumtraqs.html) recreates the unit as a plug-in that simulates its Z80 system (reported), but whether it runs Sequential's program is not stated |
| I12 | Hazards | A received program dump replaces all memory, with no channel or device number (documented); 7 + 8 + 9 + INC + DEC clears all memory ([K2](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#K2)); ENTER + 7 and ENTER + 8 halt the unit when their loop test fails ([K8](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#K8)) |
| I13 | How a custom build gets in | A new 2764 EPROM in socket U206 (inferred); undone by refitting the old chip ([U4](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#U4), inferred); no modified firmware is known ([hardware.md](https://wiki.jamtronix.com/drumtraks/hardware/index.md#logical-modified-firmware)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Sequential's implementation with byte tables: notes, song select, clock, Start, Stop, omni, a SysEx pattern marker and the program dump and its request, with the dump's memory layout | [midi-documented.md](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the specification page and the implementation disagree on Song Position, Continue and System Reset | [midi-undocumented.md](https://wiki.jamtronix.com/drumtraks/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level from the service data: Z80A, 8253 timer, MIDI UART, per-channel converters; memory map in part | [hardware.md](https://wiki.jamtronix.com/drumtraks/hardware/index.md) |
| S4 | Boot and firmware update | one EPROM, swapped to update; **the manual's "hidden functions": MIDI and clock loop-back tests, clear-all-memory, dump request** | [boot-and-firmware.md](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the program dump's layout (pointers, songs, patterns, events), from Sequential's implementation | [file-formats.md](https://wiki.jamtronix.com/drumtraks/file-formats/index.md) |
| S6 | Menu map | the two function selectors, build mode, cassette and hidden functions, from the operation manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/drumtraks/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A program dump request, `F0 01 00 F7`, makes the unit send its whole memory** as `F0 01 06`, 15,360 nibbles, `F7`; a received dump replaces the whole memory. Neither carries a channel or device number | documented ([Sequential, 400 Drumtraks MIDI implementation, 17 Dec 1983](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| F2 | The dump is the memory image: song pointers, pattern pointers, songs, free space, patterns, with every event's time, accent, drum, and optional volume and pitch documented | documented ([MIDI implementation](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| F3 | Service tests in the panel: **ENTER + 7 loops MIDI In to Out, ENTER + 8 loops Clock In to Out**, and the unit halts if either fails. **7 + 8 + 9 + INC + DEC** clears all memory | documented ([Sequential, Drumtraks operation manual, "Hidden functions"](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| F4 | A SysEx "pattern marker", `F0 01 7F F7`, goes out just after the first clock of each pattern played, except the one that starts the song or pattern | documented ([MIDI implementation](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| F5 | Powers up in omni mode on basic channel 15; key events are sent only after ENTER + 4 | documented |
| F6 | Six sound channels, each its own 8-bit converter clocked by a voltage-controlled oscillator, so every sound is tunable; the bass and tom channels add a filter that follows the tuning | documented ([Sequential, Drumtraks service data, Dec 1983](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)) |
| F7 | Its single-chip sound ROMs take LinnDrum chips | reported ([Electronics & Music Maker, March 1984](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581); [Wikipedia](https://en.wikipedia.org/wiki/Drumtraks)) |

Related: [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md), whose sound chips fit; [Prophet 2002](https://wiki.jamtronix.com/prophet-2002/index.md), a later Sequential sampler using the same maker ID; [DMX](https://wiki.jamtronix.com/dmx/index.md) and [Drumulator](https://wiki.jamtronix.com/drumulator/index.md), its rivals.

## Sources

[sources.md](https://wiki.jamtronix.com/drumtraks/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
