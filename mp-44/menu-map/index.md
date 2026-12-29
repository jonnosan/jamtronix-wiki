# MIDItemp MP-44: menu map

For v1.04 as the [Music Technology review](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463) of
December 1990 describes it; no manual was found, so only the modes and the numbered functions that review names are
here, and most moves are its description put into rows. Nothing was seen on a unit. Which mode the unit starts in is
not stated. A two-digit function is written here as its digits pressed one after the other; whether ENTER follows is
not known.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SEQ MODE, MATRIX MODE | choose the mode; pressed twice, open that mode's Function Select | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| C2 | 0–9 | function numbers; 1–4 pick inputs and 6–9 outputs; 0 is panic; in the bar counter 1–4 rewind, fast rewind, forward, fast forward | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| C3 | ENTER/SAVE | play; confirm; save | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| C4 | EXIT/LOAD | stop; leave; pressed twice, load a song or assignment | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| C5 | Cursor up, down | move and change values; tempo in the bar counter | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| C6 | Footswitch | starts a song or the next one, steps a Job | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Overview

```mermaid
stateDiagram-v2
    off --> seq: power
    seq --> matrix: MATRIX MODE
    matrix --> seq: SEQ MODE
    seq --> seq_function: SEQ MODE x2
    matrix --> matrix_function: MATRIX MODE x2
    seq --> seq_load: EXIT/LOAD x2
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `seq.main` | the sequencer page, songs by bank and slot | (home) | the song to play | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); home inferred |
| S2 | `seq.counter` | the bar counter of a playing song | ENTER/SAVE | tempo by cursor; wind by 1–4 | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the path inferred |
| S3 | `seq.load` | a disk dialogue for songs and assignments | EXIT/LOAD x2 | the file | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S4 | `seq.function` | Function Select | SEQ MODE x2 | the function number | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S5 | `seqf.f1` | function 1: the inputs that record | SEQ MODE x2, 1 | ports | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S6 | `seqf.f2` | function 2: sync, internal or external, and the timing ports | SEQ MODE x2, 2 | sync | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S7 | `seqf.f3` | function 3: tempo | SEQ MODE x2, 3 | tempo | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S8 | `seqf.f4` | function 4: time signature | SEQ MODE x2, 4 | time signature | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S9 | `seqf.f5` | function 5: free memory | SEQ MODE x2, 5 | nothing | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S10 | `seqf.f9` | function 9: Assign to File, adds the song to the assignment | SEQ MODE x2, 9 | the slot | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S11 | `seqf.f33` | function 33: recording resolution | SEQ MODE x2, 3 3 | resolution, up to 384 ppqn | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S12 | `seqf.f55` | function 55: Jobs | SEQ MODE x2, 5 5 | Job steps | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S13 | `seqf.f88` | function 88: a disk dialogue listing .MPF function files | SEQ MODE x2, 8 8 | the function file to load | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S14 | `matrix.main` | the matrix page: the program in use | MATRIX MODE | the matrix program | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S15 | `matrix.function` | matrix Function Select | MATRIX MODE x2 | the function number | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S16 | `matf.f1` | matrix function 1: routing mode of each input, filters, velocity, splits, transpose | MATRIX MODE x2, 1 | the routing | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S17 | `matf.f7` | matrix function 7: volume and program per channel and output | MATRIX MODE x2, 7 | what is sent on a program call | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S18 | `matf.f88` | matrix function 88: Installation | MATRIX MODE x2, 8 8 | all notes off on matrix change; start on selection or footswitch; load Assign.asg at power-on | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S19 | `matrix.senddata` | the send-data page: up to 250 bytes per output | unknown | the bytes | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| S20 | `matrix.analyser` | the MIDI analyser: bars for each port's data | unknown | nothing | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `seq.main` | | none | inferred (start mode not stated) |
| M2 | any | SEQ MODE | `seq.main` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M3 | any | MATRIX MODE | `matrix.main` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M4 | any | SEQ MODE x2 | `seq.function` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M5 | any | MATRIX MODE x2 | `matrix.function` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M6 | `seq.main` | ENTER/SAVE | `seq.counter` | plays the song | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the page inferred |
| M7 | `seq.counter` | EXIT/LOAD | `seq.main` | stops | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the page inferred |
| M8 | `seq.main` | EXIT/LOAD x2 | `seq.load` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M9 | `seq.function` | 1 | `seqf.f1` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M10 | `seq.function` | 2 | `seqf.f2` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M11 | `seq.function` | 3 | `seqf.f3` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M12 | `seq.function` | 4 | `seqf.f4` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M13 | `seq.function` | 5 | `seqf.f5` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M14 | `seq.function` | 9 | `seqf.f9` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M15 | `seq.function` | 3 3 | `seqf.f33` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the keying inferred |
| M16 | `seq.function` | 5 5 | `seqf.f55` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the keying inferred |
| M17 | `seq.function` | 8 8 | `seqf.f88` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the keying inferred |
| M18 | `matrix.function` | 1 | `matf.f1` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M19 | `matrix.function` | 7 | `matf.f7` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M20 | `matrix.function` | 8 8 | `matf.f88` | | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the keying inferred |
| M21 | `seqf.*`, `matf.*`, `seq.load` | EXIT/LOAD | back | | none | inferred |
| M22 | any | 0 | same | panic on every output | none | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a song from disk | `seq.load` | choose it, then ENTER/SAVE to play | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| T2 | Sync to another sequencer | `seqf.f2` | external, and the port | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| T3 | Record at the finest resolution | `seqf.f33` | 384 ppqn | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| T4 | Start a set unattended at power-on | `matf.f88` | load Assign.asg at power-on; then call a Job by MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| T5 | Format a floppy | `seqf.f88` | load the format function file | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `seqf.f88` | loads code or functions from disk; a format function erases the floppy | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the code inferred |
| K2 | `seq.load` | loading an assignment or song may replace what is in RAM; not described | inferred |

## Remote navigation

No. No message is known that presses a key or reads the display. Over MIDI a script can call songs (program change per
bank, song select), call Jobs, and drive the sync; that is all the review describes.

## Open questions

| ID | Question |
|---|---|
| Q1 | The mode the unit starts in, and every function number not named here |
| Q2 | Whether a function number is confirmed with ENTER/SAVE |
| Q3 | Where the send-data and analyser pages are |
| Q4 | Everything here is from a review of v1.04; v1.09 may differ |
