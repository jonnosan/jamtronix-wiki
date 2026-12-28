# Oberheim DSX: menu map

For software 2.00 to 3.04, from Oberheim's DSX service manual ([Electrongate](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf)),
the ECOs and the Revision 3.01 software operation guide ([Electrongate](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf));
button names from the [switch-board schematic](https://www.electrongate.com/obfiles/dsx_sch5.png). Pages only: the owner's
manual was not read, so the SEQUENCE and SELECT MODE pages before 3.01 and the order of some pages are inferred. Nothing
was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 0–9 | sequence, track, merge or test numbers; options on SELECT OPTIONS; 3 + 5 + 7 shows the version | none | documented |
| C2 | SEQUENCE | steps the sequence pages: sequence, record track, voices or external CVs, play tracks | none | documented; the order inferred |
| C3 | SELECT MODE | the select-mode pages; the third press is SELECT OPTIONS (3.01 on) | none | documented |
| C4 | EDIT MODE | then a number: edit modes, among them 4 (with ERASE) and 5 to 8 | none | documented |
| C5 | MERGE | merge mode, playing a list of sequences | none | documented |
| C6 | PLAY, STOP/CONT, RECORD | transport; RECORD while playing punches in (3.01 on) | clock in starts and stops it with remote start on | documented |
| C7 | LOOP, STEP, REWIND, FFWD, REPLACE, ERASE, TRANSPOSE | sequencer functions; STEP also picks inverted tape reading in cassette mode (2.22 on) | none | documented; most of them not described in the pages read |
| C8 | DISPLAY | notes left in memory when stopped (3.01 on); the choices on multiple-choice pages | none | documented |
| C9 | SPEED up, SPEED down | tempo; on SELECT OPTIONS both together set the sync offset | none | documented |
| C10 | CASSETTE, MEM PROTECT, SPEAKER (rear) | cassette mode; memory protect; metronome speaker | none | documented |
| C11 | Display, 16 characters | messages and values | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> stop: power-on
    stop --> play: PLAY
    play --> stop: STOP/CONT
    play --> record: RECORD
    stop --> seq: SEQUENCE
    stop --> select: SELECT MODE
    stop --> edit: EDIT MODE
    stop --> merge: MERGE
    stop --> cassette: CASSETTE=ON
    cassette --> test: diagnostic tape loaded, CASSETTE=OFF
    stop --> version: 3+5+7
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stop` | `* OBERHEIM DSX *` (`! OBERHEIM DSX !` without a synth, 3.01 on) | (home) | DISPLAY shows notes left (3.01 on) | documented |
| S2 | `play` | the playing sequence on the 0–9 LEDs | PLAY | a number cues the next sequence; PLAY then starts it at once | documented |
| S3 | `record` | recording on the selected track | PLAY, RECORD | from stop, record-ready and a count-down come first unless turned off; the panel steps for that not in the pages read | documented |
| S4 | `seq.sequence` | SELECT SEQUENCE | SEQUENCE | sequence 0–9 | documented |
| S5 | `seq.record-track` | SELECT RECORD TRACK | SEQUENCE x2 | track 0–9 | documented; the order inferred |
| S6 | `seq.voices` | SELECT VOICES or SELECT EXT CVS | SEQUENCE x3 | the synth voices or CVs the track plays; skipped with no record track (2.22 on) | documented; the order inferred |
| S7 | `seq.play-tracks` | SELECT PLAY TRKS; the playing tracks on the LEDs | SEQUENCE x4 | tracks on or off; PLAY starts from here (3.01 on) | documented; the order inferred |
| S8 | `select.page1` | the first select-mode page | SELECT MODE | not stated in the pages read | inferred |
| S9 | `select.page2` | the second select-mode page | SELECT MODE x2 | not stated in the pages read | inferred |
| S10 | `select.options` | SELECT OPTIONS (3.01 on) | SELECT MODE x3 | 0 CV outputs in stop; 1 count-down; 2 click in play; 3 external clock; 4 sync to tape; 5 fast track select; 6 fast transpose; 7 program changes; 8 remote start; 9 punch footswitch; SPEED + SPEED sync offset 0–9/384; EDIT MODE the CVs sent to the OB-8's MIDI | documented |
| S11 | `select.cvs-to-midi` | CVS TO OB-8 MIDI | SELECT MODE x3, EDIT MODE | CVs 1–8 echoed to MIDI | documented |
| S12 | `edit.mode` | waiting for an edit-mode number | EDIT MODE | | inferred |
| S13 | `edit.erase-all` | edit mode 4, waiting for ERASE | EDIT MODE, 4 | ERASE resets all memory | documented |
| S14 | `edit.copy-track` | COPY A TRACK, then COPY FROM TRK, TO SEQ, TRACK prompts (3.01 on) | EDIT MODE, 5 | source track, destination sequence and track; a synth key held transposes | documented |
| S15 | `edit.append-track` | APPEND A TRACK and the same prompts (3.01 on) | EDIT MODE, 6 | | documented |
| S16 | `edit.copy-sequence` | COPY A SEQUENCE, COPY SEQ n TO (3.01 on) | EDIT MODE, 7 | destination sequence | documented |
| S17 | `edit.copy-merge` | COPY A MERGE, COPY MERGE n TO (3.01 on) | EDIT MODE, 8 | destination merge | documented |
| S18 | `merge` | merge mode | MERGE | merge 0–9; while playing, a number cues the next merge (3.01 on) | documented |
| S19 | `cassette` | CASSETTE MODE; START DATA TAPE, PLAYING DATA, DATA COMPLETED or ERROR IN DATA | CASSETTE=ON | RECORD saves, PLAY loads, CHECK verifies; a number (or MERGE and a number) before PLAY loads one sequence or merge (3.01 on); STEP inverts the input (2.22 on) | documented |
| S20 | `version` | `DSX n.nn (C)yyyy` while held | 3+5+7 | | documented |
| S21 | `test.menu` | DSX TEST PROGRAM | unknown | buttons light when pressed | documented |
| S22 | `test.ram` | each RAM chip, then 3000 or 6000 NOTES O.K., or ERROR MEMORY and a chip number | unknown | | documented |
| S23 | `test.interrupt` | INTERRUPT TEST, then INTERRUPT CHECKED or INTERRUPT ERROR | unknown | | documented |
| S24 | `test.interface` | INTERFACE TEST, or CONNECT SYNTH | unknown | | documented |
| S25 | `test.leds` | ALL LEDS ARE ON | unknown | | documented |
| S26 | `test.display` | A/N DISPLAY TEST, then a moving character set | unknown | | documented |
| S27 | `test.dac` | DAC TEST n VOLTS | unknown | SPEED up and down, 0–9 V | documented |
| S28 | `test.metronome` | METRONOME TEST, a click about every 0.3 s | unknown | | documented |
| S29 | `test.keyboard` | the lowest key held on an external keyboard | unknown | | documented |

The test states are reached by loading Oberheim's diagnostic cassette in `cassette` and switching CASSETTE off; they have no path from home without that tape.

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `stop` | | none | documented |
| M2 | `stop`, `seq.play-tracks` | PLAY | `play` | | clock in, with remote start on | documented |
| M3 | `play`, `record` | STOP/CONT | `stop` | recording punches out | clock stopping, with remote start on | documented |
| M4 | `play` | RECORD | `record` | a record track chosen, memory protect off (3.01 on) | none | documented |
| M5 | `record` | RECORD | `play` | punches out | none | documented |
| M6 | `stop`, `play` | SEQUENCE | `seq.sequence` | | none | documented |
| M7 | `seq.*` | SEQUENCE | next, wraps | | none | inferred |
| M8 | `stop` | SELECT MODE | `select.page1` | | none | documented |
| M9 | `select.*` | SELECT MODE | next | | none | documented |
| M10 | `select.options` | EDIT MODE | `select.cvs-to-midi` | | none | documented |
| M11 | `stop` | EDIT MODE | `edit.mode` | MERGE off | none | documented |
| M12 | `edit.mode` | 4 | `edit.erase-all` | | none | documented |
| M13 | `edit.erase-all` | ERASE | `stop` | all memory erased | none | documented |
| M14 | `edit.mode` | 5 | `edit.copy-track` | 3.01 on | none | documented |
| M15 | `edit.mode` | 6 | `edit.append-track` | 3.01 on | none | documented |
| M16 | `edit.mode` | 7 | `edit.copy-sequence` | 3.01 on | none | documented |
| M17 | `edit.mode` | 8 | `edit.copy-merge` | 3.01 on | none | documented |
| M18 | `edit.*` | STOP/CONT | `stop` | aborts a copy | none | documented |
| M19 | `edit.copy-track`, `edit.append-track`, `edit.copy-sequence`, `edit.copy-merge` | last number | `stop` | the copy is done | none | inferred |
| M20 | `stop` | MERGE | `merge` | | none | documented |
| M21 | `merge` | MERGE | `stop` | | none | inferred |
| M22 | `stop` | CASSETTE=ON | `cassette` | | none | documented |
| M23 | `cassette` | CASSETTE=OFF | `stop` | | none | documented |
| M24 | `cassette` | CASSETTE=OFF | `test.menu` | after DATA COMPLETED from the diagnostic tape | none | documented |
| M25 | `stop` | 3+5+7 | `version` | held | none | documented |
| M26 | `version` | release 3, 5 and 7 | `stop` | | none | inferred |
| M27 | `test.menu` | 0 | `test.ram` | | none | documented |
| M28 | `test.menu` | 1 | `test.interrupt` | | none | documented |
| M29 | `test.menu` | 2 | `test.interface` | | none | documented |
| M30 | `test.menu` | 3 | `test.leds` | | none | documented |
| M31 | `test.menu` | 4 | `test.display` | | none | documented |
| M32 | `test.menu` | 5 | `test.dac` | | none | documented |
| M33 | `test.menu` | 6 | `test.metronome` | | none | documented |
| M34 | `test.menu` | 7 | `test.keyboard` | | none | documented |
| M35 | `test.*` | STOP/CONT | `test.menu` | | none | documented; the state after it inferred |
| M36 | `seq.*`, `select.*`, `merge` | STOP/CONT | `stop` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Find the software version | `version` | read the display | documented |
| T2 | Back up memory | `cassette` | RECORD with the recorder recording | documented |
| T3 | Clear memory after new EPROMs | `edit.erase-all` | ERASE, then reload the tape | documented |
| T4 | Send CV tracks to MIDI through an OB-8 | `select.cvs-to-midi` | choose CVs 1–8 | documented |
| T5 | Test a unit | `test.menu` | load the diagnostic cassette first | documented |
| T6 | Calibrate the CV outputs | `test.dac` | offset trimmer T1 at 0 V, volts-per-octave T2 at 5 V | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M14 | erases all sequences and merges | documented |
| K2 | `cassette` | a full load replaces memory; a single-sequence load erases that sequence even if the load fails | documented |
| K3 | `edit.copy-track`, `edit.copy-sequence`, `edit.copy-merge` | the destination is overwritten | documented |
| K4 | `test.*` | the RAM test and loading the test program may overwrite user memory; not stated | inferred |

## Remote navigation

No. The DSX has no MIDI; the computer interface is driven by the synth's program, not by panel actions. With
remote start on, a clock at the clock input starts and stops it, and the cassette input can load data from a
computer (as [DSX Hack](https://defectiverecords.com/?p=1847) does, reported), but nothing presses a key or reads the
display. A script can't drive it, so there are no traps to list.

## Open questions

| ID | Question |
|---|---|
| Q1 | The owner's manual's pages: SELECT MODE pages 1 and 2, edit modes 1–3 and 9, and what LOOP, STEP, REWIND, FFWD and REPLACE do |
| Q2 | The order of the SEQUENCE pages, and how each page is left (the moves tagged inferred) |
| Q3 | Whether the test program can be left without a power cycle, and whether it keeps user memory |
