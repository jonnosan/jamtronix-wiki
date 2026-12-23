# Behringer FCB1010: menu map

The panel's modes for the **stock Behringer firmware**, from Behringer's user manual (March 2013 edition). No
firmware was read and nothing was watched on a unit. Complete at the level of the manual's pages: normal play,
global configuration (three pages), preset programming, and the power-on modes. There is no screen: the state shows
as the 3-digit display and which status LEDs are lit or flashing. A "long press" is about 2.5 s.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route fcb1010 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (rear) | power | none | documented |
| C2 | footswitches 1–10 (10 is marked 10/0) | choose a preset; in the setup pages, choose a function or enter digits | none | documented |
| C3 | UP (UP/ENTER) | next bank; in setup, next page or confirm; with DIRECT SELECT on, may toggle SWITCH 1 | none | documented |
| C4 | DOWN (DOWN/ESCAPE) | previous bank; in setup, previous page or cancel; a long press enters preset programming, or saves and leaves setup; with DIRECT SELECT on, may toggle SWITCH 2 | none | documented |
| C5 | EXPRESSION PEDAL A, B | send their controllers; in setup, pedal A enters values | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: POWER
    off --> global: DOWN held
    off --> selftest: 1+3 held
    off --> calibrate: 1+5 held
    off --> reset: 1+6, 1+7 or 1+8 held
    global --> play: long DOWN
    play --> program: long DOWN
    program --> play: long DOWN
    selftest --> calibrate: DOWN
    calibrate --> play
    reset --> play
```

## States

### Play and power-on

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank and preset number (e.g. `31` = bank 3, preset 1); with DIRECT SELECT on, `00` at first | (home) | nothing: footswitches choose presets, UP/DOWN banks | documented |
| S2 | `selftest` | every LED lit, then `A1` (MIDI OUT looped to IN) or `F1` (not) | power-on: 1+3 | nothing: press every switch to clear its LED; the relays click four times | documented |
| S3 | `calibrate` | VALUE 1, then VALUE 2 LEDs, per pedal | power-on: 1+5 | the end points of pedal A, then pedal B | documented (versions 1.4 and later) |
| S4 | `reset` | `09` counting to `00`, points flashing | power-on: 1+6 | nothing: all presets overwritten with a factory set | documented |

### Global configuration

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `global.direct-select` | DIRECT SELECT LED | power-on: DOWN | DIRECT SELECT on or off (switch 10) | documented |
| S6 | `global.midi-function` | MIDI FUNCTION LED | power-on: DOWN, UP | the function to set a channel for (switches 1–10: PRG CHG 1–5, CNT 1, CNT 2, EXP A, EXP B, NOTE) | documented |
| S6a | `global.function-chosen` | MIDI FUNCTION LED; the chosen footswitch's LED flashing | power-on: DOWN, UP, 1 | nothing: UP confirms the function | documented |
| S7 | `global.midi-channel` | MIDI CHAN LED and the channel | power-on: DOWN, UP, 1, UP | that function's channel (switches or pedal A) | documented |
| S8 | `global.config` | CONFIG LED | power-on: DOWN, UP, UP | switch 1/2: UP/DOWN toggle the relays with DIRECT SELECT on; 8 MERGE; 9 RUNNING STATUS; 5, 6, 7 are actions | documented |
| S9 | `global.copy-from` | VALUE 1 LED, the number flashing | power-on: DOWN, UP, UP, 5 | the preset to copy | documented |
| S10 | `global.copy-to` | VALUE 2 LED, the number flashing | power-on: DOWN, UP, UP, 5, UP | the preset to copy it to | documented |
| S11 | `global.sysex-wait` | switch 7 LED lit, flashing while data arrives | power-on: DOWN, UP, UP, 7 | nothing: waits for a dump | documented |

### Preset programming

Entered from `play` with the preset to edit chosen. Functions are switched on and off by a long press on their
footswitch (1–5 PRG CHG 1–5, 6 CNT 1, 7 CNT 2, 8 EXP A, 9 EXP B, 10 NOTE) and chosen for editing by a short press.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `program.switch` | number gone, SWITCH 1/2 LEDs flashing | hold DOWN | the two relays for this preset (switches 1, 2) | documented |
| S13 | `program.select` | SELECT LED | hold DOWN, UP | which functions are on (long press), which to edit (short press) | documented |
| S13c | `program.chosen-pc` | SELECT LED; the chosen footswitch's LED flashing | hold DOWN, UP, 1 | nothing: UP starts editing it | documented |
| S13d | `program.chosen-note` | SELECT LED; footswitch 10's LED flashing | hold DOWN, UP, 10 | nothing | documented |
| S13e | `program.chosen-cc` | SELECT LED; footswitch 6 or 7 flashing | hold DOWN, UP, 6 | nothing | documented |
| S13f | `program.chosen-exp` | SELECT LED; footswitch 8 or 9 flashing | hold DOWN, UP, 8 | nothing | documented |
| S13a | `program.pc` | NUMBER LED | hold DOWN, UP, 1, UP | a program change number, 1–128 (switches 1–5 = PRG CHG 1–5) | documented |
| S13b | `program.note` | NUMBER LED | hold DOWN, UP, 10, UP | the note, 0–127 | documented |
| S14 | `program.cc-number` | NUMBER LED | hold DOWN, UP, 6, UP | the controller number (6 = CNT 1, 7 = CNT 2) | documented |
| S15 | `program.cc-value` | VALUE 1 LED | hold DOWN, UP, 6, UP, UP | the controller value | documented |
| S16 | `program.exp-number` | NUMBER LED | hold DOWN, UP, 8, UP | the pedal's controller number (8 = EXP A, 9 = EXP B) | documented |
| S17 | `program.exp-low` | VALUE 1 LED | hold DOWN, UP, 8, UP, UP | the value with the pedal up | documented |
| S18 | `program.exp-high` | VALUE 2 LED | hold DOWN, UP, 8, UP, UP, UP | the value with the pedal down; must be above the low value | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `play` | | none | documented |
| M2 | `off` | power-on: DOWN | `global.direct-select` | held about 2.5 s | none | documented |
| M3 | `off` | power-on: 1+3 | `selftest` | | none | documented |
| M4 | `off` | power-on: 1+5 | `calibrate` | versions 1.4 and later; earlier ones start normally | none | documented |
| M5 | `off` | power-on: 1+6 | `reset` | 1+7 and 1+8 load the other two factory sets | none | documented |
| M6 | `play` | 1 | same | chooses a preset (or, with DIRECT SELECT on, the bank digit then the preset digit) | none | documented |
| M7 | `play` | UP | same | next bank (DIRECT SELECT off) | none | documented |
| M8 | `play` | DOWN | same | previous bank (DIRECT SELECT off) | none | documented |
| M9 | `play` | hold DOWN | `program.switch` | edits the preset last chosen | none | documented |
| M10 | `selftest` | DOWN | `calibrate` | after every switch has been pressed and the MIDI test shown | none | documented |
| M11 | `calibrate` | UP x4 | `play` | each press confirms one end point | none | documented; inferred (where it ends) |
| M12 | `reset` | wait | `play` | | none | documented |
| M13 | `global.direct-select` | UP | `global.midi-function` | | none | documented |
| M14 | `global.midi-function` | UP | `global.config` | without a function chosen | none | documented |
| M15 | `global.midi-function` | DOWN | `global.direct-select` | | none | documented |
| M16 | `global.config` | DOWN | `global.midi-function` | | none | documented |
| M17 | `global.midi-function` | 1 | `global.function-chosen` | 1–10 choose the function | none | documented |
| M18 | `global.function-chosen` | UP | `global.midi-channel` | | none | documented |
| M19 | `global.midi-channel` | UP | `global.midi-function` | confirms | none | documented; inferred (where it returns) |
| M20 | `global.config` | 5 | `global.copy-from` | | none | documented |
| M21 | `global.copy-from` | UP | `global.copy-to` | | none | documented |
| M22 | `global.copy-to` | UP | `global.config` | copies the preset | none | documented; inferred (where it returns) |
| M23 | `global.copy-from`, `global.copy-to` | DOWN | `global.config` | cancels | none | documented |
| M24 | `global.config` | 6 | same | sends the whole memory as a SysEx dump; its LED goes out when done | none | documented |
| M25 | `global.config` | 7 | `global.sysex-wait` | | none | documented |
| M26 | `global.sysex-wait` | a SysEx dump arriving | `global.config` | the LED goes out when it has been taken | a dump (`F0 00 20 32 … 0C …`) | documented |
| M27 | `global.*` | hold DOWN | `play` | **saves** the settings; the only way to keep them | none | documented |
| M28 | `program.switch` | UP | `program.select` | | none | documented |
| M29 | `program.select` | 1 | `program.chosen-pc` | 1–5 choose a program change (its LED flashes); held instead, they switch it on or off | none | documented |
| M30 | `program.select` | 10 | `program.chosen-note` | | none | documented |
| M31 | `program.select` | 6 | `program.chosen-cc` | 7 for CNT 2 | none | documented |
| M32 | `program.select` | 8 | `program.chosen-exp` | 9 for EXP B | none | documented |
| M33 | `program.chosen-pc` | UP | `program.pc` | | none | documented |
| M34 | `program.chosen-note` | UP | `program.note` | | none | documented |
| M35 | `program.chosen-cc` | UP | `program.cc-number` | | none | documented |
| M36 | `program.chosen-exp` | UP | `program.exp-number` | | none | documented |
| M37 | `program.pc`, `program.note`, `program.cc-value`, `program.exp-high` | UP | `program.select` | confirms | none | documented |
| M38 | `program.cc-number` | UP | `program.cc-value` | | none | documented |
| M39 | `program.exp-number` | UP | `program.exp-low` | | none | documented |
| M40 | `program.exp-low` | UP | `program.exp-high` | | none | documented |
| M41 | `program.cc-value` | DOWN | `program.cc-number` | one step back, the entry not kept | none | documented |
| M42 | `program.exp-low` | DOWN | `program.exp-number` | | none | documented |
| M43 | `program.exp-high` | DOWN | `program.exp-low` | | none | documented |
| M44 | `program.pc`, `program.note`, `program.cc-number`, `program.exp-number` | DOWN | `program.select` | cancels | none | documented |
| M45 | `program.*` | hold DOWN | `play` | confirmed entries are kept with the preset | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `global.config` | start recording on the computer, press 6; hold DOWN to leave | documented |
| T2 | Restore a backup | `global.sysex-wait` | play the dump into MIDI IN; hold DOWN to leave | documented |
| T3 | Set a function's MIDI channel | `global.midi-channel` | enter the channel, UP; hold DOWN to save | documented |
| T4 | Turn DIRECT SELECT on | `global.direct-select` | press 10; hold DOWN to save | documented |
| T5 | Program a preset's program change | `program.pc` | enter 1–128, UP; hold DOWN | documented |
| T6 | Copy a preset | `global.copy-from` | source, UP, target, UP; hold DOWN | documented |
| T7 | Recalibrate the pedals | `calibrate` | each end point, UP | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `reset` | every preset is overwritten with a factory set | documented |
| K2 | `global.sysex-wait`, M26 | the received dump replaces the whole memory | documented; inferred (the whole) |
| K3 | `calibrate` | on Behringer firmware it also clears the global settings | reported ([UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)) |
| K4 | power-off during global configuration | settings changed in global configuration are lost unless DOWN is held to leave | documented |

## Remote navigation

No, on the stock firmware: the only message it receives is a SysEx dump (M26), and it sends nothing that says what
page it is on. A dump can still set every preset and channel without the panel, once the unit is waiting for it.
The replacement firmware UnO2 adds remote presses: program changes 0–9 press footswitches 1–10, 14 and 15 press
DOWN and UP, a controller selects a bank and two more move the pedals, all on a chosen channel (documented, UnO2
manual; [fcb1010.eu](https://www.fcb1010.eu/uno.html)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The display during global configuration and programming: what digits it shows on each page (the manual shows LEDs, not digits) |
| Q2 | Whether UP on the last global page wraps to the first |
| Q3 | Where `global.midi-channel` and the copy pages return after UP |
| Q4 | Whether the SWITCH relay toggling by UP/DOWN (with DIRECT SELECT on) works in `play` only |
