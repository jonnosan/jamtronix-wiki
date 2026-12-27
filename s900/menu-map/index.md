# Akai S900: menu map

The S900's eight functions and their pages, for the ROM OS as the operator's manual describes it
([Internet Archive](https://archive.org/details/synthmanual-akai-S900ownersmanual)); disk OS 2.x and 4.0 add pages
not mapped here. Complete at the level of pages, from the manual's contents and reference section; **nothing was
watched on a unit and no firmware was read.** Page names are ours, from the manual's headings.

## Panel

A 2 × 40 LCD, eight function buttons with lights, a numeric keypad, cursor and PAGE buttons, ON/+ and OFF/−, ENT, and
the CONTROL knob (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) for the key
list).

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, REC, EDIT SAMPLE, EDIT PROGRAM, MIDI, UTILITY, DISK, MASTER TUNE | choose a function; it opens on page 01 | none | documented |
| C2 | PAGE (down arrow), PAGE (up arrow) | next or previous page of the function | none | documented |
| C3 | 0–9 | two digits call a page directly (0 first for pages 1–9); elsewhere, numbers and letters | none | documented |
| C4 | cursor left, right, up, down | move the arrow between fields | none | documented |
| C5 | CONTROL | change the field the arrow points at; on the page number, change page | none | documented |
| C6 | ON/+, OFF/−, ENT | switch, step, confirm | none | documented |
| C7 | LETTER, SPACE | name entry | none | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| C8 | PLAY BACK; playback and record trigger sockets | sound the selected sample or program; start a recording | none | documented |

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

Every function button works from every page; the diagram shows only the way out to PLAY.

## States

### Play and tune

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the selected program; the list scrolls past | (home) | choose a program | documented |
| S2 | `master-tune` | the master tuning | MASTER TUNE | tuning; any function button leaves | documented |

### REC (sampling), in nine steps

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S3 | `rec.name` | step 1 | REC | the sample's name | documented |
| S4 | `rec.monitor` | step 2 | REC, PAGE down | the program to monitor through | documented; the PAGE route inferred |
| S5 | `rec.type` | step 3 | REC, PAGE down x2 | sample type | documented; the PAGE route inferred |
| S6 | `rec.bandwidth` | step 4 | REC, PAGE down x3 | audio bandwidth | documented; the PAGE route inferred |
| S7 | `rec.time` | step 5 | REC, PAGE down x4 | recording time | documented; the PAGE route inferred |
| S8 | `rec.pitch` | step 6 | REC, PAGE down x5 | the pitch it is played at | documented; the PAGE route inferred |
| S9 | `rec.trigger` | step 7 | REC, PAGE down x6 | trigger: level, key or socket | documented; the PAGE route inferred |
| S10 | `rec.levels` | step 8 | REC, PAGE down x7 | input level, with a meter | documented; the PAGE route inferred |
| S11 | `rec.sampling` | step 9 | REC, PAGE down x8 | starts the recording | documented; the PAGE route inferred |

### EDIT SAMPLE

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `edit-sample.p01` | page 01 | EDIT SAMPLE | select, copy, rename, delete a sample | documented |
| S13 | `edit-sample.p02` | page 02 | EDIT SAMPLE, PAGE down | the program to monitor through | documented |
| S14 | `edit-sample.p03` | page 03 | EDIT SAMPLE, PAGE down x2 | loudness, nominal pitch, fine pitch | documented |
| S15 | `edit-sample.p04` | page 04 | EDIT SAMPLE, PAGE down x3 | replay mode: one-shot, looping, alternating | documented |
| S16 | `edit-sample.p05` | page 05 | EDIT SAMPLE, PAGE down x4 | direction: normal or reverse | documented |
| S17 | `edit-sample.p06` | page 06 | EDIT SAMPLE, PAGE down x5 | start point | documented |
| S18 | `edit-sample.p07` | page 07 | EDIT SAMPLE, PAGE down x6 | end point | documented |
| S19 | `edit-sample.p08` | page 08 | EDIT SAMPLE, PAGE down x7 | loop length | documented |
| S20 | `edit-sample.p09` | page 09 | EDIT SAMPLE, PAGE down x8 | resample, discard before start or after end | documented |
| S21 | `edit-sample.p10` | page 10 | EDIT SAMPLE, PAGE down x9 | splice: the samples and the new name | documented |
| S22 | `edit-sample.p11` | page 11 | EDIT SAMPLE, PAGE down x10 | splice crossfade time | documented |
| S23 | `edit-sample.p12` | page 12 | EDIT SAMPLE, PAGE down x11 | splice order | documented |
| S24 | `edit-sample.send` | page 01, the EDIT SAMPLE light no longer flashing | EDIT SAMPLE, 0+ON+OFF | PAGE down sends the selected sample over MIDI | documented (an addendum) |

### EDIT PROGRAM

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S25 | `edit-program.p01` | page 01 | EDIT PROGRAM | select, copy, rename, delete a program | documented |
| S26 | `edit-program.p02` | page 02 | EDIT PROGRAM, PAGE down | key-loudness tilt, positional crossfade | documented |
| S27 | `edit-program.p03` | page 03 | EDIT PROGRAM, PAGE down x2 | select, copy, delete a keygroup | documented |
| S28 | `edit-program.p04` | page 04 | EDIT PROGRAM, PAGE down x3 | velocity crossfade, velocity switch point | documented |
| S29 | `edit-program.p05` | page 05 | EDIT PROGRAM, PAGE down x4 | soft sample and its key range | documented |
| S30 | `edit-program.p06` | page 06 | EDIT PROGRAM, PAGE down x5 | soft sample loudness, filter, transpose, fine pitch | documented |
| S31 | `edit-program.p07` | page 07 | EDIT PROGRAM, PAGE down x6 | loud sample and its key range | documented |
| S32 | `edit-program.p08` | page 08 | EDIT PROGRAM, PAGE down x7 | loud sample loudness, filter, transpose, fine pitch | documented |
| S33 | `edit-program.p09` | page 09 | EDIT PROGRAM, PAGE down x8 | keygroup envelope | documented |
| S34 | `edit-program.p10` | page 10 | EDIT PROGRAM, PAGE down x9 | velocity response | documented |
| S35 | `edit-program.p11` | page 11 | EDIT PROGRAM, PAGE down x10 | warp: automatic pitch bend | documented |
| S36 | `edit-program.p12` | page 12 | EDIT PROGRAM, PAGE down x11 | LFO | documented |
| S37 | `edit-program.p13` | page 13 | EDIT PROGRAM, PAGE down x12 | LFO depth from pressure and the wheel | documented |
| S38 | `edit-program.p14` | page 14 | EDIT PROGRAM, PAGE down x13 | filter key tracking | documented |
| S39 | `edit-program.p15` | page 15 | EDIT PROGRAM, PAGE down x14 | keygroup MIDI channel and status | documented |
| S40 | `edit-program.p16` | page 16 | EDIT PROGRAM, PAGE down x15 | keygroup audio output | documented |

### MIDI

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S41 | `midi.p01` | page 01 | MIDI | channel, omni on or off | documented |
| S42 | `midi.p02` | page 02 | MIDI, PAGE down | test note: channel, key, velocity, and a trigger that sends it | documented |
| S43 | `midi.p03` | page 03 | MIDI, PAGE down x2 | nothing: shows the MIDI coming in | documented |
| S44 | `midi.p04` | page 04 | MIDI, PAGE down x3 | pitch-wheel range | documented |
| S45 | `midi.p05` | page 05 | MIDI, PAGE down x4 | control by MIDI or RS-232; RS-232 rate | documented |

### UTILITY (with the ASK90 drum-trigger board)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S46 | `utility.p01` | page 1 | UTILITY | global trigger settings | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| S47 | `utility.p02` | page 2 | UTILITY, PAGE down | MIDI channel and note per input | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| S48 | `utility.p03` | page 3 | UTILITY, PAGE down x2 | capture and recovery times | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| S49 | `utility.p04` | page 4 | UTILITY, PAGE down x3 | gain, threshold, with a level bar | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |

### DISK

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S50 | `disk.p01` | clear memory and load the entire disk | DISK | ENT loads | documented |
| S51 | `disk.p02` | page 02 | DISK, PAGE down | load a program, or a program and its samples | documented |
| S52 | `disk.p03` | page 03 | DISK, PAGE down x2 | load a sample | documented |
| S53 | `disk.p04` | clear disk and save entire memory | DISK, PAGE down x3 | ENT erases the disk and saves | documented |
| S54 | `disk.p05` | page 05 | DISK, PAGE down x4 | save a program, or with its samples | documented |
| S55 | `disk.p06` | page 06 | DISK, PAGE down x5 | save a sample | documented |
| S56 | `disk.p07` | page 07 | DISK, PAGE down x6 | erase a sample or program from the disk | documented |
| S57 | `disk.p08` | page 08: asks whether to format | DISK, PAGE down x7 | format the disk | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | documented |
| M2 | any | PLAY | `play` | | none | documented |
| M3 | any | REC | `rec.name` | | none | documented |
| M4 | any | EDIT SAMPLE | `edit-sample.p01` | | none | documented |
| M5 | any | EDIT PROGRAM | `edit-program.p01` | | none | documented |
| M6 | any | MIDI | `midi.p01` | | none | documented |
| M7 | any | UTILITY | `utility.p01` | with the ASK90 fitted | none | documented; pages reported |
| M8 | any | DISK | `disk.p01` | | none | documented |
| M9 | any | MASTER TUNE | `master-tune` | | none | documented |
| M10 | `rec.*`, `edit-sample.*`, `edit-program.*`, `midi.*`, `utility.*`, `disk.*` | PAGE down | next | | none | documented |
| M11 | `rec.*`, `edit-sample.*`, `edit-program.*`, `midi.*`, `utility.*`, `disk.*` | PAGE up | prev | | none | documented |
| M12 | `edit-sample.p01` | 0+ON+OFF | `edit-sample.send` | | none | documented (an addendum) |
| M13 | `edit-sample.send` | PAGE down | `edit-sample.p01` | sends the sample over MIDI | none | documented (an addendum) |
| M14 | `disk.p01`, `disk.p04`, `disk.p08` | ENT | same | loads, or erases and saves, or formats | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a whole disk | `disk.p01` | ENT | documented |
| T2 | Save everything to a disk | `disk.p04` | ENT; the disk is erased first | documented |
| T3 | Send a sample to a computer or another Akai | `edit-sample.p01` | choose it, 0+ON+OFF, PAGE down | documented (an addendum) |
| T4 | Check what MIDI arrives | `midi.p03` | play | documented |
| T5 | Sound a note without a keyboard | `midi.p02` | set it and trigger | documented |
| T6 | Hand control to RS-232 | `midi.p05` | choose 2 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk.p01` | ENT clears all of memory before loading | documented |
| K2 | `disk.p04` | ENT erases the whole disk before saving | documented |
| K3 | `disk.p08` | formatting erases the disk | documented |
| K4 | `disk.p07` | erases the chosen file on the disk | documented |
| K5 | M13 | the panel may stay in send mode until the step on the missing addendum page is done | inferred |
| K6 | power-off | everything in memory is lost | documented |

## Remote navigation

No single Akai message presses a key or reads the screen, but the peek message
([U1](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages)), read from the code, reads any memory: the screen-text buffer (around `0x7b62`)
can be read to follow the display, and a key code written to the variable at `0x9194` injects a panel action. The
mechanism is read from the code; the on-unit result is untried (inferred).

## Open questions

| ID | Question |
|---|---|
| Q1 | The screen text of each page; nothing here was seen on a unit |
| Q2 | Whether REC's nine steps are reached with PAGE like the other functions (assumed here) |
| Q3 | The pages added by disk OS 2.x and 4.0 (crossfade loop, filter envelope, timestretch, compression) |
| Q4 | What the last, missing step of the sample-send addendum is |
