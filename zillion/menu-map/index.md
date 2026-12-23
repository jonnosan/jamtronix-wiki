# Future Retro Zillion: menu map

The front panel's 16 modes and its save and reset prompts, from the owner's manual and the V1.02 addendum;
**nothing was watched on a unit and no firmware was read.** The map is complete: every mode is one page whose four
soft keys pick a slot or a source. Touching the circular pad (no soft key held) jumps to the mode at that position:
mode 1 at one o'clock, then clockwise. The paths below name the mode touched.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route zillion STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Power switch (rear) | power | none | documented |
| C2 | Touch pad, no soft key held | choose a mode by position (16 around the circle) | none | documented |
| C3 | Touch pad, a soft key held | change that value fast (clockwise up, anticlockwise down; crossing 12 o'clock jumps about 50) | none | documented |
| C4 | Soft keys 1–4 | choose a slot or source; held, edit it (the change takes effect on release); in Playback: Stop, Start, Hold, Step | Start/Stop from the master's clock in External sync | documented |
| C5 | +, − | step the selected value; in Playback, open the save (+) or soft reset (−) prompt and answer it | none | documented |
| C6 | LED | blinks on quarter notes | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> playback: power
    off --> hard_reset: − held
    hard_reset --> playback: − released
    playback --> save: +
    save --> playback: + or −
    playback --> soft_reset: −
    soft_reset --> playback: + or −
    playback --> mode: touch pad
    mode --> playback: touch Playback
```

## States

### Playback and prompts

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `playback` | top line: the playback state and the note being generated | (home) | Stop, Start (restarts if playing), Hold (mutes notes, the algorithm keeps running), Step | documented |
| S2 | `save` | `Save Everything?` | + | + saves the setup and user scales; − cancels | documented |
| S3 | `soft-reset` | `Initialize Setup` | − | + loads the factory setup (user scales kept); − cancels | documented |
| S4 | `hard-reset` | the unit's serial number | power-on: − | nothing: factory setup and every user-scale note to C2 | documented |

### Modes (one page each)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `mode.tempo` | four tempos, a triangle on the active one; `Sync To External` instead when synced | Tempo | 25–250 BPM | documented |
| S6 | `mode.swing` | four swing values | Swing | 50–75 % | documented |
| S7 | `mode.direction` | four arrows, the playing one solid | Direction | forward or back, taken in turn at each loop point | documented |
| S8 | `mode.loop` | four loop points (`b` beats, `B` bars) | Loop | 1–16 beats, 1–64 bars, or `FRE` | documented |
| S9 | `mode.transpose` | four transpose values | Transpose | up to 36 semitones, added to X | documented |
| S10 | `mode.scale` | the scale's name or user number | Scale | four scale slots, 1–16 preset, 17–99 user | documented |
| S11 | `mode.program` | Select, Note, Pitch, X | Program | edit user scales 17–99 (pitch per note), the global transpose X; MIDI notes can enter Note, Pitch or X | documented |
| S12 | `mode.melody` | four sources (`C` counters, `S` register taps, OFF, ON, RND) | Melody | 3 bits pick the scale note, the 4th the octave | documented |
| S13 | `mode.rhythm` | two sources, density, gate type | Rhythm | the rest/note/sustain states, density 0–255, GT1/GT2/S/H | documented |
| S14 | `mode.velocity` | four sources | Velocity | a 4-bit velocity | documented |
| S15 | `mode.theme` | four sources | Theme | the bit fed into the shift register | documented |
| S16 | `mode.shift-register` | the register's state (blank while stopped), four parity types | Shift Register | 1–36 per soft key | documented |
| S17 | `mode.midi-out` | four MIDI OUT channels | MIDI Out | 1–16; with V1.02 also VL1, VL2, THM, RND | documented |
| S18 | `mode.midi-in` | four MIDI IN channels | MIDI In | 1–16 | documented |
| S19 | `mode.sync` | top line internal or external; bottom line notes, or notes and clock | Sync | the four combinations, with + and − | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `playback` | the saved setup is recalled | none | documented |
| M2 | `off` | power-on: − | `hard-reset` | | none | documented |
| M3 | `hard-reset` | − released | `playback` | | none | inferred |
| M4 | `playback` | + | `save` | | none | documented |
| M5 | `save` | + | `playback` | saves | none | documented; inferred (where it returns) |
| M6 | `save` | − | `playback` | cancels | none | documented; inferred (where it returns) |
| M7 | `playback` | − | `soft-reset` | | none | documented |
| M8 | `soft-reset` | + | `playback` | factory setup loaded | none | documented; inferred (where it returns) |
| M9 | `soft-reset` | − | `playback` | cancels | none | documented; inferred (where it returns) |
| M10 | any | Playback | `playback` | touch the pad's Playback position, no soft key held | none | documented |
| M11 | any | Tempo | `mode.tempo` | touch the pad at that mode | none | documented |
| M12 | any | Swing | `mode.swing` | | none | documented |
| M13 | any | Direction | `mode.direction` | | none | documented |
| M14 | any | Loop | `mode.loop` | | none | documented |
| M15 | any | Transpose | `mode.transpose` | | none | documented |
| M16 | any | Scale | `mode.scale` | | none | documented |
| M17 | any | Program | `mode.program` | | none | documented |
| M18 | any | Melody | `mode.melody` | | none | documented |
| M19 | any | Rhythm | `mode.rhythm` | | none | documented |
| M20 | any | Velocity | `mode.velocity` | | none | documented |
| M21 | any | Theme | `mode.theme` | | none | documented |
| M22 | any | Shift Register | `mode.shift-register` | | none | documented |
| M23 | any | MIDI Out | `mode.midi-out` | | none | documented |
| M24 | any | MIDI In | `mode.midi-in` | | none | documented |
| M25 | any | Sync | `mode.sync` | | none | documented |
| M26 | `playback` | soft key 2 | same | starts, or restarts from the top | Start, with External sync | documented |
| M27 | `playback` | soft key 1 | same | stops; counters reset | Stop, with External sync | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Keep the current settings | `save` | + | documented |
| T2 | Follow an external clock | `mode.sync` | + or − to an External setting | documented |
| T3 | Enter a scale from a keyboard | `mode.program` | select Note, play the notes, + after each | documented |
| T4 | Start from the factory setup | `soft-reset` | + | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `hard-reset` | factory setup and every user scale's notes set to C2 (stored only when saved) | documented |
| K2 | `soft-reset` | the setup returns to factory (user scales kept), once + is pressed | documented |
| K3 | `off` | anything unsaved is lost at power-off | documented |

## Remote navigation

No. MIDI in carries only clock, Start, Stop and notes (for scale entry and transpose); no message changes mode, and
nothing about the panel is sent back. Playback is one touch away from any mode, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | Where the save and reset prompts return to (assumed Playback) |
| Q2 | Whether the hard reset needs a save to stick (the manual implies so) |
| Q3 | Whether any hidden page or test mode exists: no firmware was read |
