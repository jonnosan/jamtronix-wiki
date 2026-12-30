# Akai MPC2000 and MPC2000XL: menu map

For the MPC2000XL OS 1.x, from its operator's manual ([Internet Archive](https://archive.org/details/manual_MPC2000XL_OM_AKAI_EN)); the test mode from the
MPC2000 service manual. No unit was watched. The modes are reached by SHIFT and a number key; their pages and windows are not mapped one by
one. The MPC2000 Classic has the same SHIFT, OPEN WINDOW and number-key modes (its service manual uses SHIFT + MIXER (7)), but its manual
was not read.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 16 pads, PAD BANK A–D (XL), FULL LEVEL, 16 LEVELS, NOTE VARIATION slider and its AFTER key | play sounds | MIDI notes 35–98 | documented |
| C2 | Number keys with SHIFT | open a mode: 1 SONG, 2 MISC, 3 LOAD, 4 SAMPLE, 5 TRIM, 6 PROGRAM, 7 MIXER, 8 OTHER, 9 MIDI/SYNC | none | documented |
| C3 | MAIN SCREEN | back to the main (sequence) screen from any page | none | documented |
| C4 | OPEN WINDOW | open the window of the selected field; again to close | none | documented |
| C5 | F1–F6 | soft keys under the screen | none | documented |
| C6 | PLAY, PLAY START, STOP, REC, OVER DUB, LOCATE | transport | MIDI Start, Stop, Song Position (inferred from the chart) | documented |
| C7 | DATA wheel, cursor keys, ENTER, number keys | values | none | documented |
| C8 | NEXT SEQ, TRACK MUTE (XL) | sequence and mute pages | none | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| C9 | TAP TEMPO / NOTE REPEAT | tempo by tapping; held with a pad, repeats it in time | none | documented (XL manual) |
| C10 | UNDO SEQ, ERASE | undo the last recording or edit; erase notes from a track | none | documented (XL manual) |
| C11 | REC GAIN, MAIN VOLUME knobs | sampling input level; stereo out and phones level | none | documented (XL manual) |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power
    main --> mode: SHIFT and a number
    mode --> main: MAIN SCREEN
    main --> playing: PLAY
    playing --> main: STOP
    main --> recording: REC+PLAY START
    recording --> main: STOP
    mode --> test: OPEN WINDOW, SHIFT+0 from the mixer
    test --> main: MAIN SCREEN
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the main screen: sequence, track, tempo | (home) | sequence, track settings | documented |
| S2 | `playing` | the counter runs | PLAY | — | documented |
| S3 | `recording` | the counter runs, count-in | REC+PLAY START | notes into the track | documented |
| S4 | `mode.song` | Song mode | SHIFT+1 | the song's steps | documented |
| S5 | `mode.misc` | MISC | SHIFT+2 | miscellaneous functions | documented |
| S6 | `mode.load` | LOAD (Disk mode): device, file, partition | SHIFT+3 | what to load; the OS update | documented |
| S7 | `mode.sample` | SAMPLE: input, levels | SHIFT+4 | sampling | documented |
| S8 | `mode.trim` | TRIM: start, end, loop, zones | SHIFT+5 | sound editing, time-stretch (XL) | documented |
| S9 | `mode.program` | PROGRAM: the drum and program assignments | SHIFT+6 | pads, sounds, program parameters | documented |
| S10 | `mode.mixer` | MIXER: level and pan per pad, effects sends | SHIFT+7 | the mix | documented |
| S11 | `mode.other` | OTHER | SHIFT+8 | other settings | documented |
| S12 | `mode.midi-sync` | MIDI/SYNC | SHIFT+9 | channels, sync source | documented |
| S13 | `mode.mixer-window` | the mixer's channel-settings window | SHIFT+7, OPEN WINDOW | the channel's settings | documented (service manual) |
| S14 | `test.flash` | the test mode's flash memory test page | SHIFT+7, OPEN WINDOW, SHIFT+0 | — | documented (service manual) |
| S15 | `test.wave` | wave memory test | SHIFT+7, OPEN WINDOW, SHIFT+0, F1 | F6 GO runs it | documented (service manual) |
| S16 | `test.pad` | pad test: pad number, velocity, pressure | SHIFT+7, OPEN WINDOW, SHIFT+0, F2 | — | documented (service manual) |
| S17 | `test.recout` | individual-output test (IB-M208P) | SHIFT+7, OPEN WINDOW, SHIFT+0, F4 | the DATA wheel switches outputs | documented (service manual) |
| S18 | `test.smpte` | SMPTE test (IB-M20T) | SHIFT+7, OPEN WINDOW, SHIFT+0, F1, F5 | F5 start, F6 stop | documented (service manual) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `main` | the Classic needs its OS disk ([boot](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#boot-sequence)) | none | documented; reported ([dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)) |
| M2 | `main` | PLAY | `playing` | | MIDI Start, when synced (inferred) | documented |
| M3 | `playing` | STOP | `main` | | MIDI Stop, when synced (inferred) | documented |
| M4 | `main` | REC+PLAY START | `recording` | | none | documented |
| M5 | `recording` | STOP | `main` | | none | documented |
| M6 | any | MAIN SCREEN | `main` | | none | documented |
| M7 | any | SHIFT+1 | `mode.song` | | none | documented |
| M8 | any | SHIFT+2 | `mode.misc` | | none | documented |
| M9 | any | SHIFT+3 | `mode.load` | | none | documented |
| M10 | any | SHIFT+4 | `mode.sample` | | none | documented |
| M11 | any | SHIFT+5 | `mode.trim` | | none | documented |
| M12 | any | SHIFT+6 | `mode.program` | | none | documented |
| M13 | any | SHIFT+7 | `mode.mixer` | | none | documented |
| M14 | any | SHIFT+8 | `mode.other` | | none | documented |
| M15 | any | SHIFT+9 | `mode.midi-sync` | | none | documented |
| M16 | `mode.mixer` | OPEN WINDOW | `mode.mixer-window` | | none | documented (service manual) |
| M17 | `mode.mixer-window` | SHIFT+0 | `test.flash` | | none | documented (service manual) |
| M18 | `test.flash`, `test.wave` | F1 | `test.wave` | | none | documented (service manual) |
| M19 | `test.flash`, `test.wave` | F2 | `test.pad` | | none | documented (service manual) |
| M20 | `test.flash`, `test.wave` | F3 | `test.flash` | | none | documented (service manual) |
| M21 | `test.flash`, `test.wave` | F4 | `test.recout` | | none | documented (service manual) |
| M22 | `test.wave` | F5 | `test.smpte` | | none | documented (service manual) |
| M23 | `test.wave` | F6 | same | runs the wave memory test | none | documented (service manual) |
| M24 | `test.flash` | F6 | same | runs the flash memory test | none | documented (service manual) |
| M25 | `test.*` | MAIN SCREEN | `main` | | none | documented (service manual) |
| M26 | `mode.load` | choose `MPC2KXL.EXE` or `.SYS`, DO IT, DO IT | same | writes the OS to flash, then asks for a restart (XL) | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Update the XL's OS | `mode.load` | M26, then switch off and on | documented |
| T2 | Check the pads | `test.pad` | hit each pad; its number, velocity and pressure show | documented (service manual) |
| T3 | Check the individual outputs | `test.recout` | turn the DATA wheel | documented (service manual) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M23 | all sample memory is erased | documented (service manual) |
| H2 | M24 | all sounds in the flash board are erased | documented (service manual) |
| H3 | M26 | the flash is rewritten; don't switch off during it (inferred) | documented; inferred |

## Remote navigation

No. MIDI plays the pads and, by the chart, starts, stops and positions the sequencer; no message presses a key or reads the screen. The
panel's events reach the CPU on a serial line of their own, not on MIDI ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages of each mode, and what SHIFT+0 does elsewhere |
| Q2 | From the pad, output and SMPTE tests the other tests can't be reached directly; the service manual says to leave by MAIN SCREEN and enter again. Which moves are blocked exactly |
| Q3 | Whether the test mode is the same on the XL and the Classic in every OS version |
