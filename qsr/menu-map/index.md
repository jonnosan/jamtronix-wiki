# Alesis QSR: menu map

For the software described in the QSR reference manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)); no version is stated. Complete
for the play and edit modes, Global pages 1–14 of the nineteen and the Store pages the manual names; the program,
mix and effects edit pages are summarised. In Global mode the VALUE knob steps through the pages and the CURSOR keys
pick a parameter; in Store mode the CURSOR keys step through the pages. Every row is from the manual; nothing was
watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROG, MIX | Program Play and Mix Play | SysEx mode select (`0D`) | documented; SysEx reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| C2 | EDIT SELECT | the edit modes; again to step through them | none | documented |
| C3 | BANK SELECT UP (GLOBAL), DOWN (COMPARE) | banks; in edit, Global and Compare | bank select CC 0 and 32 | documented |
| C4 | STORE | Store mode; carries out a store page | none | documented |
| C5 | CURSOR left, CURSOR right | parameter; in Store, the page; both together show the version | none | documented |
| C6 | VALUE knob | value; in Global, the page | direct parameter edit (`10`) | documented; SysEx reported |
| C7 | MIDI channel keys, number keys (00–120, 0–9) | channel; program number | program change | documented |
| C8 | VOLUME | analogue output level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> prog: power-on
    prog --> mix: MIX
    mix --> prog: PROG
    prog --> prog_edit: EDIT SELECT
    mix --> mix_edit: EDIT SELECT
    prog_edit --> fx_edit: EDIT SELECT
    prog_edit --> global: BANK SELECT UP
    prog --> store: STORE
    mix --> demo: MIX+BANK SELECT UP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `prog` | Program Play: PROG, bank, number and name | (home) | program | documented; the unit returns to its last program or mix, taken here as a program |
| S2 | `mix` | Mix Play | MIX | mix | documented |
| S3 | `prog-edit` | Program Edit: the four sounds' pages | EDIT SELECT | | documented |
| S4 | `fx-edit` | Effects Edit: configuration and the four buses | EDIT SELECT, EDIT SELECT | | documented |
| S5 | `mix-edit` | Mix Edit: the 16 channels' level, pan, effects, program | MIX, EDIT SELECT | | documented |
| S6 | `compare` | the stored version of the edited program or mix | EDIT SELECT, BANK SELECT DOWN | | documented |
| S7 | `demo` | Play Autodemo and a song number | MIX+BANK SELECT UP | | documented |
| S8 | `version` | the software version, for a moment | CURSOR left+CURSOR right | | documented |
| S9 | `global.master-pitch` | GLOBAL EDIT, Master Pch, page 1 | EDIT SELECT, BANK SELECT UP | | documented |
| S10 | `global.master-tune` | page 2, Master Tune | EDIT SELECT, BANK SELECT UP, VALUE right | | documented |
| S11 | `global.gm` | page 3, General MIDI mode | EDIT SELECT, BANK SELECT UP, VALUE right x2 | | documented |
| S12 | `global.controller-a` | page 4, controller A | EDIT SELECT, BANK SELECT UP, VALUE right x3 | | documented |
| S13 | `global.controller-b` | page 5, controller B | EDIT SELECT, BANK SELECT UP, VALUE right x4 | | documented |
| S14 | `global.controller-c` | page 6, controller C | EDIT SELECT, BANK SELECT UP, VALUE right x5 | | documented |
| S15 | `global.controller-d` | page 7, controller D | EDIT SELECT, BANK SELECT UP, VALUE right x6 | | documented |
| S16 | `global.pedal-1` | page 8, pedal 1 | EDIT SELECT, BANK SELECT UP, VALUE right x7 | | documented |
| S17 | `global.pedal-2` | page 9, pedal 2 | EDIT SELECT, BANK SELECT UP, VALUE right x8 | | documented |
| S18 | `global.program-select` | page 10, MIDI Program Select | EDIT SELECT, BANK SELECT UP, VALUE right x9 | Off, On, a channel | documented |
| S19 | `global.io-mode` | page 11, I/O Mode | EDIT SELECT, BANK SELECT UP, VALUE right x10 | MIDI, PC 38.4K, PC 31.25K, MAC 1MHz | documented |
| S20 | `global.midi-out` | page 12, MIDI Out | EDIT SELECT, BANK SELECT UP, VALUE right x11 | Out or Thru | documented |
| S21 | `global.mix-group` | page 13, Mix Group Channel | EDIT SELECT, BANK SELECT UP, VALUE right x12 | | documented |
| S22 | `global.clock` | page 14, Clock | EDIT SELECT, BANK SELECT UP, VALUE right x13 | Int48kHz, Int44.1k, Ext48kHz, Ext44.1k | documented |
| S23 | `store.write` | Store page 1: store the edited program or mix | STORE | destination | documented |
| S24 | `store.load-card` | Store page 9: load a bank from a card | STORE, CURSOR left x2 | | documented |
| S25 | `store.save-card` | Store page 8: save the user bank to a card | STORE, CURSOR left x3 | card bank | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `prog` | | none | documented |
| M2 | `off` | power-on: CURSOR left+CURSOR right | `prog` | globals and edit buffers reinitialised | none | documented |
| M3 | any | PROG | `prog` | the way out when lost | SysEx `0D 00` | documented; SysEx reported |
| M4 | any | MIX | `mix` | | SysEx `0D 01` | documented; SysEx reported |
| M5 | `prog` | EDIT SELECT | `prog-edit` | | none | documented |
| M6 | `prog-edit` | EDIT SELECT | `fx-edit` | | none | documented |
| M7 | `mix` | EDIT SELECT | `mix-edit` | then program edit, then effects edit | none | documented |
| M8 | `prog-edit`, `fx-edit`, `mix-edit` | BANK SELECT DOWN | `compare` | if edited | none | documented |
| M9 | `prog-edit`, `fx-edit`, `mix-edit` | BANK SELECT UP | `global.master-pitch` | | none | documented |
| M10 | `global.*` | VALUE right | next | | none | documented |
| M11 | `global.*` | VALUE left | prev | | none | documented |
| M12 | `prog`, `mix` | MIX+BANK SELECT UP | `demo` | | none | documented |
| M13 | `demo` | MIX | `mix` | stops the demo | none | documented |
| M14 | `prog`, `mix` | CURSOR left+CURSOR right | `version` | | none | documented |
| M15 | `version` | wait | back | | none | documented |
| M16 | `prog`, `mix`, `prog-edit`, `fx-edit`, `mix-edit` | STORE | `store.write` | | none | documented |
| M17 | `store.write` | CURSOR left x2 | `store.load-card` | | none | documented |
| M18 | `store.write` | CURSOR left x3 | `store.save-card` | | none | documented |
| M19 | `store.*` | STORE | same | carries out the page | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the user bank to a card | `store.save-card` | choose the card bank, STORE | documented |
| T2 | Connect a computer by the serial port | `global.io-mode` | PC 31.25K or PC 38.4K; set back to MIDI after | documented |
| T3 | Record to ADAT at 44.1 kHz | `global.clock` | Int44.1k | documented |
| T4 | Read the version | `version` | read it | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | resets every Global setting and empties the edit buffers | documented |
| K2 | `store.load-card` | replaces the user bank with the card's | documented |
| K3 | `store.write` | overwrites the user program or mix chosen | documented |
| K4 | `global.io-mode` | in a serial mode the MIDI jacks are off, and a serial port with nothing attached can upset the unit | documented; the second part reported ([peatlabs/project-q](https://github.com/peatlabs/project-q/blob/main/serial/README.md)) |

## Remote navigation

Partly. SysEx selects Program or Mix mode (`0D`) and edits any parameter (`10`), and program changes select sounds,
but no message presses a key or reads the display, so a script cannot reach the Global or Store pages.

## Open questions

| ID | Question |
|---|---|
| Q1 | Global pages 15–19 |
| Q2 | The full list of Store pages, and which way CURSOR steps through them |
| Q3 | Whether the direct parameter edit (`10`) reaches Global and Store functions |
