# Yamaha TX16W: menu map

For Yamaha's OS as the owner's manual describes it (the version is not named there). Complete at the level of modes and their job menus;
the fields inside each job are not listed. Typhoon has a different interface that is not mapped here. No unit was watched.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PERFORM SELECT, SYSTEM SETUP, PERFORM EDIT, VOICE EDIT, FILTER EDIT, WAVE EDIT, SAMPLE, UTILITY | choose a mode; pressed again, show the rest of its job menu | panel-switch SysEx, format unpublished | documented |
| C2 | Numeric keys 0–9 | choose a job in the menu shown; type numbers and, four letters to a key, names | panel-switch SysEx, format unpublished | documented |
| C3 | ENTER | with a played key, jump to that key's slot in voice and filter edit; with 1–4, the voice jobs e1–e4 | the same | documented |
| C4 | Cursor keys, +1/-1 | move the cursor; change a value or the performance number | the same | documented |
| C5 | YES, NO | confirm or refuse; NO held aborts a setup load | the same | documented |
| C6 | GAIN | sampling input level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> ready: power, system disk in
    ready --> perform: PERFORM SELECT
    ready --> utility: UTILITY
    perform --> setup: SYSTEM SETUP
    perform --> perfedit: PERFORM EDIT
    perform --> voice: VOICE EDIT
    perform --> filter: FILTER EDIT
    perform --> wave: WAVE EDIT
    perform --> sample: SAMPLE
    perform --> utility: UTILITY
    utility --> perform: PERFORM SELECT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `ready` | "READY !!! Hit function key" | (home) | nothing | documented |
| S2 | `perform` | the performance number and name | PERFORM SELECT | the performance, by number or +1/-1 | documented |
| S3 | `setup.menu` | System Setup's 7 jobs | SYSTEM SETUP | the job | documented |
| S4 | `setup.job` | one job: volume, tune, MIDI switches, controller numbers, program-change table, device number, protect | SYSTEM SETUP, 1 to 7 | that job's settings | documented |
| S5 | `perfedit.menu` | Performance Edit's 9 jobs | PERFORM EDIT | the job | documented |
| S6 | `perfedit.job` | one job: voice assign, receive channel, output, volume, detune, LFO, note shift, external trigger, name | PERFORM EDIT, 1 to 9 | that job's settings | documented |
| S7 | `voice.menu` | Voice Edit's 13 jobs, 1–9 and e1–e4 | VOICE EDIT | the job | documented |
| S8 | `voice.job` | one job: split, wave, filter, pitch, velocity, amplitude EG, pitch EG, LFO, amplitude and pitch modulation, bias, bend, name | VOICE EDIT, 1 to 9 | that job's settings, per slot | documented |
| S9 | `filter.menu` | Filter Edit's 7 jobs | FILTER EDIT | the job | documented |
| S10 | `filter.job` | one job: table, EG, LFO, key scaling, LFO and bias sensitivity, name | FILTER EDIT, 1 to 7 | that job's settings | documented |
| S11 | `wave.menu` | Wave Edit's 7 jobs | WAVE EDIT | the job | documented |
| S12 | `wave.job` | one job: load to buffer, trim, loop, loop cross-fade, reverse, mix, name | WAVE EDIT, 1 to 7 | that job's settings | documented |
| S13 | `sample.menu` | Sample's 3 jobs | SAMPLE | the job | documented |
| S14 | `sample.job` | frequency and length, level, record | SAMPLE, 1 to 3 | that job's settings | documented |
| S15 | `utility.menu` | Utility's 7 jobs | UTILITY | the job | documented |
| S16 | `utility.store` | edit buffer to internal memory | UTILITY, 1 | type, source, destination | documented |
| S17 | `utility.load` | disk to memory | UTILITY, 2 | type, file, destination | documented |
| S18 | `utility.save` | memory to disk | UTILITY, 3 | type, source, file | documented |
| S19 | `utility.format` | format a disk | UTILITY, 4 | nothing | documented |
| S20 | `utility.init` | initialise an edit buffer, internal or disk memory | UTILITY, 5 | which memory and number | documented |
| S21 | `utility.copy` | copy a disk to another | UTILITY, 6 | the data types | documented |
| S22 | `utility.dump` | send bulk data over MIDI | UTILITY, 7 | type and number | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `ready` | the system disk is in; the OS and filter tables load from it | none | documented |
| M2 | any | PERFORM SELECT | `perform` | | unknown | documented |
| M3 | any | SYSTEM SETUP | `setup.menu` | | unknown | documented |
| M4 | any | PERFORM EDIT | `perfedit.menu` | | unknown | documented |
| M5 | any | VOICE EDIT | `voice.menu` | | unknown | documented |
| M6 | any | FILTER EDIT | `filter.menu` | | unknown | documented |
| M7 | any | WAVE EDIT | `wave.menu` | | unknown | documented |
| M8 | any | SAMPLE | `sample.menu` | | unknown | documented |
| M9 | any | UTILITY | `utility.menu` | | unknown | documented |
| M10 | `setup.menu` | 1 to 7 | `setup.job` | | unknown | documented |
| M11 | `perfedit.menu` | 1 to 9 | `perfedit.job` | | unknown | documented |
| M12 | `voice.menu` | 1 to 9 | `voice.job` | | unknown | documented |
| M25 | `voice.menu` | ENTER+1 to 4 | `voice.job` | jobs e1 to e4 | unknown | documented |
| M13 | `filter.menu` | 1 to 7 | `filter.job` | | unknown | documented |
| M14 | `wave.menu` | 1 to 7 | `wave.job` | | unknown | documented |
| M15 | `sample.menu` | 1 to 3 | `sample.job` | | unknown | documented |
| M16 | `utility.menu` | 1 | `utility.store` | | unknown | documented |
| M17 | `utility.menu` | 2 | `utility.load` | | unknown | documented |
| M18 | `utility.menu` | 3 | `utility.save` | | unknown | documented |
| M19 | `utility.menu` | 4 | `utility.format` | | unknown | documented |
| M20 | `utility.menu` | 5 | `utility.init` | | unknown | documented |
| M21 | `utility.menu` | 6 | `utility.copy` | | unknown | documented |
| M22 | `utility.menu` | 7 | `utility.dump` | | unknown | documented |
| M23 | `utility.load` | cursor to Go, YES, YES | same | loads; "END" blinks when done | unknown | documented |
| M24 | `utility.format` | cursor to Go, YES, YES | same | formats the disk | unknown | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a whole disk | `utility.load` | type setup, YES twice; insert the other disks it asks for | documented |
| T2 | Keep an edit | `utility.store` | memory protect off first (`setup.job`, job 7); then save to disk, as memory is lost at power-off | documented |
| T3 | Send a wave to a computer | `utility.dump` | type wave; it goes as a Sample Dump Standard dump | documented |
| T4 | Make a copy of the system disk | `utility.format` | format a new disk, then copy with `utility.copy` | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M24 | the disk in the drive is erased | documented |
| K2 | `utility.init` | the chosen memory is cleared, including on disk | documented |
| K3 | `utility.load` with type setup | can replace everything in memory | documented |
| K4 | power-off | all memory is lost; there is no battery-backed store | documented |

## Remote navigation

Not with anything published. The manual says panel switches can be sent as SysEx, but the format was never released; Typhoon has no SysEx
apart from sample dumps. Nothing reads the display back.

## Open questions

| ID | Question |
|---|---|
| Q1 | The fields of every job page |
| Q2 | A map of Typhoon's own menus |
| Q3 | The panel-switch SysEx format, which would make the remote column usable |
