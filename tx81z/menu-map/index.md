# Yamaha TX81Z: menu map

The TX81Z's three modes, each in a single and a performance form, for the program the owner's manual describes
([Yamaha](https://usa.yamaha.com/files/download/other_assets/9/316769/TX81ZE.pdf)); the power-on keys from the service
manual and [mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html). Complete at the level of the
Utility functions and the MIDI Control pages; the edit parameters are listed, not mapped one by one. **Nothing was
watched on a unit.** The remote column gives the documented remote-switch message with `n` the basic receive channel:
the key is pressed by `7F` and released by the same message with `00`.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY/PERFORM | play mode; in play, toggles single and performance | `F0 43 1n 13 44 7F F7` | documented |
| C2 | EDIT/COMPARE | edit mode; in edit, compares with the stored voice | `F0 43 1n 13 43 7F F7` | documented |
| C3 | UTILITY | utility mode for the current single or performance side | `F0 43 1n 13 42 7F F7` | documented |
| C4 | STORE/EG COPY | store the edit; in single edit, copy an operator's envelope | `F0 43 1n 13 41 7F F7` | documented |
| C5 | PARAMETER ←, → | step through the parameters or functions of a mode | `F0 43 1n 13 45 7F F7`, `… 46 …` | documented |
| C6 | DATA ENTRY DEC/NO, INC/YES | change a value; answer a prompt | `F0 43 1n 13 47 7F F7`, `… 48 …` | documented |
| C7 | MASTER VOLUME ←, → | output level | `F0 43 1n 13 49 7F F7`, `… 4A …` | documented |
| C8 | CURSOR | move between fields of a page (operator, instrument) | `F0 43 1n 13 4B 7F F7` | documented |
| C9 | POWER | on and off; remote switch 64 resets the unit | `F0 43 1n 13 40 7F F7` | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play_single: power
    off --> test: power-on MASTER VOLUME both
    off --> greeting: power-on STORE
    play_single --> play_perform: PLAY/PERFORM
    play_perform --> play_single: PLAY/PERFORM
    play_single --> edit_single: EDIT/COMPARE
    play_perform --> edit_perform: EDIT/COMPARE
    play_single --> utility_single: UTILITY
    play_perform --> utility_perform: UTILITY
    utility_single --> midi: YES on MIDI Control
    edit_single --> play_single: PLAY/PERFORM
    utility_single --> play_single: PLAY/PERFORM
    edit_perform --> play_perform: PLAY/PERFORM
    utility_perform --> play_perform: PLAY/PERFORM
    test --> play_single: DEC
    greeting --> play_single: PLAY
```

## States

### Play and edit

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play-single` | the selected voice, I01–D32 | (home) | choose a voice | documented; home inferred |
| S2 | `play-perform` | the selected performance, PF01–PF24 | PLAY/PERFORM | choose a performance | documented |
| S3 | `edit-single` | one voice parameter; PARAMETER steps through algorithm, feedback, LFO, sensitivity, the operator pages (frequency, waveform, envelope, scaling, level), function and name | EDIT/COMPARE | every voice parameter | documented |
| S4 | `edit-perform` | one performance parameter; PARAMETER steps through the instruments' notes, voice, channel, limits, detune, shift, volume, output, LFO select, micro tune, then assign mode, effect select, name | PLAY/PERFORM, EDIT/COMPARE | every performance parameter | documented |

### Single Utility

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `utility-single.master-tune` | Master Tune | UTILITY | −64 to +63 | documented |
| S6 | `utility-single.midi-control` | Midi Control? | UTILITY, PARAMETER → | YES opens the MIDI pages | documented |
| S7 | `utility-single.mem-protect` | Memory Protect | UTILITY, PARAMETER → x2 | on, off | documented |
| S8 | `utility-single.combine` | Combine | UTILITY, PARAMETER → x3 | on, off | documented |
| S9 | `utility-single.cassette` | Cass. Control | UTILITY, PARAMETER → x4 | YES: save, verify and load voices, performances, setup | documented |
| S10 | `utility-single.effect1` | Edit Effect 1? (delay) | UTILITY, PARAMETER → x5 | delay time, pitch shift, feedback, level | documented |
| S11 | `utility-single.effect2` | Edit Effect 2? (pan) | UTILITY, PARAMETER → x6 | pan select, direction, range | documented |
| S12 | `utility-single.effect3` | Edit Effect 3? (chord) | UTILITY, PARAMETER → x7 | a chord on each key | documented |
| S13 | `utility-single.micro-tune` | Edit Micro Tune? | UTILITY, PARAMETER → x8 | edit or reset the octave and full-keyboard tables | documented |
| S14 | `utility-single.init-voice` | Init Voice? | UTILITY, PARAMETER → x9 | YES, then YES again: the edit buffer to a plain voice, then edit mode | documented |
| S15 | `utility-single.recall-edit` | Recall Edit? | UTILITY, PARAMETER → x10 | get back the last edit | documented |

### MIDI Control pages

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S16 | `midi.receive-ch` | Basic Rcv. ch | UTILITY, PARAMETER →, INC | 1–16, omni | documented |
| S17 | `midi.transmit-ch` | Transmit Ch | UTILITY, PARAMETER →, INC, PARAMETER → | 1–16 | documented |
| S18 | `midi.program-change` | PChange | UTILITY, PARAMETER →, INC, PARAMETER → x2 | off, com, ind | documented |
| S19 | `midi.control-change` | Cont. Change | UTILITY, PARAMETER →, INC, PARAMETER → x3 | off, norm, G1–G16 | documented |
| S20 | `midi.touch-bc` | A Touch BC | UTILITY, PARAMETER →, INC, PARAMETER → x4 | on, off | documented |
| S21 | `midi.pitch-bend` | Pitch Bend | UTILITY, PARAMETER →, INC, PARAMETER → x5 | off, norm, G1–G16 | documented |
| S22 | `midi.exclusive` | Exclusive | UTILITY, PARAMETER →, INC, PARAMETER → x6 | on, off | documented |
| S23 | `midi.note-on-off` | Note on/off | UTILITY, PARAMETER →, INC, PARAMETER → x7 | all, even, odd | documented |
| S24 | `midi.voice-transmit` | Voice Trans? | UTILITY, PARAMETER →, INC, PARAMETER → x8 | YES sends a 32-voice bank; NO picks the bank | documented |
| S25 | `midi.perform-transmit` | Perfrm Transmit? | UTILITY, PARAMETER →, INC, PARAMETER → x9 | YES sends the 24 performances | documented |
| S26 | `midi.setup-transmit` | Setup Trans? | UTILITY, PARAMETER →, INC, PARAMETER → x10 | NO picks AL, SY, PC, EF, MC; YES sends | documented |
| S27 | `midi.init-pc-table` | Init P.Cng tbl? | UTILITY, PARAMETER →, INC, PARAMETER → x11 | YES resets the program change table | documented |
| S28 | `midi.edit-pc-table` | Edit P.Cng tbl? | UTILITY, PARAMETER →, INC, PARAMETER → x12 | YES, then a memory for each of PGM 1–128 | documented |

The order of the MIDI pages is the manual's; that PARAMETER steps through them in this order is inferred.

### Performance Utility and power-on screens

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S29 | `utility-perform` | the performance utility functions: Init Perfrm? (single, dual, split, mono 8, poly 4 settings), memory protect and others | PLAY/PERFORM, UTILITY | | documented; not mapped page by page |
| S30 | `test.entry` | the version and date, then Test Entry ? | power-on: MASTER VOLUME ←+MASTER VOLUME → | INC runs the test program, DEC skips | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)); code (the entry, 1.6) |
| S31 | `test.run` | Check LVL, RAM, MIDI THRU, LCD, LED 1-4, then switch numbers | power-on: MASTER VOLUME ←+MASTER VOLUME →, INC | INC steps; each switch must be pressed in order | documented |
| S32 | `greeting` | the greeting with a cursor | power-on: STORE | CURSOR, DEC, INC edit it | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play-single` | | none | documented; the landing state inferred |
| M2 | `off` | power-on: MASTER VOLUME ←+MASTER VOLUME → | `test.entry` | | none | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)); code (1.6) |
| M3 | `off` | power-on: STORE | `greeting` | | none | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| M4 | `test.entry` | DEC | `play-single` | test skipped | none | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| M5 | `test.entry` | INC | `test.run` | factory data loaded over user memory | none | documented |
| M6 | `test.run` | INC to page | `play-single` | after the last switch | none | documented; the landing state inferred |
| M7 | `greeting` | PLAY | `play-single` | | none | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| M8 | `play-single` | PLAY/PERFORM | `play-perform` | | `F0 43 1n 13 44 7F F7` | documented |
| M9 | `play-perform` | PLAY/PERFORM | `play-single` | | `F0 43 1n 13 44 7F F7` | documented |
| M10 | `play-single` | EDIT/COMPARE | `edit-single` | | `F0 43 1n 13 43 7F F7` | documented |
| M11 | `play-perform` | EDIT/COMPARE | `edit-perform` | | `F0 43 1n 13 43 7F F7` | documented |
| M12 | `play-single`, `edit-single` | UTILITY | `utility-single.master-tune` | | `F0 43 1n 13 42 7F F7` | documented; the first page inferred |
| M13 | `play-perform`, `edit-perform` | UTILITY | `utility-perform` | | `F0 43 1n 13 42 7F F7` | documented |
| M14 | `utility-single.*`, `midi.*` | PARAMETER → | next | | `F0 43 1n 13 46 7F F7` | documented |
| M15 | `utility-single.*`, `midi.*` | PARAMETER ← | prev | | `F0 43 1n 13 45 7F F7` | documented |
| M16 | `utility-single.midi-control` | INC | `midi.receive-ch` | YES | `F0 43 1n 13 48 7F F7` | documented |
| M17 | `midi.*` | UTILITY | `utility-single.midi-control` | | `F0 43 1n 13 42 7F F7` | inferred |
| M18 | `edit-single`, `utility-single.*`, `midi.*` | PLAY/PERFORM | `play-single` | | `F0 43 1n 13 44 7F F7` | documented |
| M19 | `edit-perform`, `utility-perform` | PLAY/PERFORM | `play-perform` | | `F0 43 1n 13 44 7F F7` | documented |
| M20 | `edit-single`, `edit-perform` | EDIT/COMPARE | same | compare with the stored memory | `F0 43 1n 13 43 7F F7` | documented |
| M21 | `utility-single.init-voice` | INC x2 | `edit-single` | the edit buffer is replaced | `F0 43 1n 13 48 7F F7`, twice | documented |
| M22 | any | remote switch 64 | `play-single` | the unit resets | `F0 43 1n 13 40 7F F7` | documented (a reset); the landing state inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the program version | `test.entry` | read it, then DEC | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| T2 | Let a librarian load banks | `utility-single.mem-protect` | off; then `midi.exclusive` on | documented |
| T3 | Back up bank I | `midi.voice-transmit` | YES | documented |
| T4 | Back up the performances and setup | `midi.perform-transmit`, `midi.setup-transmit` | YES (AL for all setup) | documented |
| T5 | Redirect program changes | `midi.edit-pc-table` | YES, then pick a memory per program number | documented |
| T6 | Double the polyphony with a second unit | `midi.note-on-off` | even on one, odd on the other | documented |
| T7 | Start a voice from scratch | `utility-single.init-voice` | YES, YES | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M5 | the test program loads the factory data over all user memory | documented (the load); reported (that it overwrites: [mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |
| K2 | M22 | remote switch 64 resets the unit | documented |
| K3 | M21 | the voice edit buffer is replaced; an unsaved edit is lost (Recall Edit may bring it back) | documented |
| K4 | `midi.init-pc-table` | YES resets the program change table | documented |
| K5 | `utility-single.mem-protect` | with protect off, a received 32-voice or performance bulk replaces bank I or PF01–PF24 | documented |
| K6 | `utility-single.cassette` | a load replaces the data it names | documented |
| K7 | `greeting` | the old greeting is overwritten | reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)) |

## Remote navigation

**A script can press every key** with Yamaha's remote-switch parameter change (`F0 43 1n 13 pp dd F7`, switches 64–75,
[P4](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#P4)), but **cannot read the screen**: no message returns the display or the current page. A
script can recover a known state by pressing PLAY/PERFORM (which leaves edit and utility for play) and can read the
voice or performance in the edit buffer with a dump request ([Q1](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#Q1)). The current mode sits at
`0x7772` in battery RAM (reported: [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)),
but no message reads memory. The Exclusive switch must be on for any of this to work.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `test.run` | the switch test waits for each key in turn; a wrong key does nothing | no: only by keys at power-on | press the keys in order, or power off | documented |
| R2 | `utility-single.cassette` during a load | waits for tape | yes, with YES on a load page | NO quits | documented |
| R3 | Exclusive switched off | every remote switch and dump is then ignored, so the script loses the unit | yes: `midi.exclusive` reached by remote switches | a hand at the panel | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The screen text of each edit page; nothing here was seen on a unit |
| Q2 | Whether PLAY/PERFORM returns from utility to the same side (single or performance) it came from, as assumed |
| Q3 | The performance Utility functions page by page |
| Q4 | Whether remote switches work while the unit is in the test program |
