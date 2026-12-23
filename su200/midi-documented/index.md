# Yamaha SU200: documented MIDI implementation

What the owner's manual says, restated in our own words. Nothing here has been tried on a unit yet.

## Sources

The SU200 owner's manual (English, 2000): the MIDI pages and the MIDI implementation chart (version 1.0, dated
6 Oct 1999). Details in [sources.md](https://wiki.jamtronix.com/su200/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Ports | MIDI IN only | documented |
| V2 | Transmitted | nothing: every Transmitted cell of the chart is ✕ | documented |
| V3 | Channel | one receive channel, 1–16, or Off (ignores every channel message); set in Job mode, MIDI page; kept over power-off | documented |
| V4 | Mode | Mode 3 (Omni off, Poly) | documented |
| V5 | MIDI Sync | INT or EXT, on the same Job page. Clock and Start/Stop are received only with EXT | documented |

## Messages

### Notes

The 24 pads answer the 24 white keys from note 36 to note 76; black keys and notes outside the range do nothing.
The chart gives the range as 36–76; the pad numbers below follow from counting white keys up from 36 (inferred).

| ID | Bank | Pads 1–8 | Tag |
|---|---|---|---|
| N1 | A | 36, 38, 40, 41, 43, 45, 47, 48 | documented (white keys, range); inferred (the numbers) |
| N2 | B | 50, 52, 53, 55, 57, 59, 60, 62 | as N1 |
| N3 | C | 64, 65, 67, 69, 71, 72, 74, 76 | as N1 |

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On, velocity 1–127 | plays (or switches on) the pad; whether velocity changes the level is not stated | chart; MIDI pages | documented |
| M2 | Note Off | not recognised (✕). The manual describes MIDI as switching pads on and off | chart | documented |
| M3 | Control change, program change, pitch bend, aftertouch | none recognised | chart | documented |
| M4 | System exclusive | none, either way | chart | documented |

### System real time

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Clock (`F8`) | with MIDI Sync = EXT, Loop-Track Play follows the incoming tempo | chart; MIDI sync pages | documented |
| R2 | Start (`FA`), Stop (`FC`) | with EXT, Loop-Track Play starts and stops with the sequencer | chart; MIDI sync pages | documented |
| R3 | Clock without Start | with EXT, pressing LOOP TR PLAY while clock is arriving starts it in time (the manual's example is a keyboard arpeggiator) | MIDI sync pages | documented |
| R4 | Song Position Pointer | not recognised (✕). Continue is not mentioned | chart | documented |
| R5 | Slow tempos | sync may misbehave at 60 BPM and below | MIDI sync pages | documented |

### Errors

| ID | Display | Meaning | Tag |
|---|---|---|---|
| E1 | `Buffer Full!` | too much MIDI arrived to keep up with | documented |
| E2 | `MIDI Err!` | a receive error | documented |

## Where the unit differs from the documents

Not tested yet: no message has been sent to a unit. Open points are in
[midi-undocumented.md](https://wiki.jamtronix.com/su200/midi-undocumented/index.md#open-questions).
