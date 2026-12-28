# Access Virus: menu map

For the Virus C and Rack XL as Access's [Virus C manual](https://www.virus.info/download/170) describes them (OS 5); the A, B, Rack and Classic have the same play modes and fewer menus.
Complete at the level of the play modes, the display-section menus and the power-on screens; the sound parameters reached by the section knobs are not listed, and the order of the menu pages is not mapped.
Every row is from the manuals; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SINGLE, MULTI | single mode, multi mode; held with VALUE to step programs, MULTI held with VALUE for parts | program change, SysEx program change ([P6](https://wiki.jamtronix.com/virus/midi-documented/index.md#P6)) | documented |
| C2 | EDIT (display section) | the main EDIT menu; its second labels include GLOBAL, RANDOM and MULTI EDIT | none | documented |
| C3 | PARAMETERS < > | step through a menu's parameters; one held and the other pressed jumps by groups | none | documented |
| C4 | VALUE − + | change the value; both together set the default; both held speed up | SysEx parameter change ([P1](https://wiki.jamtronix.com/virus/midi-documented/index.md#P1)) | documented |
| C5 | STORE | store; held at power-on for the SYSTEM UPDATE screen | none | documented |
| C6 | Section EDIT buttons and knobs | each section's local EDIT menu and its sound parameters | CC, poly pressure, SysEx | documented |
| C7 | TRANSPOSE − + together | panic; a double press resets controllers | none | documented |
| C8 | Oscillator EDIT + SYNC | audition: plays C3 | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> single: power-on
    off --> update: power-on, STORE held
    single --> multi: MULTI
    multi --> single: SINGLE
    single --> edit: EDIT
    multi --> edit: EDIT
    edit --> single: SINGLE
    single --> system: unknown
    update --> update_send: VALUE+, STORE, STORE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `single` | the MIDI channel, bank letter, number and name of the single | (home) | single program | documented |
| S2 | `multi` | the multi and its current part | MULTI | multi program, part | documented |
| S3 | `edit` | the main EDIT menu of the current single | EDIT | sound parameters | documented |
| S4 | `system` | the SYSTEM (global) menu: MIDI, system and dump pages | unknown | globals | documented; the button not given in the text read |
| S5 | `system.dump-tx` | MIDI DUMP TX | unknown | what to send | documented |
| S6 | `system.dump-rx` | MIDI DUMP RX | unknown | store or verify | documented |
| S7 | `system.device-id` | MIDI DEVICE ID | unknown | 00–0F, omni | documented |
| S8 | `system.memory-protect` | MEMORY PROTECT | unknown | on, off | documented |
| S9 | `update` | SYSTEM UPDATE, [STORE] Receive | unknown | | documented |
| S10 | `update.send` | the OS going out of MIDI Out; high block numbers | unknown | | documented |
| S11 | `receiving` | received blocks counting up while an OS file plays in | unknown | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `single` | | none | documented |
| M2 | `off` | power-on: STORE | `update` | | none | documented |
| M3 | `off` | power-on: LFO 1 SHAPE | `single` | resets some globals, such as the global channel; no programs lost | none | documented |
| M4 | `single` | MULTI | `multi` | | none | documented |
| M5 | `multi` | SINGLE | `single` | | none | documented |
| M6 | `single`, `multi` | EDIT | `edit` | | none | documented |
| M7 | `edit` | SINGLE | `single` | | none | inferred |
| M8 | `system.*` | PARAMETERS > | next | | none | documented |
| M9 | `system.*` | PARAMETERS < | prev | | none | documented |
| M10 | `update` | VALUE +, STORE, STORE, then VALUE + | `update.send` | the receiving unit already waiting | none | documented |
| M11 | `single`, `multi` | an OS update file arrives at MIDI In | `receiving` | B, C, Rack, Rack XL | the update file | documented |
| M12 | `update` | STORE, then an OS file arrives | `receiving` | Virus A | the update file | documented |
| M13 | `receiving` | STORE | `single` | all blocks in: burns the flash for about 30 s and resets | none | documented |
| M14 | `receiving` | any key, then STORE | `receiving` | after RECEPTION FAILED: arms the receiver again | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `system.dump-tx` | choose Total and send; record it | documented |
| T2 | Install an OS | `single` | play the file with clock off; STORE when the count ends | documented |
| T3 | Copy the OS to a second Virus | `update` | M10, then STORE on the receiver | documented |
| T4 | Set the device ID | `system.device-id` | VALUE | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M13 | writes the flash; power loss here can leave the unit unable to boot | documented (the warning); the result inferred |
| K2 | `system.dump-rx` and any received bank or total dump | replaces the RAM banks named, no question asked | documented |
| K3 | M3 | resets global settings | documented |

## Remote navigation

No. MIDI can change every sound parameter, select programs and request every dump, but Access documents no message that presses a button or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which button opens the SYSTEM menu on each model, and the order of its pages |
| Q2 | Whether the A, B and Classic show the same SYSTEM UPDATE screens |
| Q3 | Whether any undocumented SysEx reads the display or presses a key |
