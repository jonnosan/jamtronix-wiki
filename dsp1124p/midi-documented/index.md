# Behringer Feedback Destroyer Pro DSP1124P: documented MIDI implementation

What Behringer documents, restated in our own words, and checked against the 1.4 firmware: the code handles
CCs 10–19 and program changes 0–9 as listed, and nothing else beyond the bulk dump. Nothing was tried on a unit.

## Sources

The [user's manual](https://archive.org/details/manualzilla-id-5948861), version 1.0 of February 2001: chapter 9 (MIDI
control), chapter 10.2 (MIDI connections) and the appendix (chart 11.4, controller table 11.5). Details in
[sources.md](https://wiki.jamtronix.com/dsp1124p/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru on 5-pin DINs, opto-isolated; Thru copies In unchanged | documented |
| N2 | Channel | 1–16, or 0 for off (shown `-`); omni on or off | documented |
| N3 | Controller mode | 0 none, 1 receive only, 2 send only, 3 both, 4 both and also the automatic filters' settings | documented |
| N4 | Program-change mode | 0 none, 1 receive only, 2 send only, 3 both | documented |
| N5 | Store enable | 0 ignores CC 18; 1 makes CC 18 a store command; cleared at every power-on | documented |
| N6 | SysEx header | not documented; the bulk dump does not use Behringer's ID `00 20 32`, unlike the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)'s messages; the receiver checks one header byte ([X1](https://wiki.jamtronix.com/dsp1124p/midi-undocumented/index.md#X1)) | code |
| N7 | What MIDI Out carries | program data and status of the processing, by the manual's connections section; editing sends the matching controllers | documented |

## Messages

### Controllers

The values of CCs 10–19, from the manual's controller table. A filter is chosen with CC 10 and the engine with CC 12;
the following controllers act on that filter (inferred from the panel, where the same order applies).

| ID | CC | Parameter | Values | Tag |
|---|---|---|---|---|
| M1 | 10 | Filter select | 0–11 for filters 1–12 | documented |
| M2 | 11 | Filter mode | 0–3: off, parametric, auto, single-shot (in the panel's order OF, PA, AU, SI) | documented; the value order inferred from the table's listing |
| M3 | 12 | Engine | 0 coupled, 1 left, 2 right | documented |
| M4 | 13 | Frequency | 0–30: the 31 ISO third-octave centres from 20 Hz to 20 kHz | documented |
| M5 | 14 | Fine tune | 0–19 for −9/60 to +10/60 octave | documented |
| M6 | 15 | Bandwidth | 0–119 for 1/60 to 120/60 octave | documented |
| M7 | 16 | Gain | 0–64 for −48 to +16 dB | documented |
| M8 | 17 | Feedback sensitivity | 0–6 for −3 to −9 dB | documented |
| M9 | 18 | Store: the current settings to preset 1–10 | 0–9; only with store enable on | documented |
| M10 | 19 | In / out | 2 all filters in, 1 parametric filters bypassed, 0 total bypass (the IN/OUT LED on, off, flashing) | documented |

### Other messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change 0–9 | presets 1–10, sent and received | chart | documented |
| P2 | Bulk dump out | `d` page set to 2, STORE: the whole memory with every parameter | 9 | documented |
| P3 | Bulk dump in | `d` page set to 1, then play the dump | 9 | documented |
| P4 | Notes, pitch bend, aftertouch, clock, song position, real time | not used | chart | documented |
| P5 | Editor link | Behringer's free FEEDBACK DESTROYER Design Editor controls the unit from a PC, and the unit can control the editor | 9 | documented (that it exists); the messages not given |

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's front page says 46 kHz and its specifications 46.875 kHz (documented); the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)'s measured rate is the latter.
