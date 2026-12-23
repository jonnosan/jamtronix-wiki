# Behringer DSP2024P: documented MIDI

The DSP2024P's own user manual was not in hand for this read, so the documented picture here is taken from the
**FX2000 sibling manual** and is tagged `documented` with that caveat; where the DSP2024P's own firmware confirms a
detail it is tagged `code`. The FX2000 is the DSP2024P's "3D" successor and shares its MIDI design, but the two are
not proven identical.

## Sources

[sources.md](https://wiki.jamtronix.com/dsp2024p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Maker ID | `00 20 32` (Behringer / Music Tribe) | code (in the SysEx frame) |
| C2 | Channel | one MIDI channel, or OFF (MIDI disabled) | documented |
| C3 | Program change | selects a preset, when the PRGM mode allows it | documented |
| C4 | Controllers | continuous controllers edit parameters, when the CONT mode allows it | documented |
| C5 | SysEx | a whole-unit bulk dump out, and a dump-receive-enable to load it back | documented; code (the frame) |

## Messages

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| M1 | Program Change | recall a preset (1–100), subject to the SETUP → MIDI → PRGM mode (BOTH / RECV / SEND / OFF) | documented |
| M2 | Control Change | edit parameters; SETUP → MIDI → CONT sets the direction (BOTH / RECV / SEND) | documented |
| M3 | Store-enable (a CC) | SETUP → MIDI → STOR gates whether an incoming message may overwrite a preset | documented |
| M4 | System Exclusive out | SETUP → MIDI → DUMP → **GO** transmits the whole unit (all presets and settings); the display shows `DONE` when finished | documented; code |
| M5 | System Exclusive in | SETUP → MIDI → DUMP → **DREN** (dump-receive-enable) loads a dump back; audio is muted during the transfer | documented; code |

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| D1 | The MIDI implementation chart lists System Exclusive as sent/received for the bulk dump only. In fact the firmware answers a **family of undocumented SysEx commands** (identify, read, dump-on-request) that the chart does not mention — see [midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md) | code |
| D2 | The documented bulk dump is the **same `4F` whole-unit dump** reachable undocumented over SysEx on request, so a controller need not drive the panel to back the unit up | code |
| D3 | The MIDI channel can be set to OFF, which disables all MIDI including the SysEx commands | documented |

The parameter/controller numbers are not reproduced here: they were not read from the DSP2024P image, and the
FX2000 chart is a sibling's, not this unit's.
