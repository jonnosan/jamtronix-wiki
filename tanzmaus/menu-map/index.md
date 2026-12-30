# MFB Tanzmaus: menu map

There is no display: the state shows on the lights. The two lights above Rec tell the mode: both off is Play mode,
the left one Manual Trigger, the right one Step Record. The step keys mute tracks in Play mode and pick tracks and steps
in Record mode; Shift with a step key opens the function printed under it. Where a function has more than two values
the Shift light flashes and a step key picks the value; Shift closes it. The setup menu is Shift + step 16. This map is
from the [Tanzmaus user manual](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_en.pdf)
(©2015); the per-step record functions are listed, not mapped press by press. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Snd (Play) | held with a step key: the hidden sound parameter (attack transient, sample, LFO speed and wave); with Shift, start and stop | MIDI start, stop | documented |
| C2 | Select | reloads the pattern's sounds; with Shift, stores the knobs' sounds in the pattern; held with steps, selects them for editing; locks edited steps; confirms MIDI learn | none | documented |
| C3 | Rec (Real) | Play mode, Manual Trigger; held with a step key, Step Record on that track; with Shift, Realtime Record | none | documented |
| C4 | Patt (Bnk) | held with a step key: loads that pattern; with Shift, the bank | program change 0–63 (inferred) | documented |
| C5 | A/B (Chain) | plays part A or B (manual A/B mode); held with step keys, a chain of up to 16 patterns; with Shift, chain on or off | none | documented |
| C6 | Shift | the functions printed under the step keys; closes a function | none | documented |
| C7 | Step keys 1–16 | tracks BD, BD LFO, SD, RS, CP, CP LFO, TT, TT LFO, SP1, SP1 ALT, SP1 LFO, SP2, SP2 ALT, SP2 LFO; steps; values; with Shift: Shuffle, Last Step, Scale, A/B Toggle, Store Pattern, Clear Pattern, Copy A, Copy B, Dump Patt Bnk, Flam, Manual/Step Mode, Accent 1–4, Setup | notes play the learned instruments | documented |
| C8 | Sound knobs | 19: BD six, SD three, CP two, TT four, SP1 and SP2 two each | CCs on the instrument's channel | documented |
| C9 | Tempo | about 30–180 BPM | MIDI clock | documented |
| C10 | Data | each instrument's extra parameter, or an LFO's amount | CC | documented |
| C11 | Level knobs and Master Level | one per instrument; not stored | none | documented |
| C12 | Power, MIDI and audio sockets | the rear panel | — | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> trig: Rec
    trig --> play: Rec
    play --> rec: Rec+BD
    rec --> play: Rec
    play --> shift: Shift+step key
    play --> setup: Shift+Setup
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | both Rec lights off; step lights show mutes (dimmed when muted) | (home) | patterns, mutes, sounds, tempo | documented; home inferred |
| S2 | `trig` | left Rec light on | Rec | sounds; step keys play the instruments | documented |
| S3 | `rec.step` | right Rec light on; the track's steps lit | Rec+BD | steps, accents, flams, per-step sounds, the hidden parameter, LFOs | documented |
| S4 | `rec.real` | (Realtime Record armed; starts at the next step 1) | Rec+BD, Shift+Rec | knob movements over one pattern loop | documented |
| S5 | `shift.shuffle` | Shift flashing; the step of the current shuffle lit | Shift+Shuffle | shuffle, 1–16 | documented |
| S6 | `shift.laststep` | Shift flashing; the current last step lit | Shift+Last Step | pattern (or, in Record mode, track) length 1–16 | documented |
| S7 | `shift.scale` | Shift flashing; one of steps 1–5 lit | Shift+Scale | 32nds, 16th triplets, 16ths, 8th triplets, 8ths; only when stopped in Play mode | documented |
| S8 | `shift.store` | all step lights flashing | Shift+Store Pattern | the location, a step key | documented |
| S9 | `shift.flam` | Shift and all steps flashing | Rec+BD, Shift+Flam | one of 16 flam patterns for the selected steps | documented |
| S10 | `setup.menu` | Shift flashing; steps 1–8 show the settings | Shift+Setup | switches 2–8 toggle on their step | documented |
| S11 | `setup.learn` | the instruments' lights in turn, waiting for a note | Shift+Setup, 1 | a note and channel per instrument | documented |
| S12 | `setup.version` | two step lights: the version | Shift+Setup, 16 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `play` | | none | inferred |
| M2 | `play` | Rec | `trig` | | none | documented |
| M3 | `trig` | Rec | `play` | | none | documented |
| M4 | `play`, `trig` | Rec+BD | `rec.step` | any track key picks its track | none | documented |
| M5 | `rec.step`, `rec.real` | Rec | `play` | lights off | none | documented |
| M6 | `rec.step` | Shift+Rec | `rec.real` | | none | documented |
| M7 | `rec.real` | wait | `rec.step` | after one pattern loop | none | documented |
| M8 | `play`, `rec.step` | Shift+Shuffle | `shift.shuffle` | | none | documented |
| M9 | `play`, `rec.step` | Shift+Last Step | `shift.laststep` | | none | documented |
| M10 | `play` | Shift+Scale | `shift.scale` | stopped | none | documented |
| M11 | `play`, `rec.step` | Shift+Store Pattern | `shift.store` | | none | documented |
| M12 | `rec.step` | Shift+Flam | `shift.flam` | | none | documented |
| M13 | `shift.*` | Shift | back | closes; in `shift.store` it aborts | none | documented |
| M14 | `shift.store` | 1 | back | any step key stores to that location | none | documented |
| M15 | `play`, `trig`, `rec.step` | Shift+Setup | `setup.menu` | | none | documented |
| M16 | `setup.menu` | 1 | `setup.learn` | | none | documented |
| M17 | `setup.menu` | 16 | `setup.version` | | none | documented |
| M18 | `setup.menu` | 2 | same | steps 2–8 each toggle their switch | none | documented |
| M19 | `setup.*` | Shift | back | | none | documented |
| M20 | `setup.learn` | Select | back | when every instrument has a note; the Select light flashes | notes | documented |
| M21 | `play`, `rec.step` | Shift+A/B Toggle | same | auto or manual A/B | none | documented |
| M22 | `play`, `rec.step` | Shift+Clear Pattern | same | the part shown; twice, the whole pattern | none | documented |
| M23 | `play`, `rec.step` | Shift+Copy A | same | copies part A to B (Copy B the other way) | none | documented |
| M24 | `play` | Shift+Dump Patt Bnk | same | stopped: sends the current bank | none | documented |
| M25 | `play` | Shift+Manual/Step Mode | same | toggles Manual and Step mode | none | documented |
| M26 | `rec.step` | Shift+Accent 1 | same | the accent for selected steps (Accent 2–4 likewise) | none | documented |
| M27 | `play` | Patt/Bnk+1 | same | loads pattern 1 of the bank (any step key) | program change (inferred) | documented |
| M28 | `play` | Shift+Patt/Bnk | same | the next bank | none | documented |
| M29 | `play`, `trig`, `rec.step` | Shift+Play | same | starts or stops the sequencer | MIDI start, stop | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the firmware version | `setup.version` | read the two lit steps (1–6 the whole number, 7–16 the decimal) | documented |
| T2 | Back up a bank | `play` | stopped: Shift + Dump Patt Bnk; record the SysEx | documented |
| T3 | Restore a bank | `play` | stopped: send the dump; it replaces the selected bank | documented |
| T4 | Use it as a sound module | `setup.learn` | send a note for each instrument in turn, then Select | documented |
| T5 | Store a pattern | `shift.store` | a step key | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `shift.store`, M14 | overwrites that location; no undo | documented |
| K2 | M22 | erases part or all of the pattern; no undo | documented |
| K3 | a received bank dump in `play` | replaces the selected bank; no undo | documented |
| K4 | Shift + Select | overwrites the sounds stored in the pattern | documented |

## Remote navigation

No. Notes play the instruments, CCs move the sound parameters, program change probably picks patterns, and clock,
start and stop run the sequencer; nothing presses a key or reads the lights back.

## Open questions

| ID | Question |
|---|---|
| Q1 | The state after power-on (M1, inferred) |
| Q2 | What program change 0–63 does: patterns of the current bank, or all 64 |
| Q3 | How the OS update loader is entered |
