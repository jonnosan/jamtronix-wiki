# Alesis DM Pro

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis Studio Electronics |
| I2 | Model(s) covered | the **DM Pro** (1999), a 1U 64-voice drum module with 16 trigger inputs, a Q20-derived effects processor and a PCMCIA card slot for ROM QCards and SRAM or flash cards. Relatives here: the [HR-16](https://wiki.jamtronix.com/hr-16/index.md), [SR-16](https://wiki.jamtronix.com/sr-16/index.md), [SR18](https://wiki.jamtronix.com/sr18/index.md) and [QuadraVerb](https://wiki.jamtronix.com/quadraverb/index.md); its siblings the DM5 and the QS synthesizers (which share the card format) are not covered |
| I3 | Firmware studied | none read. The manual's example shows main software v1.00 with trigger software 1.00; Alesis's own preset bank names v1.02. No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1999: the SysEx specification is dated 25 Jan 1999 and the unit was reviewed June 1999 (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/alesis-dm-pro)) |
| I8 | Latest official firmware | 1.02 is the newest version Alesis names ([product page](https://www.alesis.com/products/view/dm-pro-drum-module), documented); no update file is published |
| I9 | Program storage | not known; two programs, main and trigger, each with its own version ([V1](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#V1), documented) |
| I10 | Update path | not known; Alesis published no update file or loader, so a chip change is most likely ([U1](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#U1), inferred) |
| I11 | Tools to start with | not known; the CPU is not named; for the card and SysEx side, [JSynthLib's DM Pro driver](https://github.com/jpcaruana/jsynthlib/tree/master/src/main/java/org/jsynthlib/drivers/alesis/dmpro) (reported) |
| I12 | Hazards | SysEx can erase and write any 128 KB sector of a flash card with no prompt (documented); see [X9](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md#X9); card load replaces the user bank ([K2](https://wiki.jamtronix.com/dm-pro/menu-map/index.md#K2)) |
| I13 | How a custom build gets in | not known; the documented card protocol carries data, not code ([U2](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#U2)); a ROM change is the likely route (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Alesis's SysEx specification v1.00 (every opcode, the packing, the data layouts), the device inquiry, the chart | [midi-documented.md](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read; opcodes `04`, `05`, `0D`, `16`, `17` are unassigned | [midi-undocumented.md](https://wiki.jamtronix.com/dm-pro/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications; the card interface; no chip identified | [hardware.md](https://wiki.jamtronix.com/dm-pro/hardware/index.md) |
| S4 | Boot and firmware update | a version display, a re-initialise key; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the documented dump layouts; flash and SRAM cards (8 banks on 512 KB; up to 8 MB of samples) | [file-formats.md](https://wiki.jamtronix.com/dm-pro/file-formats/index.md) |
| S6 | Menu map | pages: the three modes and the store functions; a script can edit any parameter by SysEx but not press keys | [menu-map.md](https://wiki.jamtronix.com/dm-pro/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The card slot is reachable over MIDI**: SysEx opcodes `11` erase a 128 KB sector, `12` write a 1 KB block (8-for-7 packed, with a 7-bit sum), `13` read a 1 KB block back, and the unit answers ACK `14` or NACK `15` with an error code; Alesis's Sound Bridge builds flash sound cards this way through the DM Pro | documented ([SysEx specification v1.00](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf)) |
| F2 | Opcode `10` edits **any parameter by mode, function, page and drum**, and the unit shows the edit on its display; `18` moves the display as Note Chase does | documented |
| F3 | The cards must be 5 V flash with 64 KB sectors that answer Am29F040 commands; the unit cannot tell a card's size, so a sender that goes past the end can alias onto lower sectors | documented |
| F4 | The DM Pro answers a Universal Device Inquiry: family `19 00`, member `00 00`, then the software version as four ASCII digits | documented |
| F5 | Two version numbers, the main program's and the trigger program's (KIT, then both CURSOR keys held), point to a separate trigger processor with its own program | documented; inferred (the processor) |
| F6 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
