# Akai S950: menu map

The S950's eight functions, with the MIDI and DISK pages in full and the others by their first page, for the ROM OS
as the operator's manual describes it ([Internet Archive](https://archive.org/details/synthmanual-akai-S950ownersmanual)).
**Nothing was watched on a unit and no firmware was read.** Screen text is quoted only where the manual prints it;
page names are ours. The panel works as the [S900's](https://wiki.jamtronix.com/s900/menu-map/index.md): a function button opens page 01, PAGE
steps through the pages, two digits call one.

## Panel

A 2 × 40 backlit LCD, eight function buttons with lights, a blue numeric keypad, cursor and PAGE buttons, ON/+ and
OFF/−, ENT, three knobs and a rotary CONTROL (reported: [polynominal.com](https://polynominal.com/akai-s950) for the
count).

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, REC, EDIT SAMPLE, EDIT PROGRAM, MIDI, UTILITY, DISK, MASTER TUNE | choose a function; it opens on page 01 | none | documented |
| C2 | PAGE down, PAGE up | next or previous page | none | documented |
| C3 | 0–9 | two digits call a page; elsewhere, numbers | none | documented |
| C4 | cursor < and > | move between fields | none | documented |
| C5 | CONTROL | change a field | none | documented |
| C6 | ON/+, OFF/−, ENT | switch, step, confirm | none | documented |
| C7 | PB button; record trigger socket | play the selected sample; start recording | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> rec: REC
    play --> edit_sample: EDIT SAMPLE
    play --> edit_program: EDIT PROGRAM
    play --> midi: MIDI
    play --> utility: UTILITY
    play --> disk: DISK
    play --> master_tune: MASTER TUNE
    rec --> play: PLAY
    edit_sample --> play: PLAY
    edit_program --> play: PLAY
    midi --> play: PLAY
    disk --> play: PLAY
```

## States

### Functions

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the selected program | (home) | choose a program | documented |
| S2 | `master-tune` | the master tuning | MASTER TUNE | tuning | documented |
| S3 | `rec.p01` | the first REC page: the sample's name | REC | name; later pages set monitor, bandwidth, time, pitch, trigger, level (not mapped) | documented |
| S4 | `edit-sample.p01` | select, copy, rename, delete, and the sample's name | EDIT SAMPLE | choose a sample; later pages: level and pitch, replay mode, start, end, loop, crossfade loop, discard, splice, timestretch (not mapped) | documented |
| S5 | `edit-program.p01` | page 01 | EDIT PROGRAM | select, copy, rename, delete a program; 15 more pages as on the S900, with a filter envelope on 09 and MIDI offset on 16 (not mapped) | documented |
| S6 | `utility.p01` | page 01 | UTILITY | the ME35T trigger unit; further pages set its inputs | documented |

### MIDI

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S7 | `midi.p01` | `01 Basic MIDI channel, Omni on/off` | MIDI | basic channel, omni | documented |
| S8 | `midi.p02` | the test note's channel, key and velocity | MIDI, PAGE down | a test note | documented |
| S9 | `midi.p03` | incoming MIDI | MIDI, PAGE down x2 | nothing: a monitor | documented |
| S10 | `midi.p04` | page 04 | MIDI, PAGE down x3 | loudness, program change, pitch-wheel range | documented |
| S11 | `midi.p05` | `05 Control by MIDI (1) RS232 (2)` | MIDI, PAGE down x4 | MIDI or RS-232 | documented |

### DISK

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `disk.p01` | page 01 | DISK | rename the floppy (its volume number for a hard disk); hard-disk control | documented |
| S13 | `disk.p02` | three ways to load the disk, and how full it is against memory | DISK, PAGE down | load the whole disk, three ways | documented |
| S14 | `disk.p03` | page 03 | DISK, PAGE down x2 | load a program, with or without its samples | documented |
| S15 | `disk.p04` | page 04 | DISK, PAGE down x3 | load single samples | documented |
| S16 | `disk.p05` | page 05 | DISK, PAGE down x4 | wipe the disk and save the whole memory | documented |
| S17 | `disk.p06` | page 06 | DISK, PAGE down x5 | save a program, with or without its samples | documented |
| S18 | `disk.p07` | page 07 | DISK, PAGE down x6 | save a sample | documented |
| S19 | `disk.p08` | erase from the disk, and how full it is | DISK, PAGE down x7 | erase a sample or program from the disk | documented |
| S20 | `disk.p09` | `Wipe hard disk` and free space, or the floppy format | DISK, PAGE down x8 | format a floppy or hard disk | documented |
| S21 | `disk.p10` | page 10 | DISK, PAGE down x9 | load and save ME35T drum settings | documented |
| S22 | `disk.p11` | page 11 | DISK, PAGE down x10 | program changes load from the hard disk | documented |
| S23 | `disk.p12` | `12 Park hard disk` | DISK, PAGE down x11 | park the hard disk's heads | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | a disk in the drive loads first | none | documented |
| M2 | any | PLAY | `play` | | none | documented |
| M3 | any | REC | `rec.p01` | | none | documented |
| M4 | any | EDIT SAMPLE | `edit-sample.p01` | | none | documented |
| M5 | any | EDIT PROGRAM | `edit-program.p01` | | none | documented |
| M6 | any | MIDI | `midi.p01` | | none | documented |
| M7 | any | UTILITY | `utility.p01` | | none | documented |
| M8 | any | DISK | `disk.p01` | | none | documented |
| M9 | any | MASTER TUNE | `master-tune` | | none | documented |
| M10 | `midi.*`, `disk.*` | PAGE down | next | | none | documented |
| M11 | `midi.*`, `disk.*` | PAGE up | prev | | none | documented |
| M12 | `disk.p02`, `disk.p05`, `disk.p09` | ENT | same | loads, or wipes and saves, or formats | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a whole disk | `disk.p02` | choose 1, 2 or 3, ENT | documented |
| T2 | Save everything | `disk.p05` | ENT; the disk is wiped first | documented |
| T3 | Check what MIDI arrives | `midi.p03` | play | documented |
| T4 | Make the S950 follow one channel | `midi.p01` | omni off, set the channel | documented |
| T5 | Park a hard disk before moving the unit | `disk.p12` | ENT | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk.p02` | option 1 clears memory before loading | documented |
| K2 | `disk.p05` | wipes the whole disk before saving | documented |
| K3 | `disk.p08` | erases the chosen file from the disk | documented |
| K4 | `disk.p09` | formats the floppy, or wipes the whole hard disk | documented |
| K5 | power-off | memory is lost | documented |

## Remote navigation

No single documented message presses a key or reads the screen, but the S950's own ROM carries the poke/execute/peek
memory interface read from the code: peek the screen-text buffer (around `0x7b62`) to follow the display, poke the
key-code variable (`0x9194`) to inject a panel action. The mechanism is read from the code; the on-unit result is
untried (inferred).

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages of REC, EDIT SAMPLE, EDIT PROGRAM and UTILITY one by one |
| Q2 | Whether the S900's EDIT SAMPLE key chord for sending a sample (0 + ON + OFF) works on the S950 |
| Q3 | All screen text; none was seen on a unit |
