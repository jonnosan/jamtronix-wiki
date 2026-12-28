# Roland TR-626 and TR-505: menu map

There are no menus. Both machines are always in one of five modes, named on the LCD: TRACK PLAY, PATTERN PLAY, TRACK
WRITE, STEP WRITE and TAP WRITE. MODE swaps the two play modes; SHIFT + MODE steps round the three write modes. Modes
change only while stopped. Functions printed above the main keys are reached with SHIFT. On the TR-626 the MIDI
settings are a row of pages reached with SHIFT + SYNC/MIDI and stepped with ACCENT/ENTER; the TR-505 has the same
idea on its MIDI key. This map is for the TR-626 with the later CPU (SysEx pages included), with the TR-505's
power-on test mode added; it comes from the [TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf),
the [TR-505 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-505_OM.pdf) and the
[TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf). The pattern, track,
tape and card pages are listed but not mapped step by step. Nothing was watched on a unit.

## Panel

TR-626 names; the TR-505's panel is the same idea with fewer keys.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Main keys 1–16 | pads (voices), pattern numbers or steps, by mode. With SHIFT, functions printed above them: 14 BANK, 15 SYNC/MIDI, 16 TAPE, others for copy, insert, delete | pads only: MIDI notes, in any mode | documented |
| C2 | MODE | swaps TRACK PLAY and PATTERN PLAY. With SHIFT: the next write mode | none | documented |
| C3 | SHIFT | hold for the second functions | none | documented |
| C4 | PATTERN GROUP A–F | the group of 16 patterns (A–C preset, D–F user) | none | documented |
| C5 | START/STOP, CONTINUE START | run and stop; continue from where it stopped | Start, Continue, Stop, in MIDI sync | documented |
| C6 | ACCENT/ENTER | accent while writing; steps through the MIDI pages | none | documented |
| C7 | UP, DOWN | change the value shown | none | documented |
| C8 | LEVEL, SHIFT + PITCH (TR-626) | each voice's level and pitch, -7 to +7 | velocity overrides level on received notes | documented |
| C9 | INSTRUMENT CHANGE (TR-626) | swaps a main key between its upper and lower voice | none | documented |
| C10 | INSTRUMENT/METRONOME | in the write modes, the metronome on and off; on the TR-505 (INST/METRO) also half of the test-mode keys | none | documented |
| C11 | CLEAR | erases, held with a key (on the TR-505, half of the test-mode keys) | none | documented |
| C12 | MEASURE FORWARD, BACK, TEMPO, SCALE, LAST STEP | bars, tempo and pattern length | Song Position, when stopped in TRACK PLAY | documented |
| C13 | POWER | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play_track: power-on
    off --> test: power-on, TR-505 CLEAR+INST/METRO
    play_track --> play_pattern: MODE
    play_pattern --> play_track: MODE
    play_track --> write: SHIFT+MODE
    write --> play_track: MODE
    play_track --> midi: SHIFT+SYNC/MIDI
    midi --> bulk: START/STOP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.track` | TRACK PLAY, track and bar | (home) | track 1–6, bank (SHIFT + BANK), tempo | documented; home inferred |
| S2 | `play.pattern` | PATTERN PLAY, pattern number | MODE | pattern group and number | documented |
| S3 | `write.track` | TRACK WRITE | SHIFT+MODE | the pattern at each bar; copy, insert, delete | documented |
| S4 | `write.step` | STEP WRITE | SHIFT+MODE x2 | steps of each voice, accent, flam, shuffle, scale, last step | documented |
| S5 | `write.tap` | TAP WRITE | SHIFT+MODE x3 | notes tapped in time with the metronome | documented |
| S6 | `midi.sync` | `Snc` and the sync mode | SHIFT+SYNC/MIDI | sync: off (internal), MIDI or tape | documented |
| S7 | `midi.omni` | `onn` | SHIFT+SYNC/MIDI, ACCENT/ENTER | omni on or off | documented |
| S8 | `midi.rxch` | `rch` | SHIFT+SYNC/MIDI, ACCENT/ENTER x2 | receive (basic) channel 1–16 | documented |
| S9 | `midi.note` | `nbr` | SHIFT+SYNC/MIDI, ACCENT/ENTER x3 | a voice's note number, 25–99 (press its main key) | documented |
| S10 | `midi.txch` | `tch` | SHIFT+SYNC/MIDI, ACCENT/ENTER x4 | a voice's transmit channel, 1–16 | documented |
| S11 | `midi.sysex` | `Esc t` (send) or `Esc r` (receive) | SHIFT+SYNC/MIDI, ACCENT/ENTER x5 | UP and DOWN choose send or receive | documented |
| S12 | `bulk.send` | `Esc t_`, then back to normal | SHIFT+SYNC/MIDI, ACCENT/ENTER x5, START/STOP | | documented |
| S13 | `bulk.receive` | `Esc r_` while waiting and receiving; `Err` on an error | SHIFT+SYNC/MIDI, ACCENT/ENTER x5, UP, START/STOP | | documented |
| S14 | `tape` | the tape pages | SHIFT+TAPE | save, verify, load | documented |
| S15 | `test.menu` | the test program's version (TR-505) | power-on: CLEAR+INST/METRO | | documented (TR-505 service notes) |
| S16 | `test.switches` | a mark for each key pressed | power-on: CLEAR+INST/METRO, 1 | | documented (TR-505 service notes) |
| S17 | `test.lcd` | all segments, then half | power-on: CLEAR+INST/METRO, 2 | | documented (TR-505 service notes) |
| S18 | `test.ram` | pass or fail | power-on: CLEAR+INST/METRO, 3 | | documented (TR-505 service notes) |
| S19 | `test.midi` | a mark, then pass or fail | power-on: CLEAR+INST/METRO, 4 | | documented (TR-505 service notes) |
| S20 | `test.tapesave` | a tone on the tape jack | power-on: CLEAR+INST/METRO, 5 | | documented (TR-505 service notes) |
| S21 | `test.tapeload` | a mark while a tone arrives | power-on: CLEAR+INST/METRO, 6 | | documented (TR-505 service notes) |
| S22 | `test.startstop` | a mark, then pass or fail | power-on: CLEAR+INST/METRO, 7 | | documented (TR-505 service notes) |
| S23 | `test.preset` | factory patterns loaded | power-on: CLEAR+INST/METRO, 8 | | documented (TR-505 service notes) |
| S24 | `test.tempo` | the TEMPO knob's value | power-on: CLEAR+INST/METRO, 9 | | documented (TR-505 service notes) |
| S25 | `test.dac` | (a scope on the level DAC) | power-on: CLEAR+INST/METRO, 10 | | documented (TR-505 service notes) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play.track` | | none | inferred |
| M2 | `off` | power-on: MODE+PATTERN GROUP A | `play.track` | initialises everything | none | documented; end state inferred |
| M3 | `off` | power-on: LEVEL | `play.track` | TR-626: resets levels and pitches | none | documented; end state inferred |
| M4 | `off` | power-on: CLEAR+INST/METRO | `test.menu` | TR-505 | none | documented (TR-505 service notes) |
| M5 | `play.track` | MODE | `play.pattern` | stopped | none | documented |
| M6 | `play.pattern` | MODE | `play.track` | stopped | none | documented |
| M7 | `play.track`, `play.pattern` | SHIFT+MODE | `write.track` | stopped | none | documented; which write mode comes first inferred |
| M8 | `write.*` | SHIFT+MODE | next, wraps | stopped | none | documented |
| M9 | `write.*` | MODE | `play.track` | stopped | none | inferred |
| M10 | `play.track` | SHIFT+SYNC/MIDI | `midi.sync` | stopped | none | documented |
| M11 | `midi.*` | ACCENT/ENTER | next | | none | documented |
| M12 | `midi.*` | UP | same | changes the value shown | none | documented |
| M13 | `midi.sysex` | START/STOP | `bulk.send` | `Esc t` shown | none | documented |
| M14 | `midi.sysex` | START/STOP | `bulk.receive` | `Esc r` shown | none | documented |
| M15 | `bulk.send`, `bulk.receive` | START/STOP | `play.track` | stops a transfer under way | none | documented; end state inferred |
| M16 | `bulk.send`, `bulk.receive` | wait | `play.track` | when the transfer ends, about 5 s | none | documented; end state inferred |
| M17 | `midi.*` | MODE | back | | none | inferred |
| M18 | `play.track` | SHIFT+TAPE | `tape` | stopped, bank 1 | none | documented |
| M19 | `test.menu` | 1 | `test.switches` | | none | documented (TR-505 service notes) |
| M20 | `test.menu` | 2 | `test.lcd` | | none | documented (TR-505 service notes) |
| M21 | `test.menu` | 3 | `test.ram` | | none | documented (TR-505 service notes) |
| M22 | `test.menu` | 4 | `test.midi` | | none | documented (TR-505 service notes) |
| M23 | `test.menu` | 5 | `test.tapesave` | | none | documented (TR-505 service notes) |
| M24 | `test.menu` | 6 | `test.tapeload` | | none | documented (TR-505 service notes) |
| M25 | `test.menu` | 7 | `test.startstop` | | none | documented (TR-505 service notes) |
| M26 | `test.menu` | 8 | `test.preset` | after tests 1–7 pass | none | documented (TR-505 service notes) |
| M27 | `test.menu` | 9 | `test.tempo` | | none | documented (TR-505 service notes) |
| M28 | `test.menu` | 10 | `test.dac` | | none | documented (TR-505 service notes) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the receive channel | `midi.rxch` | UP or DOWN | documented |
| T2 | Change a voice's note number | `midi.note` | press the voice's main key, then UP or DOWN | documented |
| T3 | Follow MIDI clock | `midi.sync` | choose MIDI; START/STOP then waits for Start | documented |
| T4 | Send bank 1 to another TR-626 | `midi.sysex` | receiver first: `Esc r`, START/STOP; then the sender: `Esc t`, START/STOP; both on the same basic channel and in bank 1 | documented |
| T5 | Back up to tape | `tape` | save | documented |
| T6 | Test a TR-505 | `test.menu` | save to tape first; tests in order | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases all patterns, tracks and settings | documented |
| K2 | M3 | resets every voice's level and pitch | documented |
| K3 | `bulk.receive` | received data replaces bank 1 | documented |
| K4 | `test.ram`, `test.preset` | the RAM test erases user data; the preset test reloads the factory patterns | documented |
| K5 | `test.switches` | can't be left until all 31 keys have been pressed | documented |

## Remote navigation

No. MIDI notes play voices, and clock, Start, Stop, Song Select and Song Position run the sequencer, but nothing
presses a key or reads the display back. The TR-626's SysEx only carries bank data, and only after both units have
been set by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which mode a TR-626 starts in after power-on, and which write mode SHIFT + MODE picks first |
| Q2 | How the MIDI pages and the test tests are left (the moves tagged inferred) |
| Q3 | The pattern, track, card and tape pages in detail |
| Q4 | Whether the TR-626 has the TR-505's test mode |
