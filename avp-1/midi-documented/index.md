# Antares AVP-1 Vocal Producer: documented MIDI implementation

The AVP-1 has MIDI In and MIDI Out. Antares's owner's manual describes three Setup pages for MIDI (channel and program
change, controller assignment, SysEx reception), a dump page that sends presets and settings as SysEx, and the list of
32 parameters a controller can move. It gives no SysEx byte layout and no MIDI implementation chart. Everything below
is restated from that manual unless a row says otherwise. Nothing was tried on a unit.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | AVP-1 owner's manual, Rev 1.2, 78 pages: the Setup Menu pages (MIDI Channel, MIDI Controllers, Footswitch Assign, MIDI Preset Dump, MIDI Preset Restore Enable) and the back panel ([Internet Archive](https://archive.org/details/manuallib-id-2674328)) | January 2002 | documented |
| R2 | Sound On Sound review ([May 2002](https://www.soundonsound.com/reviews/antares-avp1)) | 2002 | reported |

Details in [sources.md](https://wiki.jamtronix.com/avp-1/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In and MIDI Out, 5-pin DIN; no Thru | documented |
| N2 | Channel | one receive channel, 1–16 or OMNI, on the MIDI Channel page; controllers and program changes count only on it | documented |
| N3 | Program change | on or off on the same page; off ignores every program change | documented |
| N4 | Controller assignment | each of 32 parameters is OFF (the default) or any controller 0–127; one controller may drive several parameters, and the page marks with `*` a number already in use | documented |
| N5 | SysEx reception | off by default (`Reception: NO`); while off, every SysEx message is ignored | documented |
| N6 | What MIDI Out carries | the dumps of the MIDI Preset Dump page; nothing else is documented as sent | documented (the dumps); inferred (nothing else) |
| N7 | SysEx frame | not documented; the [ATR-1a](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#conventions)'s manual gives Antares's ID as `00 01 26` and frames its messages `F0 00 01 26 dd mm … F7` with a device number | inferred |
| N8 | Device number | none documented: unlike the ATR-1a, no SysEx device number page exists | documented (by its absence from the Setup pages) |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | selects a preset (35 locations); which program number selects preset 1 is not stated | R1 | documented; the numbering not known |
| M2 | Control change, any of 0–127 | moves the parameter assigned to it (next table) | R1 | documented |
| M3 | Notes, pitch bend, aftertouch, clock, real time | not described: unlike the ATR-1a, no MIDI note sets a scale | R1 | documented (by absence) |

The scaling of controller values to each parameter's range is not stated (documented by absence). The review found the
EQ frequencies stepped, so a controller sweep of a filter moves in steps (reported:
[Sound On Sound, 2002](https://www.soundonsound.com/reviews/antares-avp1)).

### Assignable parameters

The 32 parameters the MIDI Controllers page lists, in the manual's order.

| ID | Module | Parameters | Tag |
|---|---|---|---|
| P1 | Auto-Tune | Speed; on/off | documented |
| P2 | Mic Modeler | Tube Warmth; Source Mic Proximity; Model Mic Proximity; on/off | documented |
| P3 | Compressor/Gate | Compressor Threshold, Ratio, Makeup Gain, Attack, Release; Gate Threshold, Ratio; on/off | documented |
| P4 | De-esser | Threshold, Ratio, High Pass Frequency, Attack, Release; on/off | documented |
| P5 | EQ | EQ1 Frequency, Q, Slope, Gain; EQ2 Frequency, Q, Slope, Gain; on/off | documented |
| P6 | Double Track, output | Double Track Mix; Double Track on/off; Output Gain | documented |

Not assignable: the mic choices, the scale, the compressor knee, the EQ types, main bypass and every Setup value
(documented by their absence from the list).

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Dump out: All Presets + Setup | every preset and the Setup Menu values; reloaded, replaces both | R1 | documented |
| X2 | Dump out: All Presets Only | every preset; reloaded, leaves the Setup values alone | R1 | documented |
| X3 | Dump out: Setup Data Only | the Setup values; reloaded, leaves the presets alone | R1 | documented |
| X4 | Dump out: one preset | the chosen preset; reloaded, replaces that same location only | R1 | documented |
| X5 | Dump in | any of X1 to X4 played back while reception is on; the unit shows that it is receiving and storing, then that the load is complete, or reports bad SysEx data | R1 | documented |

A dump is started from the panel only (SAVE on the dump page); no dump request message is documented. The byte layout,
the device or model bytes and the checksum, if any, are not given (documented by absence). The manual asks for the
sequencer to listen on the AVP's MIDI channel when recording a dump, which suggests nothing more than that the channel
is used somewhere in the dump (inferred).

### Footswitch

Not MIDI, but it overlaps: the footswitch can toggle main bypass, step to the next preset, or toggle any of the six
module on/off switches, several at once (documented). See [menu-map.md](https://wiki.jamtronix.com/avp-1/menu-map/index.md#panel).

## Where the unit differs from the documents

Nothing has been tried on a unit. Within the manual: the specification table gives the gate threshold down to −96 dB,
the de-esser threshold down to −40 dB and attack times from 1 ms, while the pages give −90 dB, −60 dB and 0 ms
(documented).
