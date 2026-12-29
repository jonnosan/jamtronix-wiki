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
| C4 | Controllers | CC 0 and 102–116 (below), when the CONT mode allows it | code; documented |
| C5 | SysEx | a whole-unit bulk dump out, and a dump-receive-enable to load it back | documented; code (the frame) |

## Messages

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| M1 | Program Change | recall a preset (0–99) from the bank last chosen by CC 0, subject to the SETUP → MIDI → PRGM mode (BOTH / RECV / SEND / OFF) | documented; code |
| M2 | Control Change | edit parameters; SETUP → MIDI → CONT sets the direction (BOTH / RECV / SEND / OFF). A value above the effect's highest is taken as the highest | documented; code |
| M3 | CC 112, store | writes the current settings to a preset, if SETUP → MIDI → STOR is on; it is off after every power-on | documented; code |
| M4 | System Exclusive out | SETUP → MIDI → DUMP → **GO** transmits the whole unit (all presets and settings); the display shows `DONE` when finished | documented; code |
| M5 | System Exclusive in | the **DREN** page (dump-receive-enable) loads a dump back; audio is muted during the transfer. It is started on the panel only, never by a message | documented; code |
| M6 | MIDI clock and other real-time messages | ignored: dropped as they arrive. Whether any is sent was not looked for | code |

### Controllers

The numbers are read from the unit's own dispatch table and are the same as in the FX2000 manual [code; documented]:

All rows: code (the unit's dispatch table); documented (the FX2000 manual gives the same numbers).

| ID | CC | Sets |
|---|---|---|
| CC1 | 0 | the bank for the next program change: 0 factory, 1 user |
| CC2 | 102 | effect, 0–70 |
| CC3 | 103–108 | edit 1 to 6 |
| CC4 | 109, 110 | EQ LO, EQ HI |
| CC5 | 111 | mix |
| CC6 | 112 | store to a preset |
| CC7 | 113 | effect in or bypassed |
| CC8 | 114 | configuration: `SER1`, `SER2`, `PARA` |
| CC9 | 115 | input: 0 mono, 1 stereo |
| CC10 | 116 | output mix: 0 external, 1 internal |

Turning a control on the panel sends its controller, if CONT allows sending [code].

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| D1 | The MIDI implementation chart lists System Exclusive as sent/received for the bulk dump only. In fact the firmware answers a **family of undocumented SysEx commands** (identify, read, dump-on-request) that the chart does not mention — see [midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md) | code |
| D2 | The documented bulk dump is the **same `4F` whole-unit dump** reachable undocumented over SysEx on request, so a controller need not drive the panel to back the unit up | code |
| D3 | The MIDI channel can be set to OFF, which disables all MIDI including the SysEx commands | documented |
