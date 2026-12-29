# Novation Bass Station (keyboard, Rack, Super)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation |
| I2 | Model(s) covered | the original analogue family: the two-octave **BassStation keyboard** (1993), the 1U **BassStation Rack** and the 1U **Super Bass Station** (1997). The later Bass Station II has [its own folder](https://wiki.jamtronix.com/bass-station-2/index.md) |
| I3 | Firmware studied | **Rack v1.5**, read, disassembled and run in an emulator; addresses in this folder are for it. **Super v1.9** only identified and hashed. The keyboard's program is inside its CPU and has not been read |
| I4 | Units examined | none |
| I5 | Findings as of | 26 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | keyboard 1993, Super 1997 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Novation_Digital_Music_Systems)); Rack 1995 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp); its MIDI chart is dated 1 April 1995) |
| I8 | Latest official firmware | not found: no version list from Novation. The highest builds seen are Rack v1.5 and Super v1.9 |
| I9 | Program storage | EPROM on the Rack (32 KB) and Super (64 KB), inside the CPU on the keyboard (reported, code); whether the EPROMs are socketed is not stated; user programs and settings sit in an EEPROM ([V1 to V3](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#firmware-images), [C2, C3](https://wiki.jamtronix.com/bass-station/hardware/index.md#C2)) |
| I10 | Update path | EPROM swap on the Rack and Super (code, documented); no update message is in the Rack's SysEx code and none is in the manuals; the keyboard's route is not known ([U1](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | [MAME](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp)'s MN1880 decoder, and the [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack) Rack core, with its [firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/bsrack/docs/firmware.md), which runs v1.5 (reported, code); the v1.5 listing here was made with a recursive-descent pass over that decoder ([T1, T2](https://wiki.jamtronix.com/bass-station/sources/index.md#tools)) |
| I12 | Hazards | An all dump overwrites the Rack's user programs unless WRITE is on Protect (code); a type `02` dump with a wrong byte overwrites them too ([R2, R3](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md#R3)), and v1.5 has no way to restore them itself (reported: [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [K2](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#K2)); SAVE + WRITE at power-on refills the Super's 150 RAM programs with the factory sounds (documented, [K1](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#K1)); moving all 17 knobs at once can hang v1.5 until power-off (reported: [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [U3](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#U3)) |
| I13 | How a custom build gets in | New EPROMs in the Rack or Super, undone by refitting the old chips (inferred); untried; no route is known for the keyboard, whose program is inside its CPU ([U1, U2](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#firmware-update), [V1](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md#V1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for all three models, from their manuals | [midi-documented.md](https://wiki.jamtronix.com/bass-station/midi-documented/index.md) |
| S2 | Undocumented MIDI | the Rack's SysEx dumps, byte by byte, and which controllers reach the sound; the Super's not studied | [midi-undocumented.md](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the Rack, from its code and the [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp) emulations | [hardware.md](https://wiki.jamtronix.com/bass-station/hardware/index.md) |
| S4 | Boot and firmware update | versions, start-up, the chip-swap upgrade; the Super's factory restore | [boot-and-firmware.md](https://wiki.jamtronix.com/bass-station/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the Rack's 34-byte program and its settings | [file-formats.md](https://wiki.jamtronix.com/bass-station/file-formats/index.md) |
| S6 | Menu map | the Rack: complete at the level of modes and utility pages, from its manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/bass-station/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The Rack uses the same CPU family as the [Drum Station](https://wiki.jamtronix.com/drum-station/index.md), whose CPU is even marked "NOVATION BASS STATION". The two boards place their chips at different addresses, so neither program runs unchanged on the other | code; reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/basssta.cpp)) |
| F2 | Its three SysEx dumps are decoded: single (76 bytes), single for the keyboard (72) and all (4,100), each byte sent as two nibbles, high one first | code (v1.5 run in an emulator) |
| F3 | On v1.5 an "all" dump is refused with the WRITE switch on Protect. The manual says it overwrites everything whatever the switch says | code (v1.5 run in an emulator) |
| F4 | Moving all 17 knobs within a few seconds of each other can hang v1.5 until it is switched off | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); not tried on a unit |
| F5 | The oscillators are timed by the CPU; filter, mixer and amplifier are analogue, steered by eight control voltages from one 12-bit converter 250 times a second | code; reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |

## Sources

[sources.md](https://wiki.jamtronix.com/bass-station/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
