# Akai S1000 family: menu map

The S1000's modes, from Akai's version 2.0 notes and the key names in [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), and the
hardware test from the S1100 service manual. No unit was watched. Mode level only: each mode has pages on the soft keys
F1–F8 that are not mapped here.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT PROG, EDIT SAMPLE, EDIT PROG, MIDI, DISK, MASTER TUNE, DRUM | the mode keys; the S1000PB has SELECT SAMPLE in place of EDIT SAMPLE | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)); documented |
| C2 | OPTION | a further mode key on the panel; its use is not described in what was read | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| C3 | F1–F8 | soft keys under the screen; each mode's pages and actions. They double as the letters A to H | none | documented; reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| C4 | 0–9, MARK/#, JUMP/., NAME, ENTER/PLAY, +/<, −/> | number and name entry; ENTER/PLAY plays the sample or program in hand | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| C5 | CURSOR and DATA dials | move the cursor; change the value | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| C6 | Foot switch | play or punch functions, as set up | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |

## Overview

```mermaid
stateDiagram-v2
    off --> mode_select_prog: power
    mode_select_prog --> mode: a mode key
    mode --> mode_select_prog: SELECT PROG
    mode_select_prog --> test_keys: MARK/# + NAME
    test_keys --> test: +/<
    test --> mode_select_prog: F8 restarts
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `mode.select-prog` | the program list, the program in hand at the top | (home) | the current program | documented |
| S2 | `mode.edit-sample` | sampling and sample-editing pages (REC1, REC2, ED1, ED2…; timestretch, resample, merge) | EDIT SAMPLE | recording, trim, loops, level | documented |
| S3 | `mode.edit-prog` | program and keygroup pages | EDIT PROG | keygroups, velocity, filter, envelopes, LFOs, outputs | documented |
| S4 | `mode.midi` | MIDI pages, including the receive monitor (RCVE) | MIDI | channels, monitor channel | documented |
| S5 | `mode.disk` | load, save, delete, format; hard-disk partitions and volumes | DISK | the drive, partition, volume and item | documented |
| S6 | `mode.master-tune` | tuning, soft pedal options (SOFT) | MASTER TUNE | master tune, controller 67 targets | documented |
| S7 | `mode.drum` | drum trigger input settings | DRUM | trigger inputs | documented |
| S8 | `test-keys` | every red LED lit | MARK/#+NAME | nothing | documented (S1100 service manual) |
| S9 | `test.menu` | HARDWARE TEST, soft keys 1 cpu, 2 wav, 3 dac, 4 off, 5 adl, 6 adr, 7 adm, boot | MARK/#+NAME, +/< | nothing | documented (S1100 service manual) |
| S10 | `test.cpu` | CPU MEMORY TEST, a result per bank | MARK/#+NAME, +/<, F1 | nothing | documented (S1100 service manual) |
| S11 | `test.wave` | WAVEFORM MEMORY TEST, four banks, about 35 seconds | MARK/#+NAME, +/<, F2 | nothing | documented (S1100 service manual) |
| S12 | `test.adc-left` | LEFT ADC OFFSET NULL and a reading | MARK/#+NAME, +/<, F5 | nothing; a trimmer inside is adjusted | documented (S1100 service manual) |
| S13 | `test.adc-right` | RIGHT ADC OFFSET NULL and a reading | MARK/#+NAME, +/<, F6 | nothing; a trimmer inside is adjusted | documented (S1100 service manual) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `mode.select-prog` | | none | documented |
| M2 | `mode.*` | SELECT PROG | `mode.select-prog` | | none | documented |
| M3 | `mode.*` | EDIT SAMPLE | `mode.edit-sample` | not on the S1000PB | none | documented |
| M4 | `mode.*` | EDIT PROG | `mode.edit-prog` | | none | documented |
| M5 | `mode.*` | MIDI | `mode.midi` | | none | documented |
| M6 | `mode.*` | DISK | `mode.disk` | | none | documented |
| M7 | `mode.*` | MASTER TUNE | `mode.master-tune` | | none | documented |
| M8 | `mode.*` | DRUM | `mode.drum` | | none | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| M9 | `mode.*` | MARK/#+NAME | `test-keys` | after power-on | none | documented (S1100 service manual) |
| M10 | `test-keys` | +/< | `test.menu` | | none | documented (S1100 service manual) |
| M11 | `test-keys` | −/> | same | sets the default values | none | documented (S1100 service manual) |
| M12 | `test.*` | F1 | `test.cpu` | | none | documented (S1100 service manual) |
| M13 | `test.*` | F2 | `test.wave` | | none | documented (S1100 service manual) |
| M14 | `test.*` | F5 | `test.adc-left` | | none | documented (S1100 service manual) |
| M15 | `test.*` | F6 | `test.adc-right` | | none | documented (S1100 service manual) |
| M16 | `test.*` | F8 | `mode.select-prog` | restarts the sampler (the "boot" soft key) | none | documented (S1100 service manual); where it lands, inferred |
| M17 | `mode.disk` | save, OPERATING SYSTEM | same | writes the OS to the disk; clears memory | none | documented (version 2.0 notes) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Keep a copy of a disk OS | `mode.disk` | choose OPERATING SYSTEM as the type, save, confirm (memory is cleared) | documented (version 2.0 notes) |
| T2 | Load a hard-disk volume by program change | `mode.disk` | give the volume a load number; send that program change | documented (version 2.0 notes) |
| T3 | Watch one MIDI channel | `mode.midi` | RCVE, set CHAN | documented (version 2.0 notes) |
| T4 | Test the wave memory | `test.menu` | F2; wait about 35 seconds | documented (S1100 service manual) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M17 | saving the OS clears everything in memory | documented (version 2.0 notes) |
| K2 | M11 | sets default values; whether it clears programs and samples is not stated | documented (S1100 service manual) |
| K3 | `test.*` | the tests may overwrite memory; leaving is by restart (M16) | inferred |
| K4 | DISK, format and delete | what is on the disk is lost | documented |

## Remote navigation

No. No message is known that presses a key or reads the screen, over MIDI or SCSI (reported: [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) for the family's SysEx set).
SysEx changes programs and samples directly instead, and the screen follows some of those changes.

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages of each mode and their soft keys |
| Q2 | What OPTION does |
| Q3 | Whether the S1000 has the hardware test as the S1100 does |
