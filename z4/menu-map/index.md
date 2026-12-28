# Akai Z4 and Z8: menu map

For OS 1.0, from the Z4/Z8 User Guide version 1.0 ([Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN)); the test pages (S25 to S27) are from the OS 1.45 image, read off line; no unit was watched.
The modes and, for Program, Multi, FX and Utilities, their main pages; the windows and the pages of Sample Edit, Record, Load and Save are
not mapped one by one.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SAMPLE, PROGRAM, MULTI, FX, RECORD, LOAD, SAVE, UTILITIES | choose a mode; each key has a light | SysEx `2C 01 <key>` then `2C 02 <key>`; the key codes were not found | documented; reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| C2 | F1–F6 | soft keys under the screen: pages and actions | SysEx `2C 01`, `2C 02`, codes 1–6 | documented; reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| C3 | CURSOR keys, JOG dial | select a parameter, change it | `2C 03` turns the dial | documented; reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| C4 | WINDOW | open the window of the selected parameter | as C1 | documented |
| C5 | SHIFT | second functions | as C1 | documented |
| C6 | PLAY | play the current sample or program | as C1 | documented |
| C7 | CLIPBOARD | store and recall a sample, program or multi | as C1 | documented |
| C8 | Q-LINK SETUP, Q-Link knobs (8 on the Z8, 4 on the Z4) | assign and move the real-time controls | `2C 04 <knob> <value>` | documented; reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| C9 | REC GAIN, MAIN VOLUME | levels | none | documented |
| C10 | Removable panel release (Z8) | detach the panel | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> startup: power
    startup --> program: PROGRAM
    startup --> multi: MULTI
    startup --> sample: SAMPLE
    startup --> record: RECORD
    startup --> fx: FX
    startup --> load: LOAD
    startup --> save: SAVE
    startup --> utilities: UTILITIES
    startup --> qlink: Q-LINK SETUP
```

Every mode key works from every mode.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `startup` | the Startup page, for a few seconds after power-on | (home) | — | documented |
| S2 | `program.main` | PROGRAM lit, MAIN page | PROGRAM | program, MIDI channel, level, polyphony | documented |
| S3 | `program.kgrp` | KGRP page | PROGRAM, F2 | keygroups and their zones (ZONE, ZnTUNE, ZnMOD pages under it) | documented |
| S4 | `program.assign` | ASSIGN page | unknown | modulation sources and destinations | documented |
| S5 | `program.midi` | MIDI page | unknown | program MIDI options, pitch bend | documented |
| S6 | `program.lfo` | LFO page | unknown | the two LFOs | documented |
| S7 | `program.filter` | FILTER page | unknown | the filter | documented |
| S8 | `program.envelp` | ENVELP page | unknown | the three envelopes | documented |
| S9 | `multi.select` | MULTI lit, SELECT page | MULTI | which multi | documented |
| S10 | `multi.main` | MAIN page: the parts | unknown | parts, programs, channels | documented |
| S11 | `multi.tune` | TUNE page | unknown | part tuning | documented |
| S12 | `multi.fx` | FX page | unknown | part effects sends | documented |
| S13 | `multi.change` | CHANGE page | unknown | program changes for multis | documented |
| S14 | `multi.midi` | MIDI page | unknown | MIDI filters per part | documented |
| S15 | `fx.patch` | FX lit, PATCH page | FX | effect inputs, outputs, types | documented |
| S16 | `fx.mix` | MIX page | unknown | effect levels | documented |
| S17 | `sample` | SAMPLE lit: a Sample Edit page (TRIM, LOOP and REGION pages are reached by soft keys) | SAMPLE | trim, loop, region, edit functions | documented |
| S18 | `record` | RECORD lit: source, mode, meters | RECORD | sampling | documented |
| S19 | `load` | LOAD lit: disk, folder, file | LOAD | what to load; UTILITY for delete and format | documented |
| S20 | `save` | SAVE lit | SAVE | what to save; UTILITY for delete and format | documented |
| S21 | `utilities.global` | UTILITIES lit, GLOBAL page | UTILITIES | master level, tuning, SCSI ID, MIDI OUT/THRU, contrast, date, system clock, digital sync, INIT | documented |
| S22 | `utilities.midi` | MIDI page: activity per port and channel | unknown | — | documented |
| S23 | `utilities.memory` | MEMORY page: memory fitted, free wave and CPU memory, item counts | unknown | CLEAR, TEST, COMPACT | documented |
| S24 | `qlink` | Q-LINK SETUP page | Q-LINK SETUP | Q-Link assignments | documented |
| S25 | `utilities.memtest` | the Memory Test dialog: confirm and run, then a pass or `Memory test failed` | unknown | — | documented; code (the page) |
| S26 | `testpage` | `THIS IS A TEST PAGE`: a developer's scratch page with a message-box button and sample widgets | unknown | — | code; inferred (no menu leads to it) |
| S27 | `cd` | the CD writer page, whose Mode can be `TEST+WRITE` or `TEST ONLY` | unknown | the burn mode | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `startup` | | none | documented |
| M2 | any | PROGRAM | `program.main` | | `2C 01`, `2C 02` with its code | documented |
| M3 | `program.*` | F2 | `program.kgrp` | | `2C 01 02`, `2C 02 02` (inferred) | documented |
| M4 | any | MULTI | `multi.select` | | `2C 01`, `2C 02` with its code | documented |
| M5 | any | FX | `fx.patch` | | `2C 01`, `2C 02` with its code | documented |
| M6 | any | SAMPLE | `sample` | | `2C 01`, `2C 02` with its code | documented |
| M7 | any | RECORD | `record` | | `2C 01`, `2C 02` with its code | documented |
| M8 | any | LOAD | `load` | | `2C 01`, `2C 02` with its code | documented |
| M9 | any | SAVE | `save` | | `2C 01`, `2C 02` with its code | documented |
| M10 | any | UTILITIES | `utilities.global` | | `2C 01`, `2C 02` with its code | documented |
| M11 | any | Q-LINK SETUP | `qlink` | | `2C 01`, `2C 02` with its code | documented |
| M12 | `utilities.memory` | EXIT | `utilities.global` | | soft key | documented |
| M13 | `utilities.global` | INIT, DO IT | same | every parameter back to factory values | soft keys | documented |
| M14 | `utilities.memory` | CLEAR, CLEAR MEMORY, DO IT, YES | same | erases everything in memory | soft keys | documented |
| M15 | `load`, `save` | UTILITY, DISK FORMAT, DO IT, DO IT | same | formats the disk | soft keys | documented |
| M16 | `load`, `save` | UTILITY, DELETE, DO IT | same | deletes the file or folder | soft keys | documented |
| M17 | `utilities.memory` | TEST | `utilities.memtest` | | soft key | documented; code (the page action) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Test the memory | `utilities.memory` | TEST | documented |
| T2 | Defragment memory | `utilities.memory` | COMPACT | documented |
| T3 | Set the sample rate | `utilities.global` | system clock: 44.1, 48 or 96 kHz | documented |
| T4 | Watch incoming MIDI | `utilities.midi` | a square per port and channel | documented |
| T5 | Make OUT B a thru | `utilities.global` | MIDI OUT/THRU setting | documented |
| T6 | Rehearse a CD burn without writing | `cd` | Mode `TEST ONLY` (or `TEST+WRITE` to test, then write) | code; inferred (`TEST+WRITE`) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M13 | every parameter back to its factory value | documented |
| H2 | M14 | everything in memory is erased | documented |
| H3 | M15 | the disk is erased | documented |
| H4 | M16 | a folder is deleted with everything in it | documented |
| H5 | SysEx 06 10 01 | locks the front panel | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

## Remote navigation

Partly. Akai's SysEx set presses and releases keys, turns the dial, sets Q-Link knobs and clicks at a screen position (reported:
[watzo/aksy](https://github.com/watzo/aksy)), but the codes of the mode keys were not found in any source read. Over USB the screen can be read back
(reported: [watzo/aksy](https://github.com/watzo/aksy)), so a script on USB can see where it is; over the MIDI sockets nothing is known to read it.
The mode keys are the way back from any page.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | the panel locked by SysEx 06 10 01 | the front panel stops responding | yes | send `06 10 00`; whether a power cycle clears it is not known | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| R2 | a held key | a press needs its release | yes, if the release is lost | send the release | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The key codes for `2C 01` |
| Q2 | Which page follows the Startup page |
| Q3 | Which soft key opens each page not given a path here |
| Q4 | Where the CD writer page sits in the menus, and whether any route reaches the developer test page |
