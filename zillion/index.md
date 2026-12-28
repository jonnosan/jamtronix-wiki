# Future Retro Zillion

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Future Retro (2014) |
| I2 | Model(s) covered | Zillion: a single-track algorithmic MIDI sequencer modelled on the Triadex Muse (counters and a 32-bit shift register), with no sound of its own; MIDI in, thru and out, a 2-line display, four soft keys, +/− and a circular touch pad |
| I3 | Firmware studied | **none read.** The original OS and V1.02 as documented |
| I4 | Units examined | one, opened and looked at on 24 Dec 2026; nothing was sent to it |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2014 (documented: [future-retro.com](https://www.future-retro.com/)) |
| I8 | Latest official firmware | V1.02 (documented) |
| I9 | Program storage | A socketed, pre-programmed 28-pin ATmega at U2, labelled OS 1.02 (documented, measured 24 Dec 2026); the exact part is not read ([hardware.md](https://wiki.jamtronix.com/zillion/hardware/index.md#H4)); no file is published, so the chip holds the only copy ([B3](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#B3), inferred) |
| I10 | Update path | A new processor at U2, fitted with the unit open (documented); no update over MIDI ([U1](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | AVR tools, as the chip is an ATmega (measured 24 Dec 2026); the exact part, and whether its memory can be read out, are not known ([Q1](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#Q1)); no emulator known |
| I12 | Hazards | Reading or reprogramming U2 risks the only copy of the firmware (inferred); holding − at power-on resets the settings and user scales, kept only by a save ([K2](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#K2), documented) |
| I13 | How a custom build gets in | A new chip at U2, with firmware written from scratch or read out and changed (inferred); undone by refitting the old chip ([U2](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#U2), [U3](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md#U3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manual and the V1.02 addendum restated; no chart or SysEx is published | [midi-documented.md](https://wiki.jamtronix.com/zillion/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet studied (no firmware read) | [midi-undocumented.md](https://wiki.jamtronix.com/zillion/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the firmware sits in a socketed ATmega (U2); the exact part is not read | [hardware.md](https://wiki.jamtronix.com/zillion/hardware/index.md) |
| S4 | Boot and firmware update | updates are a chip swap; the power-on reset; the serial-number display | [boot-and-firmware.md](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | one saved setup and 83 user scales in non-volatile memory; not decoded | [file-formats.md](https://wiki.jamtronix.com/zillion/file-formats/index.md) |
| S6 | Menu map | complete: 16 modes chosen on the touch pad, the save and reset prompts, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/zillion/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **No stored patterns**: the sequence is computed live from counters and a 32-bit shift register, as in the Triadex Muse; melody, rhythm, velocity and theme each take their bits from chosen counters or register taps, and the theme feeds the register back | documented |
| F2 | The shift register's feedback is one of **36 "parity" types** per soft key; which logic each number selects is not published ([elektronauts thread](https://www.elektronauts.com/t/future-retro-zillion/16404?page=2)) | documented (36 types); reported (the AND/OR/XOR reading) |
| F3 | **The firmware is in a socketed, pre-programmed processor (U2)**: an update is a chip swap, with no update over MIDI | documented ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), seen as a search excerpt only) |
| F4 | **Holding − at power-on** resets everything and shows the **unit's serial number** while held | documented |
| F5 | MIDI in takes clock (follow Start, Stop and tempo) and notes (enter scale notes or transpose); no program change, CC or SysEx is documented; Continue and Song Position Pointer are not mentioned | documented |
| F6 | No alternative firmware, firmware file, schematic, SysEx or reverse-engineering project was found | inferred (searched 20 Dec 2026) |
| F7 | U2 is a **28-pin Atmel AVR (ATmega)** in a socket, with a 16.00 MHz resonator beside it and a label reading OS 1.02; the part number is under the label | measured 24 Dec 2026 |

## Sources

[sources.md](https://wiki.jamtronix.com/zillion/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
