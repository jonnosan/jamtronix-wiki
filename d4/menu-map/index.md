# Alesis D4 and DM5: menu map

For the DM5's software 1.01, from its [reference manual](https://www.alesis.com/rscdn/1580/documents/alesis_dm5_refmanual.pdf),
and the test modes of both units from the [service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=12).
Pages: the function buttons and their numbered pages; the parameters on each page are named, not mapped one by one. The
D4's panel has the same function names where the service manual mentions them (DRUMSET, VOICE, OUTPUT, MIDI, EXT
TRIG, the cursor buttons); its layout is otherwise taken to match (inferred). Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | DRUM SET | the top level: pick a drum set with VALUE | program change | documented |
| C2 | VOICE, TUNE, MIX, OUTPUT, GROUP | the selected note's sound, pitch, level and pan, output pair, assign group | NRPN `08`–`0F` (preview note) | documented |
| C3 | MIDI | five pages of MIDI settings; press again for the next | NRPN `10`–`17` | documented |
| C4 | EXT TRIG | six pages of trigger settings | NRPN `00`–`07`, `1B`–`1D` | documented |
| C5 | STORE | store the edit buffer (page 1 slot, page 2 name); runs page 5 of MIDI | NRPN `2E`, `2F` | documented |
| C6 | NOTE CHASE | the edited note follows incoming MIDI notes | NRPN `18` | documented |
| C7 | PREVIEW | play the selected note | none | documented |
| C8 | cursor < and > | move between parameters on a page and between pages; both together show the version | none | documented |
| C9 | VALUE knob | change the value | Data Entry, Increment, Decrement | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> drumset: power-on
    off --> test: power-on DRUMSET+GROUP
    drumset --> edit: VOICE, TUNE, MIX, OUTPUT, GROUP
    drumset --> midi: MIDI
    drumset --> trig: EXT TRIG
    drumset --> store: STORE
    edit --> drumset: DRUM SET
    midi --> drumset: DRUM SET
    trig --> drumset: DRUM SET
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `drumset` | the drum set number and name | (home) | drum set | documented |
| S2 | `edit.voice` | voice group, family and number of the selected note | VOICE | sound | documented |
| S3 | `edit.tune` | coarse and fine tune | TUNE | | documented |
| S4 | `edit.mix` | volume and pan | MIX | | documented |
| S5 | `edit.output` | output pair | OUTPUT | main or aux | documented |
| S6 | `edit.group` | assign group | GROUP | multi, single, group 1, 2 | documented |
| S7 | `midi.p1` | Root, Chan, Thru | MIDI | | documented |
| S8 | `midi.p2` | Local | MIDI x2 | | documented |
| S9 | `midi.p3` | PChg, controllers | MIDI x3 | | documented |
| S10 | `midi.p4` | the program change table | MIDI x4 | | documented |
| S11 | `midi.p5` | SysEx Backup: edit buffer, trigger setup, program table, System (All) | MIDI x5 | | documented |
| S12 | `trig.p1` | trigger, note, gain, velocity curve | EXT TRIG | | documented |
| S13 | `trig.p2` | Xtalk, Dec, Nois | EXT TRIG x2 | | documented |
| S14 | `trig.p3` | footswitch mode | EXT TRIG x3 | hi-hat or drum set advance | documented |
| S15 | `trig.p4` | footswitch note | EXT TRIG x4 | | documented |
| S16 | `trig.p5` | a further footswitch or hat note | EXT TRIG x5 | | documented; its exact parameter not read |
| S17 | `trig.p6` | the sixth page | EXT TRIG x6 | | documented (six pages); contents not read |
| S18 | `store.p1` | the destination drum set | STORE | | documented |
| S19 | `store.p2` | the name, a character at a time | STORE, cursor > | | documented |
| S20 | `factory` | recall a factory drum set | DRUM SET+STORE | source, destination | documented |
| S21 | `version` | the software version on the top line | cursor <+cursor > | | documented |
| S22 | `demo` | the demo song | DRUM SET+PREVIEW | | documented |
| S23 | `test` | Individual Test mode (DM5): a test number | power-on: DRUMSET+GROUP | test 1–8 | documented |
| S24 | `alltest` | every test in turn (DM5) | power-on: DRUMSET+MIDI | | documented |
| S25 | `d4test` | the D4 self test, a step at a time | power-on: MIDI+DRUMSET | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `drumset` | the last set and page are restored | none | documented |
| M2 | `off` | power-on: OUTPUT+VOICE | `drumset` | memory cleared, defaults loaded | none | documented |
| M3 | `off` | power-on: DRUMSET+GROUP | `test` | DM5 | none | documented |
| M4 | `off` | power-on: DRUMSET+MIDI | `alltest` | DM5 | none | documented |
| M5 | `off` | power-on: MIDI+DRUMSET | `d4test` | D4 | none | documented |
| M6 | `test` | MIX+OUTPUT | `drumset` | | none | documented |
| M7 | `d4test` | MIDI | same | the next test | none | documented |
| M8 | `drumset`, `edit.*`, `midi.*`, `trig.*` | VOICE | `edit.voice` | | none | documented |
| M9 | `drumset`, `edit.*`, `midi.*`, `trig.*` | TUNE | `edit.tune` | | none | documented |
| M10 | `drumset`, `edit.*`, `midi.*`, `trig.*` | MIX | `edit.mix` | | none | documented |
| M11 | `drumset`, `edit.*`, `midi.*`, `trig.*` | OUTPUT | `edit.output` | | none | documented |
| M12 | `drumset`, `edit.*`, `midi.*`, `trig.*` | GROUP | `edit.group` | | none | documented |
| M13 | `drumset`, `edit.*`, `trig.*` | MIDI | `midi.p1` | | NRPN `10`–`17` move the display there | documented |
| M14 | `midi.*` | MIDI | next, wraps | page 5 back to 1 | none | documented |
| M15 | `drumset`, `edit.*`, `midi.*` | EXT TRIG | `trig.p1` | | NRPN `00`–`07` | documented |
| M16 | `trig.*` | EXT TRIG | next, wraps | | none | documented; the wrap inferred from MIDI's |
| M17 | `drumset`, `edit.*` | STORE | `store.p1` | | none | documented |
| M18 | `store.p1` | cursor > | `store.p2` | | none | documented |
| M19 | `store.*` | STORE | `drumset` | stores over the chosen set | NRPN `2F` | documented |
| M20 | `midi.p5` | STORE | same | sends the chosen dump | none | documented |
| M21 | `drumset` | DRUM SET+STORE | `factory` | | NRPN `30`, `31` | documented |
| M22 | `factory` | STORE | `drumset` | the factory set replaces the destination | NRPN `2F` | documented |
| M23 | `drumset` | cursor <+cursor > | `version` | | none | documented |
| M24 | `version` | release the cursors | `drumset` | | none | inferred |
| M25 | `drumset` | DRUM SET+PREVIEW | `demo` | | none | documented |
| M26 | `demo` | any button | `drumset` | | none | documented |
| M27 | `edit.*`, `midi.*`, `trig.*`, `store.*` | DRUM SET | `drumset` | | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `midi.p5` | VALUE to System (All), STORE; or request each structure | documented |
| T2 | Save an edited set | `store.p1` | pick the slot, STORE | documented |
| T3 | Read the version | `version` | read the top line, or listen for the identity reply at power-on | documented |
| T4 | Restore one factory set | `factory` | pick source and destination, STORE | documented |
| T5 | Copy a D4's trigger setup to a DM5 | `midi.p5` on the D4 | send Trigger Setup into the DM5 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | OUTPUT+VOICE at power-on clears every drum set and setting | documented |
| K2 | M19 | stores over the chosen drum set, which is lost | documented |
| K3 | M22 | the factory set overwrites the destination | documented |
| K4 | `d4test` | before 1.02 the RAM test was destructive | documented |

## Remote navigation

Partly. On both units an NRPN number moves the display and cursor to that parameter, as a panel press would, and Data
Entry, Increment and Decrement then change it; NRPN `2F` stores and `30`–`32` recall factory sets; program change picks
the drum set. SysEx `04` writes text on the LCD, but nothing reads the display back, and the dumps (`00` System Info
includes the current set and the edit flag) are the only way to see state. Pages without an NRPN (the SysEx Backup
page, the version, the tests) need a hand.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `test`, `alltest`, `d4test` | test modes: a failed ROM, RAM or MIDI test waits for OUTPUT | no: power-on keys only | OUTPUT, or a power cycle | documented |
| R2 | `demo` | the demo plays until a button is pressed | no | any button | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The D4's own panel, page by page, and where it differs from the DM5's |
| Q2 | What EXT TRIG pages 5 and 6 hold |
| Q3 | Whether a SysEx `04` message pulls the unit out of an edit page or only overlays it |
