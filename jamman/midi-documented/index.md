# Lexicon JamMan: documented MIDI implementation

What Lexicon documents, restated in our own words. Nothing was tried on a unit.

## Sources

The JamMan User Guide's MIDI implementation chart and notes ([a copy](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lexicon_jamman_manual.pdf)).
Details in [sources.md](https://wiki.jamtronix.com/jamman/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | program changes are read on channel 1; diagnostics item 15 sets 0 (off) or 1–16 until the next power-on | documented |
| N2 | Thru | everything received except MIDI clock is echoed to MIDI Out | documented |
| N3 | SysEx | none, sent or received | documented (chart) |

## Messages

### Program changes (received)

| ID | Program change | Loop mode | Sample mode | Echo mode | Tag |
|---|---|---|---|---|---|
| P1 | 1 | tap | tap | tap | documented |
| P2 | 2 | reset, punch-in | reset | bypass | documented |
| P3 | 3 | reset, phrased | reset | bypass | documented |
| P4 | 4 | replace, punch-in | forward / reverse | divide by 2 | documented |
| P5 | 5 | replace, phrased | forward / reverse | divide by 2 | documented |
| P6 | 6 | layer | forward / reverse | divide by 3 | documented |
| P7 | 7 | mute, punch-in | forward / reverse | divide by 4 | documented |
| P8 | 8 | mute, phrased | forward / reverse | divide by 4 | documented |
| P9 | 9–11 | fade short, medium, long | audio threshold 1, 3, 5 | feedback 1, 3, 5 | documented |
| P10 | 12–19 | cue loop 1–8 | 12–16: audio threshold 7, 9, 11, 13, 15; 17–19: nothing | 12–17: feedback 7, 9, 11, 13, 15, 16; 18–19: nothing | documented |
| P11 | 20 | mute and restart: mutes the loop and sends Stop; a second 20 restarts the loop and the drum machine | — | — | documented |

A fade lowers the level on each repeat; while fading all function LEDs light, and TAP resumes with layer cued
(documented). Any other program change, key or footswitch ends a program-change-20 mute (documented).

### Clock

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Clock out | sent at the loop's tempo, with the loop length set in beats on the MODE knob | chart, Using MIDI Clock | documented |
| R2 | Clock in | with an external clock the loop length is the knob's beat count and the tempo the sender's | chart | documented |
| R3 | Start, Stop | sent (Stop with program change 20); not received | chart | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
