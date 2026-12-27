# Akai MPC60: menu map

The key-level menus of software version 3.1, from Roger Linn Design's 3.1 manual; no unit was watched. Each mode key opens a
screen or a numbered menu, and a number key picks an option; the fields inside each option screen are not mapped. Versions 1
and 2 had help screens and a different set of options, not mapped here. Sources: [sources.md](https://wiki.jamtronix.com/mpc60/sources/index.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 16 pads | play the active program's notes; with velocity and pressure | MIDI notes 35–98 to the sound generator | documented |
| C2 | BANK 2 (and A–D banks in 3.x), FULL LEVEL, 16 LEVELS | pad banks and pad behaviour | none | documented |
| C3 | PLAY START, PLAY, STOP, RECORD, OVER DUB | transport | MIDI Start, Continue, Stop when following MIDI clock; foot switches | documented |
| C4 | REWIND, FAST FORWARD, LOCATE, `<`, `>`, `<<`, `>>` | move in the sequence | Song Position Pointer when following clock | documented |
| C5 | MAIN SCREEN | back to the Play/Record screen | none | documented |
| C6 | SOUNDS, DISK, MIDI, EDIT, OTHER, DRUM MIX, TEMPO/SYNC | numbered menus or screens | none | documented |
| C7 | STEP EDIT, SONG MODE, ERASE, TIMING CORRECT, AUTO PUNCH, 2nd SEQ, EDIT LOOP, TRANSPOSE, COUNT IN, WAIT FOR KEY, TAP TEMPO | modes and functions with their own screen or light | none | documented |
| C8 | 0–9, ENTER, cursor keys, data entry knob, `+`, `−` | pick an option; fill in fields | none | documented |
| C9 | Four soft keys under the screen | the actions in angle brackets on the bottom line | none | documented |
| C10 | HELP | in 3.1 points to the manual: the help screens were removed | none | documented |
| C11 | Note Variation slider (Hihat Decay slider in 1.x and 2.x) | tuning, decay or attack of one note, recorded | one MIDI controller (MIDI, option 2) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play_record: power
    play_record --> playing: PLAY
    playing --> play_record: STOP
    play_record --> recording: RECORD+PLAY
    recording --> play_record: STOP
    play_record --> sounds: SOUNDS
    play_record --> disk: DISK
    play_record --> midi: MIDI
    play_record --> edit: EDIT
    play_record --> tempo: TEMPO/SYNC
    tempo --> sync: Sync soft key
    play_record --> other: OTHER
    play_record --> drum_mix: DRUM MIX
    play_record --> step_edit: STEP EDIT
    play_record --> song: SONG MODE
    play_record --> erase: ERASE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play-record` | `Play/Record`: sequence, tracks, the Now counter | (home) | sequence, track, channel and port, type, program | documented |
| S2 | `playing` | the counter moving | PLAY | track mutes, mix | documented |
| S3 | `recording` | the counter moving, record light | RECORD+PLAY | notes into the active track | documented |
| S4 | `sounds.menu` | `Programs` and `Sounds`, options 1–8 | SOUNDS | – | documented |
| S5 | `sounds.select` | `Select Program`, `Assign Note` | SOUNDS, 1 | active program; a sound and mode per note | documented |
| S6 | `sounds.envelope` | envelope, velocity, tuning for a note | SOUNDS, 2 | attack, decay, velocity modulation, tuning, poly mode, cutoffs | documented |
| S7 | `sounds.variation` | `Assign Note Var Slider` | SOUNDS, 3 | slider note and ranges | documented |
| S8 | `sounds.copy` | `Copy, Initialize Program` | SOUNDS, 4 | copy or initialise one or all programs | documented |
| S9 | `sounds.sample` | `Sample New Sound` | SOUNDS, 5 | level, threshold, length, monitor | documented |
| S10 | `sounds.edit` | `Edit Sound` | SOUNDS, 6 | start, end, cut and paste; compression and stereo joining | documented |
| S11 | `sounds.rename` | `Rename, Copy, Delete Sound` | SOUNDS, 7 | rename, copy, delete one or all sounds | documented |
| S12 | `sounds.trigger` | `Audio Trigger` | SOUNDS, 8 | the note the sync input fires | documented |
| S13 | `disk.menu` | `Save to Disk` and `Load, Other`, options 1–9 | DISK | – | documented |
| S14 | `disk.save-seq` | `Save a Sequence` | DISK, 1 | which sequence | documented |
| S15 | `disk.save-all` | `Save All Sequences & Songs` | DISK, 2 | file name | documented |
| S16 | `disk.save-sound` | `Save a Sound` | DISK, 3 | which sound | documented |
| S17 | `disk.save-program` | `Save a Program` | DISK, 4 | which program | documented |
| S18 | `disk.save-aps` | save all programs and sounds | DISK, 5 | file name | documented |
| S19 | `disk.save-par` | save system parameters | DISK, 6 | file name | documented |
| S20 | `disk.load` | load, erase or rename files | DISK, 7 | file; for version 2 files the conversion table | documented |
| S21 | `disk.other` | copy, format and SCSI | DISK, 8 | copy a floppy, format, SCSI status and hard disk format | documented |
| S22 | `disk.select` | `Select Disk` (only with MPC-SCSI and a disk) | DISK, 9 | floppy or a partition | documented |
| S23 | `midi.menu` | MIDI options 1–4 | MIDI | – | documented |
| S24 | `midi.pads` | `Assign Pads to Note Numbers` | MIDI, 1 | the note for each pad | documented |
| S25 | `midi.routing` | `MIDI Routing` | MIDI, 2 | active track receive channel, Local mode, Soft thru, slider controller, sustain to duration | documented |
| S26 | `midi.filter` | sound generator and sequencer input filters | MIDI, 3 | what is recorded or played | documented |
| S27 | `midi.notes-off` | all notes off | MIDI, 4 | sends All Notes Off | documented |
| S28 | `edit.menu` | `Edit Sequence`, options 1–9 | EDIT | time signature, track order, insert, delete and copy bars, copy events, copy a sequence, shift timing, edit note data | documented |
| S29 | `tempo` | `Tempo`: display mode, tap tempo | TEMPO/SYNC | tempo and its source | documented |
| S30 | `sync` | `Sync In` and `Sync Out` | TEMPO/SYNC, Sync soft key | sync mode and input, song pointer, clock output port, SMPTE generation | documented |
| S31 | `other` | metronome, foot switches, free memory | OTHER | click, count-in, foot switch roles; Init PAR, Rec 16 Chs | documented |
| S32 | `drum-mix` | the mixer menu | DRUM MIX | stereo, individual and echo mixes, mixer source | documented |
| S33 | `step-edit` | `Step Edit` with the event list | STEP EDIT | events, including SysEx bytes | documented |
| S34 | `song` | `Song mode` with its steps | SONG MODE | the 20 songs | documented |
| S35 | `erase` | `Erase` | ERASE | what to erase from a track or sequence; Initialize | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play-record` | auto-load from a floppy or SCSI may run first; a `.SYS` file on the floppy runs instead of or before start-up ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#boot-sequence)) | none | documented; reported |
| M2 | `play-record` | PLAY | `playing` | | MIDI Start when following clock | documented |
| M3 | `playing` | STOP | `play-record` | | MIDI Stop when following clock | documented |
| M4 | `play-record` | RECORD+PLAY | `recording` | | none | documented |
| M5 | `recording` | STOP | `play-record` | | none | documented |
| M6 | any | MAIN SCREEN | `play-record` | | none | documented |
| M7 | any | SOUNDS | `sounds.menu` | | none | documented |
| M8 | `sounds.menu` | 1 | `sounds.select` | | none | documented |
| M9 | `sounds.menu` | 2 | `sounds.envelope` | | none | documented |
| M10 | `sounds.menu` | 3 | `sounds.variation` | | none | documented |
| M11 | `sounds.menu` | 4 | `sounds.copy` | | none | documented |
| M12 | `sounds.menu` | 5 | `sounds.sample` | | none | documented |
| M13 | `sounds.menu` | 6 | `sounds.edit` | | none | documented |
| M14 | `sounds.menu` | 7 | `sounds.rename` | | none | documented |
| M15 | `sounds.menu` | 8 | `sounds.trigger` | | none | documented |
| M16 | any | DISK | `disk.menu` | | none | documented |
| M17 | `disk.menu` | 1 | `disk.save-seq` | | none | documented |
| M18 | `disk.menu` | 2 | `disk.save-all` | | none | documented |
| M19 | `disk.menu` | 3 | `disk.save-sound` | | none | documented |
| M20 | `disk.menu` | 4 | `disk.save-program` | | none | documented |
| M21 | `disk.menu` | 5 | `disk.save-aps` | | none | documented |
| M22 | `disk.menu` | 6 | `disk.save-par` | | none | documented |
| M23 | `disk.menu` | 7 | `disk.load` | | none | documented |
| M24 | `disk.menu` | 8 | `disk.other` | | none | documented |
| M25 | `disk.menu` | 9 | `disk.select` | only with MPC-SCSI and a disk | none | documented |
| M26 | any | MIDI | `midi.menu` | | none | documented |
| M27 | `midi.menu` | 1 | `midi.pads` | | none | documented |
| M28 | `midi.menu` | 2 | `midi.routing` | | none | documented |
| M29 | `midi.menu` | 3 | `midi.filter` | | none | documented |
| M30 | `midi.menu` | 4 | `midi.notes-off` | | none | documented |
| M31 | any | EDIT | `edit.menu` | | none | documented |
| M32 | any | TEMPO/SYNC | `tempo` | | none | documented |
| M33 | `tempo` | Sync soft key | `sync` | | none | documented |
| M34 | any | OTHER | `other` | | none | documented |
| M35 | any | DRUM MIX | `drum-mix` | | none | documented |
| M36 | any | STEP EDIT | `step-edit` | | none | documented |
| M37 | any | SONG MODE | `song` | | none | documented |
| M38 | any | ERASE | `erase` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Find the installed OS version | `off` | read the start-up screen | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)) |
| T2 | See whether MPC-SCSI is fitted | `disk.menu` | press 8: four options mean SCSI is fitted, two that it is not | documented |
| T3 | See whether the memory expansion is fitted (3.x) | `sounds.sample` | turn the length past 13.1 s; it goes higher only with the expansion | documented |
| T4 | Use the MPC60 as a sound module on one channel | `midi.routing` | set the active track receive channel; make the track a DRUM track | documented |
| T5 | Stop doubled notes from a keyboard with local control on | `midi.routing` | Soft thru off | documented |
| T6 | Clean the floppy head | `disk.load` | with a cleaning disk in, about 20 times | documented |
| T7 | Put system parameters back to factory values | `other` | Init PAR | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk.other` | formatting a floppy or a SCSI disk erases it | documented |
| K2 | `sounds.rename` | Delete All Sounds clears every sound in memory | documented |
| K3 | `sounds.copy` | initialising one or all programs | documented |
| K4 | `erase` | Initialize clears a sequence | documented |

## Remote navigation

No. MIDI plays notes, changes program and, when the unit follows MIDI clock, starts, stops and moves it; no message presses a
key or reads the display in any source found.

## Open questions

| ID | Question |
|---|---|
| Q1 | The fields of each option screen |
| Q2 | Versions 1 and 2: their menus and help screens |
| Q3 | Any service or test screens |
