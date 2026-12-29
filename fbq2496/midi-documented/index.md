# Behringer FBQ2496: documented MIDI implementation

What Behringer documents, restated in our own words. No unit was examined, so nothing here has been checked against
one.

## Sources

The FBQ2496 user manual (English, July 2013 edition), chapter 7 and its controller table. Behringer publishes no
SysEx document and no MIDI implementation chart for this unit. Details in [sources.md](https://wiki.jamtronix.com/fbq2496/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | DIN MIDI IN, OUT and THRU; THRU copies IN, and still does with MIDI switched off | documented |
| C2 | Channel | one receive channel, 1–16, set in the MIDI menu (shown `c 1` … `c16`) | documented |
| C3 | MIDI on/off | in the MIDI menu; off = incoming control data is ignored | documented |
| C4 | Messages | control changes on the unit's channel; no program change and no SysEx are documented | documented |
| C5 | MIDI OUT | the manual says program data and status information are sent, without saying which messages or when | documented |
| C6 | Order | the controllers act on the selected channel (CC 10) and, for the filter values, the selected filter (CC 11) | documented; inferred (that CC 14–16 and 46 act on the filter CC 11 selects) |

## Messages

### Control changes

| ID | Message | Function | Values | Source | Tag |
|---|---|---|---|---|---|
| M1 | CC 10 | channel to edit | 0 left, 1 right, 2 both (stereo) | manual, table 7.1 | documented |
| M2 | CC 11 | select filter | 0–19 = filters 1–20 | manual, table 7.1 | documented |
| M3 | CC 12 | number of Single-Shot filters | 0–20 | manual, table 7.1 | documented |
| M4 | CC 13 | number of parametric filters | 0–20 | manual, table 7.1 | documented |
| M5 | CC 14 | centre frequency, coarse | 0–75, 20 Hz upward on a logarithmic scale | manual, table 7.1 | documented; reported ([AV NIRVANA thread](https://www.avnirvana.com/threads/bug-in-the-fbq2496-midi-loader.3522/): 601 frequencies, 200 a decade, f = 20 Hz × 10^(n/200), n = 0–600, n = 8 × coarse + fine step); inferred (so 75 is 20 kHz) |
| M6 | CC 46 | centre frequency, fine: eight steps between coarse values | 0–15, 16–31, … 112–127 (all values in a band of 16 give the same step) | manual, table 7.1 | documented |
| M7 | CC 15 | bandwidth | 0–24, 1/60 octave to 10 octaves | manual, table 7.1 | documented |
| M8 | CC 16 | gain | 0–81, −36 dB to +15 dB | manual, table 7.1 | documented |
| M9 | CC 17 | SPEECH | 0 off, 1 on | manual, table 7.1 | documented |
| M10 | CC 18 | FILTER LIFT time | 0 off, 1 = 1 min, 2 = 5 min, 3 = 10 min, 4 = 30 min, 5 = 60 min | manual, table 7.1 | documented |
| M11 | CC 19 | BYPASS | 0 off, 1 on | manual, table 7.1 | documented |
| M12 | CC 20 | LEARN | 0 off, 1 on | manual, table 7.1 | documented |
| M13 | CC 21 | FREEZE | 0 off, 1 on | manual, table 7.1 | documented |
| M14 | CC 22 | PANIC | 0 off, 1 on | manual, table 7.1 | documented |

The gain scale matches the panel's steps: 21 one-dB steps from −36 to −16 dB (values 0–20), then 61 half-dB steps
from −15 to +15 dB (21–81) [inferred]. The bandwidth scale on the panel runs 1/60 to 5/60 octave, then 0.1 upward
to 10 octaves [documented]; how the 25 controller values map onto it is not given.

Only parametric filters can be set; Single-Shot and automatic filters can be selected and shown but not changed
[documented]. A parametric filter acts only once its gain is not 0 dB [documented].

## Where the unit differs from the documents

No unit was examined here. Open points in the manual itself, and what owners report:

| ID | Point | Tag |
|---|---|---|
| D1 | The table gives 20 Hz for both ends of CC 14 | documented (user manual, CC table) |
| D2 | What MIDI OUT actually sends (C5) | documented (the manual does not say) |
| D3 | Whether the panel and display follow a controller, or only the audio changes | documented (the manual does not say) |
| D4 | Filters sent by control change from [REW](https://www.roomeqwizard.com/) are reported to land a few frequency steps from the target, and one owner measured CC 46 bands that differ from the manual's (reported: [AV NIRVANA thread](https://www.avnirvana.com/threads/bug-in-the-fbq2496-midi-loader.3522/)) | reported |
