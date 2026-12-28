# Korg M1R: menu map

For the software described in the M1R owner's manual (English, on
[soundprogramming.net](https://soundprogramming.net/synthesizers/korg/korg-m1r/)). Complete for the six modes and for
Global mode's functions page by page; the edit pages of programs and combinations and the sequencer's functions are
summarised as one state per mode. Each mode's functions are chosen with the number keys (function 0–9) and their
pages with PAGE + and PAGE −. Every row is from the manual and the power-on keys from
[Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/); nothing was
watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | COMBI, EDIT COMBI, PROG, EDIT PROG, SEQ, GLOBAL | the six modes | SysEx mode change (`4B` is sent; mode data `42` on request) | documented |
| C2 | INT, CARD | internal or card memory | none | documented |
| C3 | Number keys 0–9 | numbers; in an edit or Global mode, the function | program change in PROG and COMBI | documented |
| C4 | PAGE +, PAGE − | the pages of a function | none | documented |
| C5 | Cursor keys A–H | the parameter under each display field | none | documented |
| C6 | UP, DOWN, VALUE dial | change a value | SysEx parameter change (`41`) with Exclusive enabled | documented |
| C7 | START/STOP, REC | sequencer transport, recording | MIDI Start, Stop on external clock | documented |
| C8 | COMPARE, BANK HOLD | compare an edit with the stored one; hold the tens digit | none | documented |
| C9 | MASTER VOLUME, CONTRAST | level, display contrast | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> prog: power-on
    off --> version: power-on INT
    prog --> combi: COMBI
    combi --> prog: PROG
    prog --> edit_prog: EDIT PROG
    combi --> edit_combi: EDIT COMBI
    prog --> seq: SEQ
    prog --> global: GLOBAL
    version --> prog
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `prog` | Program mode: number and name | (home) | program number | documented; the unit returns to the mode it was in at power-off, taken here as Program |
| S2 | `combi` | Combination mode | COMBI | combination number | documented |
| S3 | `edit-prog` | Edit Program: functions 0–9 (oscillators, VDF, VDA, pitch, effects…) | EDIT PROG | | documented |
| S4 | `edit-combi` | Edit Combination: type, timbres, effects | COMBI, EDIT COMBI | | documented |
| S5 | `seq` | Sequencer mode: song, tracks, transport | SEQ | | documented |
| S6 | `version` | the ROM check; what it shows not found | power-on: INT | | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| S7 | `global.master-tune` | F 0-1 Master Tune | GLOBAL | | documented; that GLOBAL opens here inferred |
| S8 | `global.transpose` | F 1-1 Key Transpose | GLOBAL, 1 | | documented |
| S9 | `global.pedal` | F 2-1 Pedal Assign | GLOBAL, 2 | | documented |
| S10 | `global.scale` | F 3-1 Scale Type | GLOBAL, 3 | | documented |
| S11 | `global.user-scale` | F 3-2 User Scale | GLOBAL, 3, PAGE + | | documented |
| S12 | `global.drum-kit-1` | F 4-1 Drum Kit 1 | GLOBAL, 4 | | documented |
| S13 | `global.drum-kit-2` | F 4-2 Drum Kit 2 | GLOBAL, 4, PAGE + | | documented |
| S14 | `global.drum-kit-3` | F 4-3 Drum Kit 3 | GLOBAL, 4, PAGE + x2 | | documented |
| S15 | `global.drum-kit-4` | F 4-4 Drum Kit 4 | GLOBAL, 4, PAGE + x3 | | documented |
| S16 | `global.midi` | F 5-1 MIDI global channel, clock, overflow | GLOBAL, 5 | | documented |
| S17 | `global.midi-filter` | F 5-2 MIDI Filtering: program change, aftertouch, control change, exclusive | GLOBAL, 5, PAGE + | | documented |
| S18 | `global.protect-prog` | F 6-1 Program Memory Protect, internal and card | GLOBAL, 6 | | documented |
| S19 | `global.protect-combi` | F 6-2 Combination Memory Protect | GLOBAL, 6, PAGE + | | documented |
| S20 | `global.protect-seq` | F 6-3 SEQ Data Memory Protect | GLOBAL, 6, PAGE + x2 | | documented |
| S21 | `global.allocation` | F 6-4 Memory Allocation | GLOBAL, 6, PAGE + x3 | 100/100 or 50/50 | documented |
| S22 | `global.dump` | F 7-1 MIDI Data Dump | GLOBAL, 7 | which data | documented |
| S23 | `global.load-card` | F 8-1 Load from CARD | GLOBAL, 8 | | documented |
| S24 | `global.save-card` | F 9-1 Save to CARD | GLOBAL, 9 | | documented |
| S25 | `global.format-card` | F 9-2 Format CARD | GLOBAL, 9, PAGE + | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `prog` | | none | documented |
| M2 | `off` | power-on: INT | `version` | | none | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| M3 | `version` | wait | `prog` | | none | inferred |
| M4 | `off` | power-on: INT+COMBI+PROG | `prog` | memory initialised | none | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| M5 | any | PROG | `prog` | | none | documented |
| M6 | any | COMBI | `combi` | | none | documented |
| M7 | any | EDIT PROG | `edit-prog` | | none | documented |
| M8 | any | EDIT COMBI | `edit-combi` | | none | documented |
| M9 | any | SEQ | `seq` | | none | documented |
| M10 | any | GLOBAL | `global.master-tune` | | none | documented; the page inferred |
| M11 | `global.*` | 0 | `global.master-tune` | | none | documented |
| M12 | `global.*` | 1 | `global.transpose` | | none | documented |
| M13 | `global.*` | 2 | `global.pedal` | | none | documented |
| M14 | `global.*` | 3 | `global.scale` | | none | documented |
| M15 | `global.*` | 4 | `global.drum-kit-1` | | none | documented |
| M16 | `global.*` | 5 | `global.midi` | | none | documented |
| M17 | `global.*` | 6 | `global.protect-prog` | | none | documented |
| M18 | `global.*` | 7 | `global.dump` | | none | documented |
| M19 | `global.*` | 8 | `global.load-card` | | none | documented |
| M20 | `global.*` | 9 | `global.save-card` | | none | documented |
| M21 | `global.*` | PAGE + | next | within a function; whether it runs on into the next is not stated | none | documented |
| M22 | `global.*` | PAGE − | prev | the same | none | documented |
| M23 | `global.dump` | cursor H (DUMP) | same | sends the chosen data as SysEx | none | documented |
| M24 | `global.load-card`, `global.save-card`, `global.format-card` | cursor key of the command | same | asks before acting | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything over MIDI | `global.dump` | choose all data, DUMP | documented |
| T2 | Let a dump or parameter change in | `global.protect-prog` | protect OFF (and 6-2, 6-3); Exclusive ENA in `global.midi-filter` for parameter changes | documented |
| T3 | Run the ROM check | `version` | read the display | reported |
| T4 | Set the SysEx channel | `global.midi` | global channel | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M4 | erases programs, combinations, sequences and global settings | reported |
| K2 | `global.load-card` | replaces internal memory with the card's | documented |
| K3 | `global.format-card` | erases a RAM card | documented |
| K4 | `global.allocation` | changing the allocation clears memory the new split no longer holds (inferred) | inferred |

## Remote navigation

No. MIDI selects programs and combinations, SysEx changes parameters and moves every kind of data, and the M1R sends a
mode-change message when the mode is changed at the panel; no documented message presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which page GLOBAL opens on (M10): function 0 or the last one used |
| Q2 | Whether PAGE + runs on from the last page of one function into the next |
| Q3 | Whether a mode-data request (`12`) tells a script which page it is on, or only the mode |
