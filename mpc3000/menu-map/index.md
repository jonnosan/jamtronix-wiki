# Akai MPC3000: menu map

For OS 3.0 and 3.1, from the operator's manual ([mpcstuff.com](https://www.mpcstuff.com/content/MPC_Manuals/MPC3000_manual.pdf)) and the key matrix in
[MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp); no unit was watched. Each dedicated key opens its own screen or a
numbered menu of screens; the mode screens are listed, their fields and the numbered sub-screens are not.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 16 pads, PAD BANK, FULL LEVEL, 16 LEVELS, AFTER, ASSIGN | play sounds; four banks; velocity and pressure | MIDI notes 35–98 | documented |
| C2 | MAIN SCREEN | back to the Play/Record screen from anywhere | none | documented |
| C3 | DISK, PROGRAM/SOUNDS, MIXER/EFFECTS, MIDI, SONG, OTHER | mode screens and menus | none | documented |
| C4 | SEQ EDIT, STEP EDIT, EDIT LOOP, TRANSPOSE | sequence editing | none | documented |
| C5 | TEMPO/SYNC, TIMING CORRECT, SIMUL SEQ, AUTO PUNCH, COUNT IN, WAIT FOR | recording and sync settings | none | documented |
| C6 | PLAY, PLAY START, STOP, REC, OVER DUB, LOCATE, <<, <, >, >> | transport and locate | MIDI Start, Stop and Song Position when synced to MIDI (inferred from the chart) | documented |
| C7 | ERASE, TAP TEMPO, HELP | erase while playing, tap the tempo, help for the current field | none | documented |
| C8 | Soft keys 1–4, numeric keys, cursor keys, data wheel, ENTER | fields and actions on screen | none | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| C9 | Note Variation slider, footswitches 1–2 | real-time control | a controller can be assigned to the slider | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power
    main --> playing: PLAY
    playing --> main: STOP
    main --> recording: REC+PLAY
    recording --> main: STOP
    main --> screen: a mode key
    screen --> main: MAIN SCREEN
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the Play/Record screen: sequence, track, tempo, bar | (home) | the sequence and track | documented |
| S2 | `playing` | the bar counts | PLAY | — | documented |
| S3 | `recording` | the bar counts, metronome | REC+PLAY | notes into the active track | documented |
| S4 | `screen.disk` | the disk menu: save, load, format, system parameters | DISK | files | documented |
| S5 | `screen.program` | programs and sounds | PROGRAM/SOUNDS | assignments, sound editing, sample dump (3.1) | documented |
| S6 | `screen.mixer` | the stereo mix and individual outputs mixer | MIXER/EFFECTS | levels, pan, outputs | documented |
| S7 | `screen.midi` | MIDI settings | MIDI | receive channel, local mode, soft thru, input filter, sustain processing | documented |
| S8 | `screen.song` | Song mode | SONG | the song's steps | documented |
| S9 | `screen.other` | other settings | OTHER | general settings | documented |
| S10 | `screen.seq-edit` | the sequence edit menu | SEQ EDIT | copy, delete, bar edits | documented |
| S11 | `screen.step-edit` | step edit | STEP EDIT | events one by one, SysEx bytes included | documented |
| S12 | `screen.edit-loop` | edit loop | EDIT LOOP | the loop to edit | documented |
| S13 | `screen.transpose` | transpose | TRANSPOSE | transposition | documented |
| S14 | `screen.tempo` | tempo and sync | TEMPO/SYNC | tempo, sync source (MIDI clock, MTC, FSK24, SMPTE) | documented |
| S15 | `screen.timing` | timing correct | TIMING CORRECT | quantise and swing | documented |
| S16 | `screen.simul` | simultaneous sequence | SIMUL SEQ | a second sequence to play | documented |
| S17 | `screen.punch` | auto punch | AUTO PUNCH | punch in and out | documented |
| S18 | `screen.erase` | the Erase screen, when stopped | ERASE | events to erase by region, track and kind | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `main` | auto-loads files from floppy or hard disk ([boot](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#boot-sequence)) | none | documented |
| M2 | `main` | PLAY | `playing` | | MIDI Start, when synced to MIDI clock (inferred) | documented |
| M3 | `playing` | STOP | `main` | | MIDI Stop, when synced (inferred) | documented |
| M4 | `main` | REC+PLAY | `recording` | | none | documented |
| M5 | `recording` | STOP | `main` | | none | documented |
| M6 | any | MAIN SCREEN | `main` | | none | documented |
| M7 | any | DISK | `screen.disk` | | none | documented |
| M8 | any | PROGRAM/SOUNDS | `screen.program` | | none | documented |
| M9 | any | MIXER/EFFECTS | `screen.mixer` | | none | documented |
| M10 | any | MIDI | `screen.midi` | | none | documented |
| M11 | any | SONG | `screen.song` | | none | documented |
| M12 | any | OTHER | `screen.other` | | none | documented |
| M13 | any | SEQ EDIT | `screen.seq-edit` | | none | documented |
| M14 | any | STEP EDIT | `screen.step-edit` | | none | documented |
| M15 | any | EDIT LOOP | `screen.edit-loop` | | none | documented |
| M16 | any | TRANSPOSE | `screen.transpose` | | none | documented |
| M17 | any | TEMPO/SYNC | `screen.tempo` | | none | documented |
| M18 | any | TIMING CORRECT | `screen.timing` | | none | documented |
| M19 | any | SIMUL SEQ | `screen.simul` | | none | documented |
| M20 | any | AUTO PUNCH | `screen.punch` | | none | documented |
| M21 | `screen.disk` | Format Disk option | same | the floppy is formatted | none | documented |
| M22 | `screen.erase` | Delete All, then confirm | same | all 99 sequences are deleted | none | documented |
| M23 | `main` | ERASE | `screen.erase` | while stopped | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a set at power-on | `off` | save one `.APS` and one `.ALL` on a floppy, or `STARTUP.APS` and `STARTUP.ALL` on partition A | documented |
| T2 | Save the system settings | `screen.disk` | option 6, a `.PAR` file | documented |
| T3 | Record a synth's patch into a sequence | `recording` | send the SysEx dump, under 1,000 bytes | documented |
| T4 | Send or receive a sample by MIDI (3.1) | `screen.program` | the sample dump screen | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M21 | everything on the floppy is erased | documented |
| H2 | M22 | every sequence is deleted | documented |
| H3 | M1 | power-on with a disk in the drive loads files over what is in memory | documented |

## Remote navigation

No. MIDI plays the pads and, by the chart, starts, stops and positions the sequencer; no message is documented or reported that presses a
key or reads the screen. The keys reach the CPU from the panel processor over a serial line of its own
([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)), not over MIDI.

## Open questions

| ID | Question |
|---|---|
| Q1 | The numbered sub-screens of each mode |
| Q2 | Whether MIDI Start and Stop act when the sync source is internal |
