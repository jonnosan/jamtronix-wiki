# MFB Tanzbär (mk1): menu map

There is no display. The unit is in one of three modes, shown by the Rec/ManTrg light: Manual Trigger (green, the
state after power-on), Play (off) and Record (red). Second functions are Shift + a step key; most open a page where
the step lights flash and step keys pick a value, closed with Select (confirm) or Shift (cancel). The setup menu is
Shift + step 16, with ten functions on steps 1–10. This map is from the
[Tanzbär user manual](https://r2.gear4music.com/media/21/210442/download_210442.pdf) (Sep 2013); the per-step record
functions are listed, not mapped press by press. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Rec/ManTrg | with no key, switches Manual Trigger and Play mode; held with an instrument key, Record mode on that track | none | documented |
| C2 | Acc/Bnd | accent level (off, green, red); with Shift, the bend function | none | documented |
| C3 | Sound | the hidden parameter in Record mode; with an instrument key, the instrument for Knob Record; notes on the CV tracks | none | documented |
| C4 | Roll/Flam | rolls in Play mode (held: the roll rate on steps 1–4); flams in Record mode | none | documented |
| C5 | Chain | the Fill function: held with step keys, a chain of up to 16 patterns; pressed, chain on or off | none | documented |
| C6 | A/B | plays the B half of a pattern; in Record mode copies A to B | none | documented |
| C7 | Pattern (Bank) | opens pattern selection; with Shift, the bank (1 green, 2 red, 3 orange) | none | documented |
| C8 | Step/instrument keys 1–16 | instruments, tracks, steps, patterns; with Shift the function printed below each (Step Length, Scale, AB On/Off, St Patt, Clr Patt, Set A, Set B, Set C, Dump, Roll Rec, Knob Rec, Meas, Sync, Gate, Man/Step, Setup); notes C to c for the CV tracks | drum notes on channel 3 | documented |
| C9 | Play | starts and stops the sequencer, also when it follows MIDI clock | MIDI start and stop, at In 2 | documented |
| C10 | Shuffle | opens the shuffle page (16 amounts on the step keys) | none | documented |
| C11 | Select | confirms a function; in Play mode, reloads the pattern's stored sound settings; held with steps, selects them for editing | none | documented |
| C12 | Shift | the second functions; cancels a function | none | documented |
| C13 | Data (Tempo) | the extra parameter of the chosen instrument; with Shift, the tempo | none | documented |
| C14 | Sound knobs | each instrument's parameters, stored per step in Step and Jam modes | CCs on channel 10 | documented |
| C15 | Level knobs and Master | each instrument's level and the master level; not stored | none | documented |
| C16 | CV1–CV3, Gate 1–2, Start, Sync | the CV/gate and sync sockets on the top panel | none | documented |
| C17 | Power, MIDI and audio sockets | the rear panel | — | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> trig: power-on
    trig --> play: Rec/ManTrg
    play --> trig: Rec/ManTrg
    play --> pattern: Pattern
    trig --> rec: Rec/ManTrg+instrument
    rec --> play: Rec/ManTrg
    play --> fn: Shift+step key
    trig --> setup: Shift+Setup
    play --> shuffle: Shuffle
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `trig` | Rec/ManTrg green; step keys play the sounds | (home) | knobs, levels | documented |
| S2 | `play` | Rec/ManTrg off; a running pattern; step keys mute tracks | Rec/ManTrg | mutes, accent for rolls, rolls, fill, A/B, shuffle | documented |
| S3 | `pattern` | Pattern light on; used patterns red, the current one orange | Rec/ManTrg, Pattern | the pattern (step key), set (Shift + Set A–C), bank (Shift + Bank) | documented |
| S4 | `rec` | Rec/ManTrg red; the track's key green, its steps red | Rec/ManTrg+BD1 | steps, accents, bend, flam, per-step sounds, track length, shuffle | documented |
| S5 | `shuffle` | all step lights flash | Rec/ManTrg, Shuffle | shuffle amount 1–16 | documented |
| S6 | `fn.steplength` | step lights flash green | Rec/ManTrg+BD1, Shift+Step Length | the track's length 1–16 | documented |
| S7 | `fn.scale` | step lights 1–4 flash green | Rec/ManTrg, Shift+Scale | 32nds, 16th triplets, 16ths, 8th triplets | documented |
| S8 | `fn.store` | the current pattern flashes green, used locations red | Rec/ManTrg, Shift+St Patt | the location to store to | documented |
| S9 | `fn.rollrec` | step 10 green (off) or red (on) | Rec/ManTrg, Shift+Roll Rec | Roll Record | documented |
| S10 | `fn.knobrec` | Select flashes | Rec/ManTrg, Shift+Knob Rec | Knob Record on | documented |
| S11 | `fn.meas` | step lights flash green | Rec/ManTrg, Shift+Meas | the pattern's step count 1–16 | documented |
| S12 | `fn.sync` | step 13 green (outputs) or red (inputs) | Rec/ManTrg, Shift+Sync | Start and Sync as inputs or outputs | documented |
| S13 | `fn.gate` | steps 1 and 2 flash green | Rec/ManTrg, Shift+Gate | invert gate 1 or 2 (red = inverted) | documented |
| S14 | `fn.recmode` | step 15 green, red or orange | Rec/ManTrg, Shift+Man/Step | Manual, Step or Jam record mode | documented |
| S15 | `setup.menu` | step lights 1–10 flash | Shift+Setup | | documented |
| S16 | `setup.learn` | an instrument light flashes, waiting for a note | Shift+Setup, 1 | drum notes and channel | documented |
| S17 | `setup.tune` | the synth plays a steady 440 Hz | Shift+Setup, 2 | synth tuning (Data) | documented |
| S18 | `setup.lead` | step 3 lit | Shift+Setup, 3 | lead synth on or off | documented |
| S19 | `setup.bass` | step 4 lit | Shift+Setup, 4 | bass synth on or off | documented |
| S20 | `setup.divider` | step 5 green (off) or red (on) | Shift+Setup, 5 | clock divider | documented |
| S21 | `setup.mutegroup` | step 6 off, red or green | Shift+Setup, 6 | BD1 mutes BD2, or BD2 mutes BD1 | documented |
| S22 | `setup.clearbank` | step 7 flashing | Shift+Setup, 7 | clear the current bank | documented |
| S23 | `setup.notesend` | step 8 green (on) or red (off) | Shift+Setup, 8 | MIDI note send | documented |
| S24 | `setup.startstop` | step 9 red (pulse) or green (level) | Shift+Setup, 9 | start/stop type | documented |
| S25 | `setup.reset` | step 10 flashes green | Shift+Setup, 10 | factory reset of the settings | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `trig` | | none | documented |
| M2 | `trig` | Rec/ManTrg | `play` | | none | documented |
| M3 | `play` | Rec/ManTrg | `trig` | | none | inferred |
| M4 | `trig`, `play` | Rec/ManTrg+BD1 | `rec` | any instrument key picks its track | none | documented |
| M5 | `rec` | Rec/ManTrg | `play` | | none | inferred |
| M6 | `play`, `trig` | Pattern | `pattern` | | none | documented |
| M7 | `pattern` | 1 | `play` | any step key loads that pattern (at the next bar when running) | none | documented; end state inferred |
| M8 | `play`, `rec` | Shuffle | `shuffle` | | none | documented |
| M9 | `shuffle` | Shuffle | back | after a step key picks the amount | none | documented |
| M10 | `rec` | Shift+Step Length | `fn.steplength` | | none | documented |
| M11 | `play` | Shift+Scale | `fn.scale` | Play mode only (global) | none | documented |
| M12 | `play`, `rec` | Shift+St Patt | `fn.store` | | none | documented |
| M13 | `play` | Shift+Roll Rec | `fn.rollrec` | | none | documented |
| M14 | `play` | Shift+Knob Rec | `fn.knobrec` | | none | documented |
| M15 | `play` | Shift+Meas | `fn.meas` | after the scale | none | documented |
| M16 | `play`, `trig` | Shift+Sync | `fn.sync` | | none | documented; From inferred |
| M17 | `play`, `trig` | Shift+Gate | `fn.gate` | | none | documented; From inferred |
| M18 | `play`, `trig` | Shift+Man/Step | `fn.recmode` | | none | documented; From inferred |
| M19 | `fn.*` | Select | back | confirms | none | documented |
| M20 | `fn.store` | Shift | back | aborts the store | none | documented |
| M21 | `trig`, `play` | Shift+Setup | `setup.menu` | | none | documented |
| M22 | `setup.menu` | 1 | `setup.learn` | | none | documented |
| M23 | `setup.menu` | 2 | `setup.tune` | | none | documented |
| M24 | `setup.menu` | 3 | `setup.lead` | | none | documented |
| M25 | `setup.menu` | 4 | `setup.bass` | | none | documented |
| M26 | `setup.menu` | 5 | `setup.divider` | | none | documented |
| M27 | `setup.menu` | 6 | `setup.mutegroup` | | none | documented |
| M28 | `setup.menu` | 7 | `setup.clearbank` | | none | documented |
| M29 | `setup.menu` | 8 | `setup.notesend` | | none | documented |
| M30 | `setup.menu` | 9 | `setup.startstop` | | none | documented |
| M31 | `setup.menu` | 10 | `setup.reset` | | none | documented |
| M32 | `setup.*` | Select | back | stores the value and closes the menu | none | documented |
| M33 | `setup.*` | Shift | back | cancels | none | documented |
| M34 | `setup.clearbank` | 7 | `trig` | the second press clears the bank | none | documented; end state inferred |
| M35 | `setup.learn` | wait | `setup.learn` | each note received moves on to the next instrument; Select stores at the end | drum notes | documented |
| M36 | `play`, `rec` | Shift+Clr Patt | same | clears the current pattern | none | documented |
| M37 | `play` | Shift+Dump | same | sends the current bank | none | documented |
| M38 | `play`, `pattern` | Shift+Set A | same | Set A; Set B and Set C likewise | CC 0 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the current bank | `play` | Shift + Dump; record 114,848 bytes on the computer | documented |
| T2 | Restore a bank | `play` | send the dump; no arming needed; it replaces the current bank | documented |
| T3 | Use it as a sound module | `trig` | send notes on channel 3 (or learn others on Setup 1) | documented |
| T4 | Program a track | `rec` | step keys set steps; Select + steps to edit; St Patt to keep | documented |
| T5 | Follow an analogue clock | `fn.sync` | step 13 red (inputs); the Play key is then out of use | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `setup.clearbank`, M34 | the current bank's 16 patterns are erased; no undo | documented |
| K2 | `setup.reset` | the global settings return to the factory values | documented |
| K3 | M36 | the current pattern is erased; no undo | documented |
| K4 | `fn.store` | overwrites the chosen location; no undo | documented |
| K5 | any received bank dump | replaces the current bank at once | documented |

## Remote navigation

No. MIDI plays the drums and the note tracks, CCs move the sound parameters and choose the set, and clock, start
and stop run the sequencer; nothing presses a key or reads the lights back.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Rec/ManTrg toggles straight back from Play to Manual Trigger, and how Record mode is left (moves tagged inferred) |
| Q2 | Which modes Shift + Sync, Gate and Man/Step work in |
| Q3 | The per-step functions (accent, bend, flam, hidden parameter, CV-track note entry) press by press |
