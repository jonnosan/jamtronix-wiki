# Korg SQ-1: menu map

The front panel's pages, shown by which lit button and LED pattern is active; there is no display. Rows come from
the owner's manual and Korg's FAQ; **nothing was watched on a unit and no firmware was read.** The map is complete at
the level of pages. The sequencer runs or stops on any page, so running is not a state of its own here.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route sq-1 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power button | on; held about 1 s, off; in `global`, save and restart | none | documented |
| C2 | START/STOP | start and stop the sequence; held at power-on, opens `global`; in `global`, the auto power-off setting (lit = on) | `FA` / `FC` over USB, when SYNC IN is unplugged | documented |
| C3 | 16 step knobs (A 1–8, B 1–8) | each step's value (pitch or other CV) | none; notes over USB set the CV only while the sequence is stopped | documented |
| C4 | 16 step buttons | edit the parameter chosen with MODE, step by step; with FUNCTION held, the CV settings; in `global`, the MIDI channel (one button per channel 1–16) | none | documented |
| C5 | MODE/CLEAR | step to the next edit page; FUNCTION+MODE clears the pattern's step settings; in `global`, the gate polarity (lit = +) | none | documented |
| C6 | FUNCTION | held, opens `cv-settings`; blinks when the batteries are low | none | documented |
| C7 | SEQUENCER MODE selector (8 positions) | how A and B run: alternate, in order A→B, in parallel back and forth, in parallel, A only with B as gate length, A only with B as slide, A at random with B as gate length, A and B at random; in `global`, the step resolution | none | documented |
| C8 | SPEED knob | tempo (ignored when SYNC IN has a cable, or when following USB clock) | `F8` clock over USB | documented |
| C9 | DUTY knob | gate length (ignored in the two modes where channel B sets it) | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> edit: power button
    off --> global: START/STOP held at power-on
    global --> edit: power button (saves, restarts)
    edit --> cv_settings: FUNCTION held
    cv_settings --> edit: FUNCTION released
    edit --> off: power button held
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `edit.gate` | MODE's GATE ON/OFF indicator; step buttons lit for steps whose gate is on | (home) | each step's gate on or off | documented; inferred (that this is the page at power-on) |
| S2 | `edit.active-step` | the ACTIVE STEP indicator; lit = the step is part of the sequence | MODE | which steps play | documented |
| S3 | `edit.slide` | the SLIDE indicator; lit = slide into that step | MODE x2 | per-step slide (channel B's in the slide mode) | documented |
| S4 | `edit.step-jump` | the STEP JUMP indicator | MODE x3 | nothing stored: a step button jumps there (running) or starts from there (stopped) | documented |
| S5 | `cv-settings` | FUNCTION lit; the step buttons show each channel's CV range (1 V, 2 V, 5 V, 8 V) and behaviour (LINEAR, MINOR, MAJOR, CHROMA) | FUNCTION held | CV A and B range and behaviour | documented |
| S6 | `global` | the buttons show the stored settings | power-on: START/STOP | auto power-off (START/STOP), MIDI channel A (step buttons; B = A + 1), gate polarity (MODE/CLEAR), sync in/out polarity, step resolution (selector) | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power button | `edit.gate` | | none | documented; inferred (the page) |
| M2 | `off` | power-on: START/STOP | `global` | | none | documented |
| M3 | `global` | power button | `edit.gate` | saves the settings and restarts | none | documented; inferred (the page) |
| M4 | `edit.gate` | MODE | `edit.active-step` | | none | documented |
| M5 | `edit.active-step` | MODE | `edit.slide` | | none | documented |
| M6 | `edit.slide` | MODE | `edit.step-jump` | | none | documented |
| M7 | `edit.step-jump` | MODE | `edit.gate` | | none | documented; inferred (it wraps) |
| M8 | `edit.*` | FUNCTION held | `cv-settings` | | none | documented |
| M9 | `cv-settings` | FUNCTION released | back | | none | inferred |
| M10 | `edit.*` | FUNCTION+MODE/CLEAR | same | all gates on, all steps active, all slides off | none | documented |
| M11 | `edit.*` | START/STOP | same | starts or stops the sequence | `FA` / `FC` | documented |
| M12 | any | power button held about 1 s | `off` | | none | documented |
| M13 | `edit.*`, `cv-settings` | no running for about 4 hours | `off` | auto power-off on | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `global` | press the step button of the channel for A (B is the next one); power button | documented |
| T2 | Set the gate polarity for a synth that wants − | `global` | MODE/CLEAR unlit; power button. Leave the selector on one of the two random positions to keep the step resolution as it was | documented |
| T3 | Use V/oct or Hz/V | `cv-settings` | the range button of each channel: 1 V, 2 V, 5 V (V/oct) or 8 V (Hz/V) | documented |
| T4 | Quantise to a scale | `cv-settings` | the behaviour button: MINOR, MAJOR or CHROMA (root fixed at C) | documented |
| T5 | Turn auto power-off off | `global` | START/STOP unlit; power button | documented |
| T6 | Clear the step settings | `edit.gate` | FUNCTION+MODE/CLEAR | documented |
| T7 | Use it as a MIDI-to-CV converter | `edit.gate` | sequence stopped; send notes over USB on channel A or B | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M10 | clears every step's gate, active and slide setting | documented |
| K2 | `global` | the power button saves *all* global settings, the step resolution included, from wherever the buttons and selector are | documented |

## Remote navigation

No. Over USB a script can start and stop the sequence, clock it and play the CV outputs with notes, and read the
firmware version, but no message presses a button or changes a page, and nothing reports which page is showing.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which page the unit starts on, and whether MODE wraps from STEP JUMP to GATE |
| Q2 | Which button sets the sync polarity in `global`: the manual names MODE for both gate and sync polarity |
| Q3 | Whether the step button settings survive power-off |
| Q4 | Which selector positions give which resolution and sync ratio in `global`: this manual edition shows three resolutions; [betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) reports six combinations of resolution and SYNC ×1 or ×2 from another source |
| Q5 | Any hidden page: no firmware was read |
