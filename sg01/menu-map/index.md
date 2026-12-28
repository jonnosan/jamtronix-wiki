# Akai SG01: menu map

For the SG01v as [Sound On Sound's review](https://www.soundonsound.com/reviews/akai-sg01v) describes it, with the
reset from [polynominal](https://www.polynominal.com/akai-sg01v/); the operator's manual was not read. The seven buttons
and the pages they show; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT PROGRAM | program choice; held, it shifts the other buttons to Level, FX Level, MIDI channel, Multi, Tune | program change | reported |
| C2 | SHAPE, TONE, SPECIAL | the patch's three macros | CC 16, 17, 18 | reported |
| C3 | LEVEL | part level | CC 7 | reported |
| C4 | DATA UP, DATA DOWN | values | none | reported |
| C5 | Volume knob, power switch | | none | reported |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    off --> program: power-on, DATA UP+DOWN (reset)
    program --> shape: SHAPE
    program --> tone: TONE
    program --> special: SPECIAL
    program --> level: LEVEL
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number | (home) | program | reported |
| S2 | `shape` | the Shape value | SHAPE | envelope or effect shape | reported |
| S3 | `tone` | the Tone value | TONE | filter cut-off | reported |
| S4 | `special` | the Special value | SPECIAL | the patch's third macro | reported |
| S5 | `level` | the level | LEVEL | part level | reported |
| S6 | `shift.fx-level` | FX level | SELECT PROGRAM+SHAPE | reverb level | inferred (which button shifts to which is not stated) |
| S7 | `shift.channel` | MIDI channel | SELECT PROGRAM+TONE | channel | inferred |
| S8 | `shift.multi` | Multi mode on or off | SELECT PROGRAM+SPECIAL | | inferred |
| S9 | `shift.tune` | tuning | SELECT PROGRAM+LEVEL | | inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `program` | | none | reported |
| M2 | `off` | power-on: DATA UP+DATA DOWN | `program` | factory reset first | none | reported |
| M3 | `any` | SHAPE | `shape` | | CC 16 sets it | reported |
| M4 | `any` | TONE | `tone` | | CC 17 sets it | reported |
| M5 | `any` | SPECIAL | `special` | | CC 18 sets it | reported |
| M6 | `any` | LEVEL | `level` | | CC 7 sets it | reported |
| M7 | `any` | SELECT PROGRAM | `program` | | program change | reported |
| M8 | `program` | SELECT PROGRAM+SHAPE | `shift.fx-level` | | none | inferred |
| M9 | `program` | SELECT PROGRAM+TONE | `shift.channel` | | none | inferred |
| M10 | `program` | SELECT PROGRAM+SPECIAL | `shift.multi` | | none | inferred |
| M11 | `program` | SELECT PROGRAM+LEVEL | `shift.tune` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `shift.channel` | DATA UP or DOWN | inferred |
| T2 | Make the unit multitimbral | `shift.multi` | on | inferred |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | settings and the edited sound return to factory values | reported ([polynominal](https://www.polynominal.com/akai-sg01v/)) |

## Remote navigation

No: MIDI selects programs and sets the macros and parameters, but nothing presses a button or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which button the shift gives each of Level, FX Level, MIDI channel, Multi and Tune |
| Q2 | Whether the SG01k and SG01p panels are the same as the SG01v's |
