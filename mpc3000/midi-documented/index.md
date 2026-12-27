# Akai MPC3000: documented MIDI implementation

What Akai documents, restated in our own words.

## Sources

The MPC3000 Operator's Manual for software version 3.0 (May 1994), with the Version 3.1 update manual bound in the same copy
([mpcstuff.com](https://www.mpcstuff.com/content/MPC_Manuals/MPC3000_manual.pdf)). Its Chapter 11 has two implementation charts, one for the
pads and sound generator and one for the sequencer. Details in [sources.md](https://wiki.jamtronix.com/mpc3000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Ports | two MIDI IN (merged) and four independent MIDI OUT, A–D: 64 output channels | documented |
| V2 | Drum notes | sounds are assigned to note numbers 35–98 (64 notes), not to pads | documented |
| V3 | SysEx | no SysEx command set of its own is documented: SysEx is recorded and played as track data | documented |

## Messages

### Sound generator (pads and sounds)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| G1 | Note on, off | notes 35–98, any one channel; note off sent with velocity 64 | chart | documented |
| G2 | Channel pressure | received; used in Note Repeat | chart | documented |
| G3 | Control change | received; one can be assigned to the Note Variation slider | chart | documented |
| G4 | Program change | 0–127 received; there are 24 programs, so 23 and up select program 24 | chart | documented |
| G5 | All Notes Off | received | chart | documented |
| G6 | SysEx | sent and received | chart | documented |
| G7 | Clock, Song Position | not used by this section | chart | documented |

### Sequencer

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Q1 | Notes, pressure, pitch bend, controllers 0–127, program change | recorded and played on channels 1–16 of each output | chart | documented |
| Q2 | Sustain pedal | optionally turned into longer note durations instead of being recorded | chart | documented |
| Q3 | SysEx | recorded into the active track while recording or in Step Edit, up to 1,000 bytes a message; a longer one is dropped whole. It plays out on the channel it came in on; Step Edit can change any byte | manual | documented |
| Q4 | Mixer moves | volume, pan and output or effect level changes are recorded as SysEx events | manual | documented |
| Q5 | Song Position | sent and received | chart | documented |
| Q6 | Song Select | received only | chart | documented |
| Q7 | All Notes Off | sent | chart | documented |
| Q8 | MIDI input filter | each kind of event can be kept out of recordings | manual | documented |

### Clock and sync

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | MIDI clock, Start, Stop, Continue | sent and followed | chart | documented |
| Y2 | MIDI Time Code | followed; from 3.1 also sent while playing | manual; 3.1 update | documented |
| Y3 | Other sync | FSK24, any sound playing quarter notes, and SMPTE with the option chip | manual | documented |
| Y4 | MIDI Machine Control | added in 3.1 | 3.1 update | documented |

### Sample Dump (from 3.1)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| S1 | MIDI Sample Dump Standard | send and receive mono sounds, from the PROGRAM/SOUNDS key's sample dump screen | 3.1 update | documented |

## Where the unit differs from the documents

Nothing measured or read from the code. One review disagrees with the later manual:

| ID | The documents | The other source | Tag |
|---|---|---|---|
| X1 | the 3.1 update adds Sample Dump | a June 1995 review says the MPC3000 dropped it, which held for 3.0 | documented; reported ([The Mix](https://www.muzines.co.uk/articles/back-to-the-future/12262)) |
