# Lexicon 300 (M300): menu map

For software 3.0, from Lexicon's [300 V3.0 owner's manual](https://archive.org/details/Lexicon_300_V3.0_owners_manual).
Mapped: the mode keys, Control mode's nine pages and the MIDI page's three sub-pages, the store page and Purge Tools.
Summarised: the Setup Edit, Effect Edit and Mod Edit pages, whose content depends on the setup and algorithm. The 300L
runs the same modes from the LARC instead (documented: its manual), and is not mapped here. Nothing was watched on a
unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SETUP SELECT | select and run setups by soft knob or keypad and ENTER | program change (System channel) | documented |
| C2 | CONTROL | the nine global pages; audio carries on | none | documented |
| C3 | SETUP EDIT | the current setup's effects, levels, balances, mix, LFO, meters, two patches, name | SysEx or NRPN parameter changes | documented |
| C4 | EFFECT EDIT | the current effect's parameters, by page | SysEx or NRPN parameter changes; Dynamic MIDI | documented |
| C5 | MOD EDIT | the effect's four patches | none | documented |
| C6 | MACH | switch the panel between Machine A and B | none | documented |
| C7 | STORE | store a setup or effect to a register; confirms Control mode actions | none | documented |
| C8 | VALUE | show the values of the page's parameters | none | documented |
| C9 | PAGE UP, PAGE DOWN | the next or previous page | none | documented |
| C10 | Eight soft buttons | pick the parameter named above or below each | none | documented |
| C11 | Soft knob | change the picked parameter; can be a patch source | Dynamic MIDI | documented |
| C12 | Keypad, ENTER | numbers for setups and time codes | none | documented |
| C13 | LEVEL | analog input and output levels, with the soft knob and pages | none | documented |
| C14 | BYPASS A, BYPASS B | bypass or mute each machine's input, by Control page 7 | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> run: power-on
    run --> control: CONTROL
    control --> sub: soft button
    sub --> control: CONTROL
    run --> edit: SETUP EDIT, EFFECT EDIT, MOD EDIT
    edit --> store: STORE
    store --> run: STORE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `run` | the setup number (P or R) and name; the soft-knob value | (home) | which setup runs | documented; inferred (home) |
| S2 | `edit.setup` | page one: the effect(s) loaded; further pages: levels, balance, mix, LFO, meters, patches, name | SETUP EDIT | the setup | documented |
| S3 | `edit.effect` | the effect's parameters, four per line, by page | EFFECT EDIT | the effect | documented |
| S4 | `edit.mod` | patch 1–4: source, destination, value, threshold, scale | MOD EDIT | the patches | documented |
| S5 | `level` | input and output levels | LEVEL | levels | documented |
| S6 | `store` | the register to store to | SETUP EDIT, STORE | the register (soft knob) | documented |
| S7 | `control.event-list` | Event List: OFF, VIEW; ADD, DEL, EDIT, SNAP | CONTROL | the time code list | documented |
| S8 | `control.midi` | MIDI Mode AUTO, CHNL; map EDIT, DUMP | CONTROL, PAGE UP | automation output | documented |
| S9 | `control.machine` | the configuration; input and output choices | CONTROL, PAGE UP x2 | inputs, outputs, patch points | documented |
| S10 | `control.digital` | input format, clock, output format, input connector | CONTROL, PAGE UP x3 | 48 or 44.1 kHz; AES or S/PDIF; XLR, RCA, OPT | documented |
| S11 | `control.scms` | SCMS in and out | CONTROL, PAGE UP x4 | copy bits | documented |
| S12 | `control.emphasis` | emphasis in and out | CONTROL, PAGE UP x5 | emphasis | documented |
| S13 | `control.bypass` | Effect Load: MUTE or BYPASS; Bypass Btns: INMUTE or BYPASS | CONTROL, PAGE UP x6 | what loads and bypass do | documented |
| S14 | `control.copy` | Copy Tools: ENABLE or DISABLE; SETUP, EFX, MIDI | CONTROL, PAGE UP x7 | memory protect; copies | documented |
| S15 | `control.purge` | Purge Tools: FACTORY; SETUP, EFX, MIDI, TCODE | CONTROL, PAGE UP x8 | what to erase | documented |
| S16 | `sub.channels` | Sys, MachA and MachB channels | CONTROL, PAGE UP, CHNL | 1–16 or omni each | documented |
| S17 | `sub.map` | map number 1–128, S/EA/EB, the preset or register | CONTROL, PAGE UP, EDIT | table mode and the map | documented |
| S18 | `sub.dump` | Dump: the type; Bulk Dump Dly | CONTROL, PAGE UP, DUMP | which dump; the delay | documented |
| S19 | `sub.copy` | source and destination register | CONTROL, PAGE UP x7, SETUP | what to copy where | documented |
| S20 | `prompt.purge` | a warning, waiting for STORE | CONTROL, PAGE UP x8, FACTORY | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `run` | the last state | none | documented (300L manual); inferred (300) |
| M2 | any | SETUP SELECT | `run` | | program change loads without it | documented |
| M3 | any | SETUP EDIT | `edit.setup` | | none | documented |
| M4 | any | EFFECT EDIT | `edit.effect` | | none | documented |
| M5 | any | MOD EDIT | `edit.mod` | | none | documented |
| M6 | any | LEVEL | `level` | | none | documented |
| M7 | any | CONTROL | `control.event-list` | | none | documented; inferred (that page one comes first) |
| M8 | `control.*` | PAGE UP | next | | none | documented |
| M9 | `control.*` | PAGE DOWN | prev | | none | documented |
| M10 | `control.midi` | CHNL | `sub.channels` | | none | documented |
| M11 | `control.midi` | EDIT | `sub.map` | | none | documented |
| M12 | `control.midi` | DUMP | `sub.dump` | | none | documented |
| M13 | `sub.dump` | STORE | same | sends the chosen dump | none | documented |
| M14 | `control.copy` | SETUP | `sub.copy` | also EFX, MIDI | none | documented |
| M15 | `sub.copy` | STORE | same | copies | none | documented |
| M16 | `control.purge` | FACTORY | `prompt.purge` | also SETUP, EFX, MIDI, TCODE | none | documented |
| M17 | `prompt.purge` | STORE | same | erases | none | documented |
| M18 | `edit.setup` | STORE | `store` | also from `edit.effect` | none | documented |
| M19 | `edit.effect` | STORE | `store` | | none | documented |
| M20 | `store` | STORE | `run` | stores to the chosen register | none | documented |
| M21 | `edit.setup` | MACH | same | the panel switches machine | none | documented |
| M22 | `edit.setup` | PAGE UP | same | the next page of the setup | none | documented |
| M23 | `edit.effect` | PAGE UP | same | the next page of parameters | none | documented |
| M24 | any | BYPASS A | same | bypass or input mute, by `control.bypass` | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up all registers | `sub.dump` | choose All Registers, STORE | documented |
| T2 | Record parameter moves on a sequencer | `control.midi` | AUTO to SysEx or Non-registered Params | documented |
| T3 | Load any setup by MIDI | `sub.map` | set MAP and fill the table, or use FIX: 0–99 presets, 100–127 registers 1–28 | documented |
| T4 | Allow MIDI loads | `control.copy` | memory protect to ENABLE | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `prompt.purge` | FACTORY destroys every user change; SETUP, EFX, MIDI and TCODE erase their own area | documented |
| TC2 | M20 | overwrites the chosen register | documented |
| TC3 | `edit.effect` | a program change received before storing loses unsaved patches | documented |

## Remote navigation

Not by documented means. MIDI loads setups and effects (program change, map table), moves any parameter (SysEx, NRPN,
Dynamic MIDI) and dumps data; nothing in the owner's manual presses a key or reads the display. The code's panel
link to the front-panel controller is internal, and no SysEx for keys or the display was found, though the command
handler was not traced ([midi-undocumented.md](https://wiki.jamtronix.com/m300/midi-undocumented/index.md)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The page order inside Setup Edit, Effect Edit and Mod Edit for each algorithm |
| Q2 | Which page CONTROL opens first: page one, or the last used |
