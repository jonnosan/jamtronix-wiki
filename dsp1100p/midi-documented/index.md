# Behringer Feedback Destroyer Pro DSP1100P: documented MIDI implementation

What Behringer documents, restated in our own words. Nothing was tried on a unit.

## Sources

The [user's manual](https://archive.org/details/manual_DSP1100P_OM_BEHRINGER_EN), version 1.0 of October 1998:
section 2.5 (MIDI control), 5.4 (MIDI connections) and the appendix (controller table 6.3, chart 6.4). Details in
[sources.md](https://wiki.jamtronix.com/dsp1100p/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru on 5-pin DINs, opto-isolated; Thru copies In | documented |
| N2 | Channel | 1–16, or 0 for off (shown `-`); omni on or off | documented |
| N3 | Controller mode | 0 none, 1 receive only, 2 send only, 3 both, 4 both and also the automatic filters' settings (the text says four modes and lists five) | documented |
| N4 | Program-change mode | 0 none, 1 receive only, 2 send only, 3 both | documented |
| N5 | Store enable | 0 ignores CC 18; 1 makes CC 18 a store command; cleared at power-off | documented |
| N6 | SysEx header | not documented; Behringer's ID is `00 20 32` ([midi.org](https://midi.org/sysexidtable)), the frame the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md) uses | inferred |
| N7 | What MIDI Out carries | controllers and program changes when filters are edited or presets recalled | documented |

## Messages

### Controllers

The same table as the [DSP1124P](https://wiki.jamtronix.com/dsp1124p/midi-documented/index.md)'s, number for number.

| ID | CC | Parameter | Values | Tag |
|---|---|---|---|---|
| M1 | 10 | Filter select | 0–11 for filters 1–12 | documented |
| M2 | 11 | Filter mode | 0–3: off, parametric, auto, single-shot | documented; the value order inferred from the table's listing |
| M3 | 12 | Engine | 0 coupled, 1 left, 2 right | documented |
| M4 | 13 | Frequency | 0–30: the 31 ISO centres from 20 Hz to 20 kHz | documented |
| M5 | 14 | Fine tune | 0–19 for −9/60 to +10/60 octave | documented |
| M6 | 15 | Bandwidth | 0–119 for 1/60 to 120/60 octave | documented |
| M7 | 16 | Gain | 0–64 for −48 to +16 dB | documented |
| M8 | 17 | Feedback threshold | 0–6 for −3 to −9 dB | documented |
| M9 | 18 | Store: the current settings to preset 1–10 | 0–9; only with store enable on | documented |
| M10 | 19 | In / out | 2 all filters in, 1 parametric filters bypassed, 0 total bypass | documented |

### Other messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change 0–9 | presets 1–10, sent and received | chart | documented |
| P2 | Bulk dump out | `d` page set to 2, STORE; audio stops during the dump | 2.5 | documented |
| P3 | Bulk dump in | `d` page set to 1, STORE: the unit waits with flashing dots; the IN/OUT LED flashes as data arrives | 2.5 | documented |
| P4 | Notes, pitch bend, aftertouch, clock, song position, real time | not used | chart | documented |
| P5 | Editor | a PC editor for storing settings was being developed when the manual was written | 2.5 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's text says the menu is left by IN/OUT on the fifth page, but the dump page
it describes is the sixth (documented).
