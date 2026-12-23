# Behringer TD-3: documented MIDI implementation

What the maker documents, restated in our own words. Rows say where the unit was found to differ.

## Sources

Behringer publishes only a multi-language **Quick Start Guide** (V5.0, 2024) for the TD-3; its "MIDI information"
table is the whole documented implementation. There is no SysEx document. The settings the guide mentions are
also editable in Behringer's SynthTribe app (D1 and D2 in [sources.md](https://wiki.jamtronix.com/td-3/sources/index.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN, one 5-pin DIN MIDI OUT/THRU, USB-B class-compliant MIDI (no USB audio) | documented |
| C2 | Channel | not stated how to set; the examples assume channel 1 | documented |
| C3 | Clock source | INT, MIDI (DIN), USB or TRIG (the SYNC IN jack), chosen from the panel | documented |
| C4 | Clock rate (for TRIG) | 1 pulse per step, 2, 24 or 48 PPQ | documented |
| C5 | SysEx | not mentioned | documented |

## Messages

The guide's table does not say which messages are received and which are sent.

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | `8n` / `9n` | note off / note on, velocity 0–127 | D1 | documented |
| M2 | `Bn 7B 00` | All Notes Off, the only controller listed | D1 | documented |
| M3 | `En` | pitch bend, 14-bit | D1 | documented |
| M4 | `F8` | timing clock | D1 | documented |
| M5 | `FA` / `FB` / `FC` | Start / Continue / Stop | D1 | documented |

## Where the unit differs from the documents

| ID | Item | Found | Tag |
|---|---|---|---|
| G1 | Velocity | **A note is accented when its velocity is above the accent threshold** (a strict comparison; factory threshold 0x60 = 96, settable by SysEx `1C`). On a unit, velocity 127 accented and 64 did not | code; measured 15 Dec 2026 |
| G2 | Controllers | Besides CC 123, the code acts on **CC 120** (All Sound Off), **CC 124 / 125** (omni off / on, until power-off) and, in 1.3.7 on one hardware variant only, **CC 74** (see [midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md), R4) | code |
| G3 | Program change, aftertouch, other CCs | ignored | code |
| G4 | **Song Position Pointer** | **ignored**: there is no handler for `F2`, so the sequencer can't be cued to a position | code |
| G5 | Clock and transport | acted on **only from the selected clock source** (DIN or USB); from the other port they are ignored. With the source on DIN, a unit followed DIN Start and clock in time | code; measured 15 Dec 2026 |
| G6 | External Stop | when stopped by `FC` from DIN, the unit **left its last note on hanging** on USB (no note off, no All Notes Off) and did not pass the `FC` on | measured 15 Dec 2026 |
| G7 | Channel | set by SysEx (`0E`, in [midi-undocumented.md](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md)); the in-channel accepts 16 = omni | code |
| G8 | Notes the TD-3 sends | sequencer steps go out on the out-channel at **velocity 80, or 112 if accented**; MIDI note = stored pitch + 12 (+ transpose); a slide is a note on before the previous note's off; note offs carry velocity 64 | code; measured 15 Dec 2026 |
| G9 | Clock the TD-3 sends | it **converts SYNC IN pulses to MIDI clock** on both ports; a MIDI clock it is following is not regenerated, only passed on by the bridge and THRU | code |
| G10 | MIDI OUT/THRU | DIN IN is passed to DIN OUT (soft THRU) and also to USB; USB input it doesn't consume is passed to DIN OUT. Both stop while a Poly Chain mode is set | code; DIN→USB measured 15 Dec 2026 |
