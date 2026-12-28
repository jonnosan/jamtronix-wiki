# Clavia Nord Rack 2: menu map

For OS 1.0 as Clavia's [Nord Lead 2 manual](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads) describes it (the rack and keyboard share the panel logic; the 2X adds banks). Complete at the level of
the play modes and the seven Shift-function buttons with their pages; the knobs' parameters are not listed. The display is three LED digits,
so "You see" is mostly a lit button and a value. Every row is from the manual; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Slot A, B, C, D | select the program slot to play and edit | each slot has its MIDI channel | documented |
| C2 | Program Up/Down | select programs; on Shift pages, set the value | program change | documented |
| C3 | Shift | held, the second labels; pressed again, back to normal | none | documented |
| C4 | Store | store; pressed twice in Manual mode, keeps its settings as the default | none | documented |
| C5 | Performance (Shift: Manual) | performance mode; with Shift, Manual mode (the panel as it is) | none | documented |
| C6 | Oct Shift + / − (Shift: Dump One, Dump All) | octave; with Shift, send SysEx | none | documented |
| C7 | Tune, Out Mode, Local, Prog. Ctrl, MIDI Ch, Special, System (with Shift) | the Shift functions; pressing again steps through that button's pages | none | documented |
| C8 | Knobs and switches | sound parameters | CCs (see [C1](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md#C1)) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> performance: Performance
    performance --> program: Performance
    program --> manual: Shift+Performance
    program --> store: Store
    program --> shift: Shift+function
    shift --> program: Shift
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number of the selected slot | (home) | programs per slot | documented |
| S2 | `performance` | the performance number; Performance lit | Performance | | documented |
| S3 | `manual` | Manual mode: the sound follows the panel | Shift+Performance | | documented |
| S4 | `store` | the display flashing a program number | Store | target | documented |
| S5 | `shift.tune` | master tune in cents, a dot for flat | Shift+Tune | | documented |
| S6 | `shift.out-ab` | out mode for slots A and B | Shift+Out Mode | | documented |
| S7 | `shift.out-cd` | out mode for slots C and D | Shift+Out Mode, Shift+Out Mode | | documented |
| S8 | `shift.local` | local on or off | Shift+Local | | documented |
| S9 | `shift.prog-ctrl` | program change on/off, controllers on/off, arpeggiator MIDI out | Shift+Prog. Ctrl | | documented |
| S10 | `shift.midi-ch` | slot MIDI channel, then global channel | Shift+MIDI Ch | | documented |
| S11 | `shift.special` | the Special pages: LFO 1 sync, LFO 2/arp sync, envelope triggers, velocity morph, aftertouch, control pedal; the left digit names the page | Shift+Special | | documented |
| S12 | `shift.system` | sustain pedal polarity, bend range, unison detune | Shift+System | | documented |
| S13 | `card-format` | the card's request to format, or UP to update it | unknown | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `program` | Local on, Special functions off | none | documented |
| M2 | `program` | Performance | `performance` | | none | documented |
| M3 | `performance` | Performance | `program` | | none | documented |
| M4 | `program`, `performance` | Shift+Performance | `manual` | | none | documented |
| M5 | `manual` | Shift+Performance | `program` | | none | documented |
| M6 | `program`, `performance`, `manual` | Store | `store` | | none | documented |
| M7 | `store` | Store | `program` | overwrites the program; only 01–40 internally | none | documented |
| M8 | `store` | Slot A | back | cancels | none | documented |
| M9 | `program`, `performance` | Shift+Tune | `shift.tune` | | none | documented |
| M10 | `program`, `performance` | Shift+Out Mode | `shift.out-ab` | | none | documented |
| M11 | `shift.out-ab` | Shift+Out Mode | `shift.out-cd` | | none | documented |
| M12 | `program`, `performance` | Shift+Local | `shift.local` | | none | documented |
| M13 | `program`, `performance` | Shift+Prog. Ctrl | `shift.prog-ctrl` | | none | documented |
| M14 | `program`, `performance` | Shift+MIDI Ch | `shift.midi-ch` | | none | documented |
| M15 | `program`, `performance` | Shift+Special | `shift.special` | | none | documented |
| M16 | `program`, `performance` | Shift+System | `shift.system` | | none | documented |
| M17 | `shift.*` | Shift | `program` | | none | documented |
| M18 | `program`, `performance` | Shift+Oct Shift + | same | Dump One: the current program or performance | none | documented |
| M19 | `program`, `performance` | Shift+Oct Shift − | same | Dump All: the bank | none | documented |
| M20 | any | a bank dump arrives | same | replaces the selected bank | the dump | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the programs | `program` | Shift + Oct Shift − with a recorder on MIDI Out | documented |
| T2 | Back up the performances | `performance` | Shift + Oct Shift − | documented |
| T3 | Set the global MIDI channel (the SysEx device ID) | `shift.midi-ch` | Program Up/Down | documented |
| T4 | Restore a factory program | `performance` | pick L0–L9 and store the slot's program, as the manual describes | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M7 | overwrites a program | documented |
| K2 | M20 | a received bank replaces the selected bank without asking | documented |
| K3 | `card-format` | formatting or updating a card erases what is on it (programs 1–11 of bank 1 when updating) | documented |

## Remote navigation

No. MIDI reaches every knob by CC and every memory by SysEx, and the all-controllers request reads the current settings, but nothing presses a button or reads the display. The read of the 2X's OS 1.00 confirms it: the firmware reads the buttons and knobs and drives the LEDs, but no SysEx message reads the display or injects a key or knob, and no hidden test or engineering menu was found ([S1](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md#S1), [S2](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md#S2); code).

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact page order inside Special and the 2X's extra Shift pages |
| Q2 | Whether the 2X's undocumented controller message ([U3](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md#U3)) also works on OS 1.06 |
