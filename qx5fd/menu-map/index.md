# Yamaha QX5FD: menu map

For the only version known (chart 1.0, 1988). The Load/Save, Setup, MIDI 1, MIDI 2 and monitor pages come from the
QX5FD owner's manual pages 50–84 ([polynominal](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf));
the job table, the main modes and the edit jobs from the [QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf),
whose panel the QX5FD keeps (the QX5FD tutorial uses the same keys for Exchange, Copy, Shift and Transpose). Complete at
the level of job groups and jobs; the event-edit and step-record screens are summarised. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | TEMPO | tempo display; SHIFT + TEMPO event edit; TEMPO x2 Setup | none | documented |
| C2 | MEASURE | move through measures; SHIFT + MEASURE measure edit; MEASURE x2 MIDI monitor | Song Position, with REMOTE IN on | documented |
| C3 | TRACK | tracks on and off with F1–F4 (tracks 5–8 with SHIFT); SHIFT + TRACK track edit; TRACK x2 MIDI 1 | none | documented |
| C4 | CLOCK | clock source (internal, MIDI, tape); SHIFT + CLOCK Load/Save; CLOCK x2 MIDI 2 | none | documented; SHIFT + CLOCK for Load/Save from the QX5's job table (inferred for the QX5FD) |
| C5 | DISPLAY | one page per mode with help, or all four in one; SHIFT + DISPLAY turns the click on or off | none | documented |
| C6 | AUTO LOCATE | locate on or off (LED); SHIFT + AUTO LOCATE is RESET: stops, aborts, leaves a job group, or returns to the top of the song | none | documented |
| C7 | RECORD | record ready; SHIFT + RECORD steps the record mode (real time, punch in, step) | none | documented |
| C8 | STOP/CONTINUE | stop; again to continue | MIDI Stop, Continue | documented |
| C9 | START | play or record from the top (or the locate point); executes a job, twice when asked to confirm | MIDI Start | documented |
| C10 | F1 (JOB), F2 (CURSOR), F3, F4 | next job, cursor, value down and up; SHIFT reverses JOB and CURSOR | none | documented |
| C11 | Dial | values and tempo | none | documented |
| C12 | Footswitch | Start, Start/Stop or Continue/Stop (Setup job 5) | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    main --> setup: TEMPO x2
    main --> monitor: MEASURE x2
    main --> midi1: TRACK x2
    main --> midi2: CLOCK x2
    main --> event_edit: SHIFT+TEMPO
    main --> meas_edit: SHIFT+MEASURE
    main --> track_edit: SHIFT+TRACK
    main --> loadsave: SHIFT+CLOCK
    main --> record: RECORD
    record --> main: STOP
    setup --> main: SHIFT+AUTO LOCATE
    loadsave --> main: SHIFT+AUTO LOCATE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main.tempo` | `T=120` and the tempo memories | (home) | tempo, relative tempo | documented; that it is the start page inferred |
| S2 | `main.measure` | `MEASURE=0001-01`, the measure memories | MEASURE | position, punch points (SHIFT + F1–F4) | documented |
| S3 | `main.track` | `PLAY TR=` with a mark for each track | TRACK | tracks on and off | documented |
| S4 | `main.clock` | `CLOCK IN=` | CLOCK | INT, MIDI or TAPE; SHIFT: clock out | documented |
| S5 | `record` | `REALTIME`, `PUNCH IN` or step page, free blocks, tempo, measure | RECORD | record mode | documented |
| S6 | `event-edit` | events of track 1, search or change | SHIFT+TEMPO | | documented (QX5 manual) |
| S7 | `meas-edit.copy` | `1>COPY` | SHIFT+MEASURE | measure range | documented (QX5 manual) |
| S8 | `meas-edit.delete` | `2>DELETE` | SHIFT+MEASURE, JOB | | documented (QX5 manual) |
| S9 | `meas-edit.remove` | `3>REMOVE` | SHIFT+MEASURE, JOB x2 | event type | documented (QX5 manual) |
| S10 | `meas-edit.shift` | `4>SHIFT` | SHIFT+MEASURE, JOB x3 | channel from, to | documented |
| S11 | `meas-edit.quantize` | `5>QUANTIZE` | SHIFT+MEASURE, JOB x4 | | documented (QX5 manual) |
| S12 | `meas-edit.transpose` | `6>TRANSPOSE` | SHIFT+MEASURE, JOB x5 | semitones | documented |
| S13 | `meas-edit.velocity` | `7>VELOCITY` | SHIFT+MEASURE, JOB x6 | | documented (QX5 manual) |
| S14 | `meas-edit.gate-time` | `8>GATE TIME` | SHIFT+MEASURE, JOB x7 | 10–300 % | documented (QX5 manual) |
| S15 | `meas-edit.crescendo` | `9>CRESCENDO` | SHIFT+MEASURE, JOB x8 | | documented (QX5 manual) |
| S16 | `meas-edit.create` | `10>CREATE` | SHIFT+MEASURE, JOB x9 | | documented (QX5 manual) |
| S17 | `track-edit.exchange` | `1> EXCHANGE`, free blocks, two tracks with their sizes | SHIFT+TRACK | | documented |
| S18 | `track-edit.copy` | `2> COPY` | SHIFT+TRACK, JOB | | documented |
| S19 | `track-edit.tr-down` | `3>TR.DOWN` | SHIFT+TRACK, JOB x2 | mixes two tracks | documented (QX5 manual) |
| S20 | `track-edit.clear` | `4>CLEAR` | SHIFT+TRACK, JOB x3 | | documented (QX5 manual) |
| S21 | `track-edit.cut` | `5>CUT` | SHIFT+TRACK, JOB x4 | | documented (QX5 manual) |
| S22 | `track-edit.insert` | `6>INSERT` | SHIFT+TRACK, JOB x5 | | documented (QX5 manual) |
| S23 | `track-edit.extract` | `7>EXTRACT` | SHIFT+TRACK, JOB x6 | channel or event type | documented (QX5 manual) |
| S24 | `track-edit.clock-move` | `8>CLOCK MOV` | SHIFT+TRACK, JOB x7 | up to 999 clocks | documented (QX5 manual) |
| S25 | `track-edit.thin-out` | `9>THIN OUT` | SHIFT+TRACK, JOB x8 | | documented (QX5 manual) |
| S26 | `track-edit.shift` | `10>SHIFT` | SHIFT+TRACK, JOB x9 | | documented (QX5 manual) |
| S27 | `loadsave.load` | `1> LOAD`, file number, name, size | SHIFT+CLOCK | file 1–99; ALL, SETUP, FLOATING or a range | documented |
| S28 | `loadsave.save` | `2> SAVE` | SHIFT+CLOCK, JOB | file, name, range | documented |
| S29 | `loadsave.rename` | `3> RENAME` | SHIFT+CLOCK, JOB x2 | name | documented |
| S30 | `loadsave.kill` | `4> KILL` | SHIFT+CLOCK, JOB x3 | file | documented |
| S31 | `loadsave.status` | `5> STATUS`, files, used and free KB | SHIFT+CLOCK, JOB x4 | | documented |
| S32 | `loadsave.copy` | `6> COPY`, `Clear memory ?` | SHIFT+CLOCK, JOB x5 | | documented |
| S33 | `loadsave.format` | `7> FORMAT`, `Mount disk ?` | SHIFT+CLOCK, JOB x6 | | documented |
| S34 | `loadsave.midi-transmit` | `8>MIDI TRANSMIT`, channel, range, size | SHIFT+CLOCK, JOB x7 | channel 1–16, range | documented |
| S35 | `loadsave.midi-receive` | `9>MIDI RECEIVE`, channel, range | SHIFT+CLOCK, JOB x8 | channel 1–16; ALL, FLOATING or a range | documented |
| S36 | `setup.beat-measure` | `1>BEAT/MEASURE` | TEMPO x2 | time signature | documented |
| S37 | `setup.click` | `2>CLICK` | TEMPO x2, JOB | MANUAL, RECORD, REC/PLAY | documented |
| S38 | `setup.repeat` | `3>REPEAT` | TEMPO x2, JOB x2 | off, on | documented |
| S39 | `setup.edit-confirm` | `4> EDIT CONFIRM` | TEMPO x2, JOB x3 | off, on | documented |
| S40 | `setup.foot-switch` | `5>FOOT SWITCH` | TEMPO x2, JOB x4 | Start, Start/Stop, Continue/Stop | documented |
| S41 | `setup.locate-delay` | `6>LOCATE DELAY` | TEMPO x2, JOB x5 | 100–390 ms | documented |
| S42 | `setup.track-label` | `7>TRACK LABEL` | TEMPO x2, JOB x6 | A–Z per track | documented |
| S43 | `monitor.input` | `1>INPUT MONITOR`, channel numbers as they arrive | MEASURE x2 | | documented |
| S44 | `monitor.output` | output monitor | MEASURE x2, JOB | | documented |
| S45 | `midi1.input-assign` | `1>INPUT ASSIGN`, sixteen places | TRACK x2 | each channel off or to 1–16 | documented |
| S46 | `midi1.output-assign` | `2>OUTPUT ASSIGN` | TRACK x2, JOB | each channel off or to 1–16 | documented |
| S47 | `midi1.velocity` | `3>VELOCITY` | TRACK x2, JOB x2 | off, on | documented |
| S48 | `midi1.aftertouch` | `4>AFTERTOUCH` | TRACK x2, JOB x3 | off, on | documented |
| S49 | `midi1.pitch-bend` | `5>PITCH BEND` | TRACK x2, JOB x4 | off, on | documented |
| S50 | `midi1.control-change` | `6>CONTROL CHNG` | TRACK x2, JOB x5 | off, on | documented |
| S51 | `midi1.sys-exclusive` | `7>SYS. EXCLUSIVE` | TRACK x2, JOB x6 | off, on | documented |
| S52 | `midi2.remote-in` | `1>REMOTE IN` | CLOCK x2 | off, on | documented |
| S53 | `midi2.remote-out` | `2>REMOTE OUT` | CLOCK x2, JOB | off, on | documented |
| S54 | `midi2.echo` | `3>ECHO` | CLOCK x2, JOB x2 | OFF, DIRECT, REC MONITOR | documented |
| S55 | `midi2.device-number` | `4>DEVICE NUMBER` | CLOCK x2, JOB x3 | OFF, 1–16 | documented |
| S56 | `bulk` | `* TRANSMIT *` or `* RECEIVE *` with track and size | unknown | | documented: shown when a dump is asked for or arrives outside Load/Save |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main.tempo` | settings at their defaults | none | documented; the page inferred |
| M2 | `main.*` | TEMPO | `main.tempo` | | none | documented |
| M3 | `main.*` | MEASURE | `main.measure` | | none | documented |
| M4 | `main.*` | TRACK | `main.track` | | none | documented |
| M5 | `main.*` | CLOCK | `main.clock` | | none | documented |
| M6 | `main.*` | RECORD | `record` | track 1 on | none | documented |
| M7 | `record` | START | same | records after an eight-beat count-in (none in punch in) | none | documented |
| M8 | `record` | STOP/CONTINUE | `main.*` | | MIDI Stop, with REMOTE IN | documented |
| M9 | `main.*` | SHIFT+TEMPO | `event-edit` | | none | documented (QX5 manual) |
| M10 | `main.*` | SHIFT+MEASURE | `meas-edit.copy` | | none | documented |
| M11 | `main.*` | SHIFT+TRACK | `track-edit.exchange` | | none | documented |
| M12 | `main.*` | SHIFT+CLOCK | `loadsave.load` | the unit reads the disk first | none | inferred (from the QX5's job table) |
| M13 | `main.*` | TEMPO x2 | `setup.beat-measure` | | none | documented |
| M14 | `main.*` | MEASURE x2 | `monitor.input` | | none | documented |
| M15 | `main.*` | TRACK x2 | `midi1.input-assign` | | none | documented |
| M16 | `main.*` | CLOCK x2 | `midi2.remote-in` | | none | documented |
| M17 | `meas-edit.*`, `track-edit.*`, `loadsave.*`, `setup.*`, `monitor.*`, `midi1.*`, `midi2.*` | JOB | next | | none | documented; whether it wraps not stated |
| M18 | `meas-edit.*`, `track-edit.*`, `loadsave.*`, `setup.*`, `monitor.*`, `midi1.*`, `midi2.*` | SHIFT+JOB | prev | | none | documented |
| M19 | `meas-edit.*`, `track-edit.*`, `loadsave.*` | START | same | asks `Are you sure ?`; START again executes, STOP/CONTINUE aborts | none | documented |
| M20 | `event-edit`, `meas-edit.*`, `track-edit.*`, `loadsave.*`, `setup.*`, `monitor.*`, `midi1.*`, `midi2.*` | SHIFT+AUTO LOCATE | `main.*` | | none | documented |
| M21 | `main.*` | a dump request or bulk data arrives | `bulk` | not playing, recording or editing; device number matches | `F0 43 2n 0A F7`, or bulk data | documented |
| M22 | `bulk` | wait | back | `Completed` for a second | none | documented |
| M23 | `bulk` | SHIFT+AUTO LOCATE | back | `Aborted` | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything to a computer | `midi2.device-number` | set a number; send `F0 43 2n 0A F7` and record the reply | documented |
| T2 | Save a song to disk | `loadsave.save` | pick a new file, name it, START twice | documented |
| T3 | Bring back your usual settings | `loadsave.load` | choose a file saved with them, SETUP, START twice | documented |
| T4 | Edit a track | `track-edit.exchange` | exchange it into track 1; all recording and measure editing is on track 1 | documented |
| T5 | Sync to tape | `main.clock` | TAPE; FSK on TAPE IN and OUT | documented |
| T6 | Use a Gotek instead of the drive | — | FlashFloppy, Shugart jumper S0, HFE images ([FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd)) | reported |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `loadsave.load` with ALL | erases all tracks and macros and loads the file; tracks the file lacks are left empty | documented |
| K2 | `loadsave.copy` | clears all tracks and macros to make room for the disk copy | documented |
| K3 | `loadsave.format` | erases the disk | documented |
| K4 | `loadsave.kill` | deletes a file for good | documented |
| K5 | `track-edit.clear` | clears a track; on the QX5 with no confirmation | reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/yamaha-qx5-sequencer/1454), a QX5 review) |
| K6 | `record` | real-time recording replaces track 1 | documented |
| K7 | M21 | received bulk data overwrites each track and macro it carries | documented |
| K8 | M1 | every setting returns to its default | documented |

## Remote navigation

No. MIDI can start, stop and continue playback and set the song position (with REMOTE IN on), and SysEx can fetch
or replace the sequence memory, but no message presses a key, chooses a job or reads the display. A script can tell
from the dump reply that the unit is in a main mode and not playing, since dumps are ignored otherwise.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which main page shows first after power-on |
| Q2 | Whether JOB wraps from the last job to the first |
| Q3 | The QX5FD's edit job lists: taken from the QX5 manual, since the public QX5FD scan starts at page 50 |
| Q4 | Any hidden test or service page |
