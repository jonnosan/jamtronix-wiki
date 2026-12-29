# Yamaha SPX990: menu map

From Yamaha's [owner's manual](https://archive.org/details/manualzz-id-1326386) (memory and edit modes, page 8 and
the chapters after it) and the [service manual](https://archive.org/details/yamaha_yamaha_spx990) (test program, RAM
initialise). Mapped: memory mode, the five edit pages and their sub-pages, the store page, the power-on test program
and the RAM initialise. The effect parameters inside each sub-page depend on the effect and are not mapped. Nothing
was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MEMORY | memory mode; selects PRESET, USER or CARD | program change | documented |
| C2 | EDIT | edit mode | none | documented |
| C3 | STORE | store the edited program to a user or card number, then back to memory mode | none | documented |
| C4 | BYPASS | bypass | the bypass foot switch | documented |
| C5 | PAGE ▲, PAGE ▼ | the next or previous edit page; in the test program, the test number | none | documented |
| C6 | Six function keys (▼ and ▲ under three labels) | pick the sub-page or value under each label | none | documented |
| C7 | Data entry dial | values, program numbers | controllers 1 and 2 | documented |
| C8 | Input level L, R | analogue input level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> memory: power-on
    off --> diag: power-on with PAGE up+MEMORY+EDIT
    off --> raminit: power-on with PAGE down+STORE+BYPASS
    memory --> edit: EDIT
    edit --> sub: a function key
    edit --> memory: MEMORY
    edit --> store: STORE
    store --> memory: STORE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `memory` | the program number on the LED, its name on the LCD | (home) | the program (dial); PRESET, USER, CARD | documented |
| S2 | `edit.p1` | Page1 Effect Parameter: PreFx, MainFx, PostFx | EDIT | | documented; inferred (that page 1 opens) |
| S3 | `edit.p2` | Page2 Effect Parameter: Naming, Assign | EDIT, PAGE ▲ | | documented |
| S4 | `edit.p3` | Page3 MIDI Function: PGMtbl, ExCTRL, Bulk | EDIT, PAGE ▲ x2 | | documented |
| S5 | `edit.p4` | Page4 Memory Card: Format, Save, Load | EDIT, PAGE ▲ x3 | | documented |
| S6 | `edit.p5` | Page5 System: Input, FootSw, Protect | EDIT, PAGE ▲ x4 | | documented |
| S7 | `sub.prefx` | the pre effect's parameters | EDIT, PreFx key | pre effect | documented |
| S8 | `sub.mainfx` | the main effect's parameters | EDIT, MainFx key | main effect | documented |
| S9 | `sub.postfx` | the post effect's parameters | EDIT, PostFx key | post effect | documented |
| S10 | `sub.naming` | the program name | EDIT, PAGE ▲, Naming key | name | documented |
| S11 | `sub.assign` | Ctrl 1 and 2: parameter and range | EDIT, PAGE ▲, Assign key | what controllers 1 and 2 move, per program | documented |
| S12 | `sub.pgmtbl` | the bank to use; the bank's table and channel | EDIT, PAGE ▲ x2, PGMtbl key | banks A–D, channels, program change 1–128 to memory numbers | documented |
| S13 | `sub.extctrl` | MIDI Controller 1 and 2: off or CC 1–95 | EDIT, PAGE ▲ x2, ExCTRL key | the two controllers, for all programs | documented |
| S14 | `sub.bulk` | All, System, User's Memory, PGM Change Tbl, User's Scale | EDIT, PAGE ▲ x2, Bulk key | what to send | documented |
| S15 | `sub.format` | RAM card format | EDIT, PAGE ▲ x3, Format key | | documented |
| S16 | `sub.save` | from user to card | EDIT, PAGE ▲ x3, Save key | | documented |
| S17 | `sub.load` | from card to user | EDIT, PAGE ▲ x3, Load key | | documented |
| S18 | `sub.input` | input mode: stereo, L mono, R mono | EDIT, PAGE ▲ x4, Input key | | documented |
| S19 | `sub.footsw` | foot switch function, memory inc/dec | EDIT, PAGE ▲ x4, FootSw key | | documented |
| S20 | `sub.protect` | user's memory protect on or off | EDIT, PAGE ▲ x4, Protect key | | documented |
| S21 | `store` | the user or card number to store to | EDIT, STORE | the number | documented |
| S22 | `diag` | DIAG. V1.0 and TEST INITIAL OK, or ACIA, PAGE or BATTERY NG | power-on: PAGE ▲+MEMORY+EDIT | the test number (page keys) | documented |
| S23 | `raminit` | the user memory returning to factory settings | power-on: PAGE ▼+STORE+BYPASS | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `memory` | the last program | none | documented |
| M2 | `off` | power-on: PAGE ▲+MEMORY+EDIT | `diag` | | none | documented |
| M3 | `off` | power-on: PAGE ▼+STORE+BYPASS | `raminit` | | none | documented |
| M4 | `raminit` | (done) | `memory` | | none | inferred |
| M5 | `memory` | EDIT | `edit.p1` | | none | documented; inferred (page 1) |
| M6 | `edit.*` | PAGE ▲ | next | | none | documented |
| M7 | `edit.*` | PAGE ▼ | prev | | none | documented |
| M8 | `edit.p1` | PreFx key | `sub.prefx` | | none | documented |
| M9 | `edit.p1` | MainFx key | `sub.mainfx` | | none | documented |
| M10 | `edit.p1` | PostFx key | `sub.postfx` | | none | documented |
| M11 | `edit.p2` | Naming key | `sub.naming` | | none | documented |
| M12 | `edit.p2` | Assign key | `sub.assign` | | none | documented |
| M13 | `edit.p3` | PGMtbl key | `sub.pgmtbl` | | none | documented |
| M14 | `edit.p3` | ExCTRL key | `sub.extctrl` | | none | documented |
| M15 | `edit.p3` | Bulk key | `sub.bulk` | | none | documented |
| M16 | `edit.p4` | Format key | `sub.format` | | none | documented |
| M17 | `edit.p4` | Save key | `sub.save` | | none | documented |
| M18 | `edit.p4` | Load key | `sub.load` | | none | documented |
| M19 | `edit.p5` | Input key | `sub.input` | | none | documented |
| M20 | `edit.p5` | FootSw key | `sub.footsw` | | none | documented |
| M21 | `edit.p5` | Protect key | `sub.protect` | | none | documented |
| M22 | `sub.*` | EDIT | `edit.*` | back to the page | none | documented |
| M23 | `edit.*` | MEMORY | `memory` | | none | documented |
| M24 | `sub.*` | MEMORY | `memory` | | none | documented |
| M25 | `edit.*` | STORE | `store` | | none | documented |
| M26 | `store` | STORE | `memory` | stores | none | documented |
| M27 | `sub.bulk` | function key | same | sends the chosen dump | a dump request does the same | documented |
| M28 | `memory` | BYPASS | same | | the bypass foot switch | documented |
| M29 | `diag` | function key 1 | same | runs the test shown; test 9 or 99 leaves to normal operation | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `sub.bulk` | choose All and send; or send `F0 43 2n 7E` requests | documented |
| T2 | Load any program by MIDI | `sub.pgmtbl` | map program changes 1–128 to memory numbers in the bank in use | documented |
| T3 | Move a parameter by MIDI | `sub.assign` | assign it to controller 1 or 2, then pick the CC in `sub.extctrl` | documented |
| T4 | Check the hardware | `diag` | step through tests 1–8, then 9 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `raminit` | erases the user programs, tables and setup | documented |
| TC2 | `diag` | test 8 erases the user memory; test 15 is for the factory | documented |
| TC3 | `sub.protect` | with protect off, received bulk data and stores overwrite user memory | documented; inferred (bulk data) |
| TC4 | `sub.format` | wipes the card | documented |
| TC5 | M26 | overwrites the chosen program | documented |

## Remote navigation

No. MIDI selects programs, moves two assigned parameters and dumps and loads memory; nothing presses keys or reads
the display (documented), and the code has no such message: the keys are read only from the panel port (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether EDIT opens page 1 or the last page used |
| Q2 | The parameter pages inside each effect |
