# Akai X7000 and S700: menu map

The S700's buttons and the screens they open on its one-line LCD, from the English operator's manual
([Internet Archive](https://archive.org/details/manual_S700_OM_AKAI_EN)), version not stated. **Nothing was watched on
a unit; the map is from the manual, not traced from the firmware.** Complete at the level of buttons; where one button steps through several screens,
only those the manual names are listed. The X7000 has the same functions with more dedicated buttons (LFO SPEED,
LFO DEPTH, LFO DELAY, FILTER, LEVEL, RELEASE, AUTO LOOP, SCAN MODE, SCAN DIRECTION, RESAMPLE, CONSTANT PITCH and others,
reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) and is not mapped separately.

## Panel

19 buttons, the CONTROL wheel, recording, monitor and master levels; contrast at the back (reported:
[Sound On Sound](https://www.soundonsound.com/reviews/akai-s700)).

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SAVE, VERIFY, LOAD | disk: choose the sample number with CONTROL, press again to act | none | documented |
| C2 | NEW, OVER DUB | sample afresh, or record over the current sample | none | documented |
| C3 | SAMPLE, PROGRAM | choose the sample or program being edited | program change; Program Up socket | documented |
| C4 | KEY RANGE, TRANSPOSE, TUNE | the sample's keys in a program, its transposition, tuning | none | documented |
| C5 | START, END, LOOP, SCAN | trim and loop; SCAN chooses the replay mode, and pressed twice the direction | none | documented |
| C6 | LFO, OUT | LFO speed, depth, delay; release, level, filter, velocity, each by pressing again | none | documented |
| C7 | MIDI | channel, mode, program change | none | documented |
| C8 | AUDIO TRIGG | playback started by an audio signal | none | documented |
| C9 | PLAY | sound the current sample without a keyboard | a note | documented |
| C10 | CONTROL | change the value shown | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> load: power
    load --> save: SAVE
    load --> verify: VERIFY
    load --> new: NEW
    load --> edit: an edit button
    load --> midi: MIDI
    edit --> load: LOAD
    new --> load: LOAD
    midi --> load: LOAD
    save --> load: LOAD
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `load` | the model's name, then the prompt to load sample 1 | (home) | the sample number to load; LOAD again loads | documented |
| S2 | `save` | the prompt to save a sample number | SAVE | the sample number; SAVE again saves it with all program data | documented |
| S3 | `verify` | verifying | VERIFY | nothing: compares disk and memory | documented |
| S4 | `new.bandwidth` | the sample, its key and bandwidth | NEW | the key it is sampled at and the bandwidth | documented |
| S5 | `new.level` | the recording level meter | NEW, NEW | record level; then the sound starts the recording | documented |
| S6 | `overdub` | as NEW | OVER DUB | a recording mixed onto the current sample | documented |
| S7 | `edit.sample` | sample number | SAMPLE | which sample the edits act on | documented |
| S8 | `edit.program` | `P1` with the sample and its key range | PROGRAM | which program | documented |
| S9 | `edit.key-range` | the low and high key | KEY RANGE | keys 0 to 127 | documented |
| S10 | `edit.transpose` | transposition | TRANSPOSE | ±5 octaves, constant pitch | documented |
| S11 | `edit.tune` | tuning | TUNE | master and program tuning, ±100 cents | documented |
| S12 | `edit.start` | start point | START | the start | documented |
| S13 | `edit.end` | end point | END | the end | documented |
| S14 | `edit.loop` | loop point | LOOP | the loop point; an automatic search is offered | documented |
| S15 | `edit.scan-mode` | the replay mode | SCAN | one-shot, looping, alternating, drum trigger | documented |
| S16 | `edit.scan-direction` | reverse or forward | SCAN, SCAN | direction | documented |
| S17 | `edit.lfo` | LFO speed, then depth, then delay | LFO | the LFO | documented |
| S18 | `edit.out` | release, then level, filter cut-off, velocity | OUT | output and filter | documented |
| S19 | `edit.audio-trigger` | audio trigger on or off, and its note | AUDIO TRIGG | audio-triggered playback | documented |
| S20 | `midi` | MIDI channel, then mode and program change | MIDI | channel, mode 1 to 9, program change | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `load` | | none | documented |
| M2 | any | LOAD | `load` | | none | documented |
| M3 | any | SAVE | `save` | | none | documented |
| M4 | any | VERIFY | `verify` | | none | documented |
| M5 | any | NEW | `new.bandwidth` | | none | documented |
| M6 | `new.bandwidth` | NEW | `new.level` | | none | documented |
| M7 | any | OVER DUB | `overdub` | | none | documented |
| M8 | any | SAMPLE | `edit.sample` | | none | documented |
| M9 | any | PROGRAM | `edit.program` | | none | documented |
| M10 | any | KEY RANGE | `edit.key-range` | | none | documented |
| M11 | any | TRANSPOSE | `edit.transpose` | | none | documented |
| M12 | any | TUNE | `edit.tune` | | none | documented |
| M13 | any | START | `edit.start` | | none | documented |
| M14 | any | END | `edit.end` | | none | documented |
| M15 | any | LOOP | `edit.loop` | | none | documented |
| M16 | any | SCAN | `edit.scan-mode` | | none | documented |
| M17 | `edit.scan-mode` | SCAN | `edit.scan-direction` | | none | documented |
| M18 | any | LFO | `edit.lfo` | | none | documented |
| M19 | any | OUT | `edit.out` | | none | documented |
| M20 | any | AUDIO TRIGG | `edit.audio-trigger` | | none | documented |
| M21 | any | MIDI | `midi` | | none | documented |
| M22 | `load`, `save` | the same button again | same | loads or saves the sample number shown | none | documented |
| M23 | any | PLAY | same | sounds the current sample | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a sample from disk | `load` | choose the number, LOAD | documented |
| T2 | Save a sample and its programs | `save` | choose the number, SAVE | documented |
| T3 | Sample a sound | `new.bandwidth` | key and bandwidth, NEW, set the level, play the sound | documented |
| T4 | Silence a test tone | `edit.key-range` | set the program's range to empty, or record a sample | documented |
| T5 | Play programs from separate channels | `midi` | mode 7, 8 or 9 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `new.level` | recording replaces the sample in memory | documented |
| K2 | `overdub` | overdubbing can't be undone | documented |
| K3 | `save` | overwrites that side of the disk | documented |
| K4 | `load` | replaces the sample of that number in memory | documented |

## Remote navigation

No. No documented or reported message presses a key or reads the screen; MIDI reaches only notes, programs and modes.

## Open questions

| ID | Question |
|---|---|
| Q1 | The screens behind each press of LFO, OUT and MIDI exactly, and how they are left |
| Q2 | The X7000's own buttons screen by screen |
| Q3 | All screen text, none of which was seen on a unit |
