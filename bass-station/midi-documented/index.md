# Novation Bass Station: documented MIDI implementation

## Sources

The Rack's manual and its chart (version 1.0, 1 April 1995), the Super's manual and its chart (version 1.0, 14 March
1997), and the keyboard's manual (1994). Details in [sources.md](https://wiki.jamtronix.com/bass-station/sources/index.md).

## Conventions

- One receive and one transmit channel, 1 to 16, kept when the power is off (documented).
- Program numbers on the Rack and Super start at 0, so a sequencer that counts from 1 shows one more (documented).
- Novation's SysEx ID is `00 20 29`. The manuals say that dumps exist, not what is in them: see
  [midi-undocumented.md](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md).

## Messages

### Channel messages

| ID | Message | Keyboard | Rack | Super | Tag |
|---|---|---|---|---|---|
| N1 | Notes received | received; range not stated | 12–120 | 12–120 | documented |
| N2 | Notes sent | its keys, velocity-sensitive and polyphonic | 24–72 (AUDITION, CV/Gate In, poly mode, demo) | 24–72 | documented |
| N3 | Velocity | sent and received | received | received | documented |
| N4 | Channel aftertouch | sent if the wheel is assigned to it | received | received | documented |
| N5 | Pitch bend | sent and received, 0–12 semitones | received, 0–12 semitones | received, 0–12 semitones, separate for each oscillator | documented |
| N6 | Program change | 7 memories | sent and received, 0–99 | sent and received, 0–99, after a bank select | documented |
| N7 | All Notes Off | not stated | received | not received | documented |
| N8 | Bank select | — | — | CC 0 = 0, then CC 32 = 0 (programs 000–099) or 1 (100–199), then the program change | documented |

### Controllers

| ID | CC | Function | Keyboard | Rack | Super | Tag |
|---|---|---|---|---|---|---|
| C1 | 1 | mod wheel | yes | received | received | documented |
| C2 | 2 | breath | — | received | received | documented |
| C3 | 7 | volume | sent if the wheel is assigned to it | received | yes | documented |
| C4 | 105 | filter frequency | yes | yes | yes | documented |
| C5 | 106 | resonance | yes | yes | yes | documented |
| C6 | 107 | filter mod depth | yes | yes | yes, as the envelope 2 depth | documented |
| C7 | 108, 109 | envelope 1 attack, decay | yes | yes | yes | documented |
| C8 | 110, 111, 112 | envelope 1 sustain, release, velocity | — | yes | yes | documented |
| C9 | 114, 115 | envelope 2 attack, decay | yes | yes | yes | documented |
| C10 | 116, 117, 118 | envelope 2 sustain, release, velocity | — | yes | yes | documented |
| C11 | 5, 6, 10 | portamento, data entry, panning | — | — | yes | documented |
| C12 | 16–31, 33–35 | the Super's other knobs: LFOs, oscillators, mixer, key tracking, filter LFO depth | — | — | yes | documented |
| C13 | 64 | arpeggiator latch (not sustain) | — | — | received | documented |
| C14 | 91–94 | distortion drive, pan depth, chorus type, chorus depth | — | — | yes | documented |

"Yes" means sent when the knob moves, and received. The Super's list gives its parameters and its numbers in two columns
that don't line up, so which knob has which number within C12 is not given here.

### Clock and system

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | Clock, Start, Stop, Continue | received by the Rack and the Super, never sent. The Rack's LFO can follow it and takes one to two beats to lock; on the Super the LFOs and the arpeggiator can | documented |
| Y2 | Poly mode (Rack) | plays the first note and passes the others, with the bend and controllers, to MIDI OUT for the next Rack in a chain | documented |
| Y3 | SysEx dumps | sent from the panel in Save mode (Rack, Super) or with a key (keyboard); no dump request is documented | documented |

### CV and Gate types of the Rack

| ID | Type | For | Range | Tag |
|---|---|---|---|---|
| G1 | 00 | Roland, ARP, Sequential: volts per octave, gate | C0–C5 | documented |
| G2 | 01 | Yamaha, Korg: hertz-based pitch, S-trigger | C-1–C5 | documented |
| G3 | 02 | Moog: volts per octave, S-trigger | C0–C5 | documented |
| G4 | 03, 04, 05 | the same three, lower | C-1–C4, C-2–C4, C-1–C4 | documented |

## Where the unit differs from the documents

All from the Rack's v1.5 program, run in an emulator, not from a unit.

| ID | Subject | The manual | v1.5 | Tag |
|---|---|---|---|---|
| D1 | "All" dump with WRITE on Protect | loads anyway, overwriting everything | is refused; it loads only on Enable | code (v1.5 run in an emulator) |
| D2 | Detune range | ±50 cents | about ±4 semitones at the ends | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| D3 | Program change with WRITE on Enable | not mentioned | ignored: the program stays | code (v1.5 run in an emulator) |
| D4 | Program change above 99 | 0–99 | ignored (100 tried) | code (v1.5 run in an emulator) |
