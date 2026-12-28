# E-mu Procussion: menu map

For the software in the [operation manual](https://manualshive.com/en/manual/emu/procussion/2405024). Pages: the
main screen, the Master menu's functions in the manual's order and the Edit menu's groups; each function is one state.
Every row is from the manual unless marked. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MASTER | toggles the Master menu (LED lit inside it); it opens at the last function used | Remote Edit note 1 | documented |
| C2 | EDIT | toggles the Edit menu for the current kit | Remote Edit note 2 | documented |
| C3 | ENTER | home key; confirms an operation when its LED flashes | none | documented |
| C4 | CURSOR | moves the cursor; held while turning DATA, it moves both ways | Remote Edit note 3 | documented |
| C5 | DATA | stepped knob: values, and the function list when the cursor is on the title | Remote Edit notes 4 (up), 5 (down) | documented |
| C6 | VOLUME | master volume | none | documented |
| C7 | (none) | play the current zone | Remote Edit note 0 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    main --> master: MASTER
    master --> main: MASTER
    main --> edit: EDIT
    edit --> main: EDIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | channel, volume, pan; kit number and name | (home) | the kit for the shown channel | documented |
| S2 | `master.tune` | MASTER TUNE | MASTER | ±1 semitone in 1/64ths | documented; that it is first inferred |
| S3 | `master.transpose` | TRANSPOSE | MASTER, DATA | | documented; the path inferred |
| S4 | `master.submix` | SUBMIX OUTPUTS | MASTER, DATA x2 | each submix group to an output pair | documented; the path inferred |
| S5 | `master.midi-mode` | MIDI MODE | MASTER, DATA x3 | omni, poly, multi; the SysEx device ID | documented; the path inferred |
| S6 | `master.vel-curve` | GLOBAL VELOCITY CURVE | MASTER, DATA x4 | | documented; the path inferred |
| S7 | `master.tempo` | GLOBAL TRIGGER TEMPO | MASTER, DATA x5 | 20–260 BPM or MIDI | documented; the path inferred |
| S8 | `master.zone-map` | ZONE MAPS | MASTER, DATA x6 | factory or user zone map | documented; the path inferred |
| S9 | `master.envelope` | ENVELOPE MODE | MASTER, DATA x7 | | documented; the path inferred |
| S10 | `master.midi-enable` | MIDI ENABLE | MASTER, DATA x8 | each channel on or off | documented; the path inferred |
| S11 | `master.program-change` | PROGRAM CHANGE | MASTER, DATA x9 | | documented; the path inferred |
| S12 | `master.mode-change` | MIDI MODE CHANGE | MASTER, DATA x10 | | documented; the path inferred |
| S13 | `master.controllers` | MIDI CONTROLLER ASSIGN | MASTER, DATA x11 | CC 0–31 to sources | documented; the path inferred |
| S14 | `master.footswitch` | MIDI FOOTSWITCH ASSIGN | MASTER, DATA x12 | CC 64–79 | documented; the path inferred |
| S15 | `master.program-kit` | MIDI PROGRAM -> KIT | MASTER, DATA x13 | the map | documented; the path inferred |
| S16 | `master.auto-select` | AUTO-SELECT | MASTER, DATA x14 | | documented; the path inferred |
| S17 | `master.remote-edit` | REMOTE EDIT | MASTER, DATA x15 | on or off | documented; the path inferred |
| S18 | `master.send` | SEND MIDI DATA | MASTER, DATA x16 | what to send | documented; the path inferred |
| S19 | `master.viewing` | VIEWING ANGLE | MASTER, DATA x17 | +7 to −8 | documented; the path inferred |
| S20 | `master.demo` | DEMO SEQUENCE | MASTER, DATA x18 | | documented; the path inferred |
| S21 | `edit.kit` | kit and zone functions: name, stack select, key range, tuning, volume, pan, nontranspose, assignment, submix, enables, patches, footswitch, velocity curve, trigger tempo | EDIT | | documented; the path inferred |
| S22 | `edit.stack` | stack functions: name, instruments, tune, volume, pan, delay and start, reverse, envelopes, LFO, modulation, footswitches, switching, audition | EDIT, DATA | | documented; grouped here; the path inferred |
| S23 | `edit.copy` | Copy Zone, Copy Stack, Save Kit | EDIT, DATA x2 | | documented; grouped here; the path inferred |

The Master paths assume the menu opens on its first function and the functions follow the manual's order (inferred);
in fact it opens on the last one used (documented).

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `main` | | none | documented |
| M2 | `main`, `edit.*` | MASTER | `master.tune` | the first time; afterwards the last function used | note 1 with Remote Edit on | documented |
| M3 | `master.*` | DATA | next | with the cursor on the title | note 4 | documented |
| M4 | `master.*` | MASTER | `main` | | note 1 | documented |
| M5 | `main`, `master.*` | EDIT | `edit.kit` | | note 2 | documented |
| M6 | `edit.kit`, `edit.stack` | DATA | next | with the cursor on the title | note 4 | documented; grouped |
| M7 | `edit.*` | EDIT | `main` | | note 2 | documented |
| M8 | `master.send` | ENTER | same | sends the chosen data | none | documented |
| M9 | `master.demo` | ENTER | same | starts or stops the demo | none | documented |
| M10 | `edit.copy` | ENTER | same | runs Copy or Save Kit | none | documented |
| M11 | any | ENTER | same | cursor to home | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the user kits | `master.send` | DATA to User Kits, ENTER | documented |
| T2 | Let a pad kit or script work the panel | `master.remote-edit` | set On; then notes 0–5 | documented |
| T3 | Set the SysEx device ID | `master.midi-mode` | the ID beside the mode | documented |
| T4 | Keep an edited kit | `edit.copy` | Save Kit, pick a user slot, ENTER | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M10 | Save Kit overwrites the destination user kit | documented |
| K2 | `edit.*` | an edited kit not saved is lost when the kit changes | documented |

## Remote navigation

Partly. With Remote Edit on, MIDI notes 0–5 play the zone and press MASTER, EDIT, CURSOR and the two directions of
DATA, so a script can walk every menu above; ENTER has no note, so confirmations still need a hand, and nothing reads
the display. SysEx parameter messages (`03`) set any parameter of the current kit, and the requests read them back, so
editing does not need the panel at all. Turning Remote Edit on is itself a panel job; with it on, notes 0–5 no longer
play sounds.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `master.demo` | a running demo plays until ENTER | not by Remote Edit alone: ENTER has no note | ENTER | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The Master menu's real order on the unit, and which functions the manual groups together |
| Q2 | Whether Remote Edit works on any channel or only the basic one |
| Q3 | The diagnostics, if MASTER + EDIT at power-on opens them as on the Proteus |
