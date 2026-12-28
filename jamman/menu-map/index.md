# Lexicon JamMan: menu map

For the JamMan's only known software, from the [user guide](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lexicon_jamman_manual.pdf)
and the service manual's diagnostics as [Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)
restates them. Complete: the unit has three modes chosen by one knob and a diagnostics menu. The unit starts in the
mode the MODE knob points at; the map takes ECHO as home. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | INPUT, MIX, OUTPUT | analogue level, dry/wet balance, output level | none | documented |
| C2 | MODE | ECHO, SAMPLE, PUNCH IN LOOP and PHRASED LOOP with a loop length in beats (3, 4, 6, 8, 12, 16, 24 or MIDI); in diagnostics it picks the item | none | documented; reported (diagnostics) |
| C3 | RESET/BYPASS | reset or bypass, by mode | program change 2, 3 | documented |
| C4 | FUNCTION | steps through the mode's functions (layer, replace, mute; forward/reverse; divide) | program changes 4–8 | documented |
| C5 | SELECT | feedback, audio threshold, or which loop | program changes 9–19 | documented |
| C6 | TAP | tempo by two presses; record and play | program change 1 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> echo: power-on
    echo --> sample: MODE=SAMPLE
    echo --> loop: MODE=PUNCH IN LOOP
    sample --> echo: MODE=ECHO
    loop --> echo: MODE=ECHO
    off --> diag: power-on RESET/BYPASS+FUNCTION
    diag --> echo: item 9
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `echo` | ECHO lit; TEMPO blinks at the echo rate | (home) | rate, divide, feedback | documented |
| S2 | `sample` | SAMPLE lit | MODE=SAMPLE | direction, trigger threshold | documented |
| S3 | `loop.punch` | a PUNCH IN LOOP length lit | MODE=PUNCH IN LOOP | loops, layer, replace, mute | documented |
| S4 | `loop.phrased` | a PHRASED LOOP length lit | MODE=PHRASED LOOP | the same, acting at the loop boundary | documented |
| S5 | `diag.menu` | "d" | power-on: RESET/BYPASS+FUNCTION | | documented; reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| S6 | `diag.select` | an item number that follows the MODE knob | power-on: RESET/BYPASS+FUNCTION, RESET/BYPASS | | documented |
| S7 | `diag.test` | "r" while it runs, then "+" or "−" | power-on: RESET/BYPASS+FUNCTION, RESET/BYPASS, MODE=0-8 or 10-14 then RESET/BYPASS | | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| S8 | `diag.midi` | "1" and the edit indicator: the program-change channel | power-on: RESET/BYPASS+FUNCTION, RESET/BYPASS, MODE=15 then RESET/BYPASS | 0 (off) or 1–16 with SELECT | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `echo` | with MODE at ECHO | none | documented |
| M2 | `echo`, `sample`, `loop.punch`, `loop.phrased` | MODE=SAMPLE | `sample` | | none | documented |
| M3 | `echo`, `sample`, `loop.punch`, `loop.phrased` | MODE=PUNCH IN LOOP | `loop.punch` | | none | documented |
| M4 | `echo`, `sample`, `loop.punch`, `loop.phrased` | MODE=PHRASED LOOP | `loop.phrased` | | none | documented |
| M5 | `sample`, `loop.punch`, `loop.phrased` | MODE=ECHO | `echo` | | none | documented |
| M6 | `echo`, `sample`, `loop.punch`, `loop.phrased` | TAP | same | tempo, record or play by mode | program change 1 | documented |
| M7 | `off` | power-on: RESET/BYPASS+FUNCTION | `diag.menu` | | none | documented |
| M8 | `diag.menu` | RESET/BYPASS | `diag.select` | | none | documented |
| M9 | `diag.select` | MODE=15 then RESET/BYPASS | `diag.midi` | | none | documented |
| M10 | `diag.midi` | RESET/BYPASS | `diag.select` | the new channel is kept until power-off | none | documented |
| M11 | `diag.select` | MODE=9 then RESET/BYPASS | `echo` | back to normal play, in the mode the knob then points at | none | documented |
| M12 | `diag.select` | MODE=0-8 or 10-14 then RESET/BYPASS | `diag.test` | | none | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| M13 | `diag.test` | RESET/BYPASS | `diag.select` | after the result; item 7 runs until a failure or power-off | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Move program-change control off channel 1 | `diag.midi` | SELECT to the channel, RESET/BYPASS, then item 9 | documented |
| T2 | Test the audio memory after an upgrade | `diag.select` | MODE to item 6, RESET/BYPASS | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| T3 | Sync to a drum machine | `loop.punch` | set the beats, send MIDI clock, TAP to record | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `diag.test` | item 7 (burn-in) does not stop by itself until a test fails or power is removed | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |

## Remote navigation

No. Program changes 1–20 do the work of the keys and knobs within a mode, but the mode itself is the MODE knob's
position and nothing reads the display back.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the switch-on mode follows the knob in diagnostics too, or the unit leaves item 9 in a fixed mode |
| Q2 | How each test ends and returns to the item list |
| Q3 | What the MIDI positions of the MODE knob show |
