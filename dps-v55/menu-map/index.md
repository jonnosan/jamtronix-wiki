# Sony DPS-V55 and DPS-V77: menu map

For the DPS-V55 and V55M as the [V55M operating instructions](https://www.manualsdir.com/manuals/151933/sony-dps-v55m.html)
describe them. Complete at the level of modes and System pages; the effect parameters are one state. Every row is
from the manual. The DPS-V77's panel is not mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | on and off; recalls the last program | none | documented |
| C2 | Fx TYPE (SEARCH) | choose effects and structure; search programs by effect type | none | documented |
| C3 | BYPASS | effects off (or mute, by a setting) | none | documented |
| C4 | SAVE | store a program | none | documented |
| C5 | SYSTEM | MIDI and set-up pages; twice for set-up | none | documented |
| C6 | Rotary encoder | programs and values | program change | documented |
| C7 | EDIT PARAMETER < and > | step through parameters or pages; both together skip to another group | none | documented |
| C8 | EXIT | back to play mode | none | documented |
| C9 | ENTER (TAP) | confirm; tap tempo | controller 4 | documented |
| C10 | MIC assign switch, MIC GAIN, INPUT LEVEL 1–4 | analogue routing and levels | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> play: power-on SAVE+SYSTEM
    play --> fxtype: Fx TYPE
    play --> edit: EDIT PARAMETER
    play --> save: SAVE
    play --> system: SYSTEM
    play --> bypass: BYPASS
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | program number and name | (home) | program | documented |
| S2 | `fxtype` | effect type and structure | Fx TYPE | effects, structure | documented |
| S3 | `edit` | one effect parameter | EDIT PARAMETER > | values; TAP for time values | documented |
| S4 | `save` | the target program number | SAVE | 201–400 | documented |
| S5 | `bypass` | bypass or mute | BYPASS | | documented |
| S6 | `system.midi-ch` | System: MIDI Ch | SYSTEM | channel 1–16 | documented |
| S7 | `system.midi-omni` | System: MIDI Omni | SYSTEM, EDIT PARAMETER > | on, off | documented |
| S8 | `system.midi-out` | System: MIDI Out, Out/Thru | SYSTEM, EDIT PARAMETER > x2 | Out or Thru | documented |
| S9 | `system.midi-tabl` | System: MIDI Tabl, MIDI # and Prg # | SYSTEM, EDIT PARAMETER > x3 | program table | documented |
| S10 | `system.midi-bulk` | System: MIDI Bulk, Trans Sys or a range | SYSTEM, EDIT PARAMETER > x4 | what to send | documented |
| S11 | `setup.bypass` | System: Set Up, BYP Mode | SYSTEM x2 | Bypass or Muting | documented |
| S12 | `setup.tap` | System: Set Up, Tap Mode | SYSTEM x2, EDIT PARAMETER > | ×1/4 to ×3 | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | documented |
| M2 | `off` | power-on: SAVE+SYSTEM | `play` | All Initialize!! | none | documented |
| M3 | `play` | Fx TYPE | `fxtype` | | none | documented |
| M4 | `play` | EDIT PARAMETER > | `edit` | | none | documented |
| M5 | `play`, `fxtype`, `edit` | SAVE | `save` | | none | documented |
| M6 | `save` | ENTER (TAP) | `play` | stores | none | documented |
| M7 | `play` | BYPASS | `bypass` | | none | documented |
| M8 | `bypass` | BYPASS | `play` | | none | documented |
| M9 | `play` | SYSTEM | `system.midi-ch` | | none | documented |
| M10 | `system.*` | EDIT PARAMETER > | next | | none | documented |
| M11 | `system.*` | EDIT PARAMETER < | prev | | none | documented |
| M12 | `system.*` | SYSTEM | `setup.bypass` | | none | documented; from any page inferred |
| M13 | `play` | SYSTEM x2 | `setup.bypass` | | none | documented |
| M14 | `setup.*` | EDIT PARAMETER > | next | | none | documented |
| M15 | `system.midi-bulk` | ENTER (TAP) | same | sends the bulk transfer; MIDI Out must be set to Out | none | documented |
| M16 | `fxtype`, `edit`, `save`, `system.*`, `setup.*` | EXIT | `play` | | none | documented |
| M17 | `play` | rotary encoder | same | another program | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the user programs | `system.midi-bulk` | choose #201, > , choose #400, ENTER | documented |
| T2 | Back up the settings | `system.midi-bulk` | choose Sys, ENTER | documented |
| T3 | Map program changes | `system.midi-tabl` | pick MIDI #, >, pick the program | documented |
| T4 | Factory reset | `off` | hold SAVE and SYSTEM and switch on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | replaces all user programs and settings | documented |
| K2 | M6 | overwrites the chosen user program | documented |

## Remote navigation

No. MIDI selects programs, sets the master level and taps tempo; nothing documented presses keys or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether SYSTEM from any System page goes to Set Up, as assumed in M12 |
| Q2 | The DPS-V77's menus |
