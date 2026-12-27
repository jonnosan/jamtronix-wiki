# Akai X7000 and S700: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | S700 operator's manual, English, [Internet Archive](https://archive.org/details/manual_S700_OM_AKAI_EN): MIDI section, modes, chart, specifications | everything below | documented |
| R2 | Addendum to the S900 owner's manual, printed at the back of the [S950 operator's manual](https://archive.org/details/synthmanual-akai-S950ownersmanual) | the shared sample dump | documented |

The X7000's own manual ([Internet Archive](https://archive.org/details/akai-x-7000-owners-manual)) was not read; the
X7000 is taken to match the S700 except for its keyboard (inferred from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp),
which treats them as one design). Details in [sources.md](https://wiki.jamtronix.com/x7000/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Channels | receives on 1 to 16; always transmits on channel 1 | documented |
| V2 | At power-on | omni on, program P1, sample S1 | documented |
| V3 | SysEx | received; no format is given in the manual | documented |
| V4 | Sample dump | the S900's pre-standard form (the Prophet 2000's), not the MIDI Sample Dump Standard; the S900 talks to the S700 and X7000 directly | documented (R2) |
| V5 | Its bytes | presumably the S900's ([S900 sample dump](https://wiki.jamtronix.com/s900/midi-documented/index.md#sample-dump-system-exclusive-common)), since the two interwork | inferred |

## Messages

### Channel messages

| ID | Message | Received | Tag |
|---|---|---|---|
| C1 | Note on, off, velocity | yes; key ranges use MIDI notes 24 to 99 | documented |
| C2 | Sustain (CC 64) | yes | documented |
| C3 | Pitch bend | yes | documented |
| C4 | Modulation wheel (CC 1) | yes: vibrato | documented |
| C5 | Volume (CC 7) | yes | reported ([polynominal.com](https://www.polynominal.com/akai-s700)) |
| C6 | Program change | yes, when switched on | documented |
| C7 | Mode messages | yes | documented |
| C8 | Clock, start, stop | not stated | documented (chart illegible in the scan read) |

### MIDI modes

The standard four, and five of Akai's own for sequencers and pads (documented).

| ID | Mode | What it does | Tag |
|---|---|---|---|
| N1 | 1, omni on, poly | any channel; six voices on the program chosen | documented |
| N2 | 2, omni on, mono | any channel, one voice | documented |
| N3 | 3, omni off, poly | the set channel only | documented |
| N4 | 4, omni off, mono | one channel per voice, each to its own pin of the 13-pin voice output | documented |
| N5 | 5, omni on, special mono | each sample of the program plays as its own voice | documented |
| N6 | 6, omni off, special mono | as 5, on one channel | documented |
| N7 | 7, multi program, poly | channels 1 to 16 select programs 1 to 16 (or 17 to 32) | documented |
| N8 | 8, multi program, mono | as 7, one voice per channel | documented |
| N9 | 9, multi program, special mono | as 7, one voice per sample; six at once at most | documented |

## Where the unit differs from the documents

| ID | Item | Tag |
|---|---|---|
| X1 | transfers between any two Akai samplers of this generation work; with other makes they are hard | reported ([Espen Kraft, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html)) |
| X2 | the sample dump is not the standard and needs software made for it | reported ([polynominal.com](https://www.polynominal.com/akai-s700)) |
