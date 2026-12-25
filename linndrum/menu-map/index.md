# LinnDrum: menu map

The panel's modes, from the owner's manual, with one addition from the code (M15); no unit was watched. Complete at the level of modes.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Drum buttons | play a drum; PERCUSSION gives the top row its second set | five trigger inputs | documented |
| C2 | 1–7 | two digits choose a pattern or song, 11 to 77 | none | documented |
| C3 | PLAY/STOP | start, stop; ends a tape job or a blinking error | the remote socket | documented |
| C4 | SONG/PATTERN | the mode; seven buttons change meaning with it | none | documented |
| C5 | RECORD, ERASE, COPY, LENGTH | held or pressed with another button | none | documented |
| C6 | ERROR CORRECT, AFTER/BEFORE | recording grid; timing A to F | none | documented |
| C7 | STORE, LOAD | cassette; both together verify | none | documented |
| C8 | EXT SYNC, BPM/TRIGGER | clock source; tempo and trigger output display | none | documented |
| C9 | ENTER, END, INSERT, DELETE, ←, →, SONG# | song mode | none | documented |
| C10 | Volume and pan sliders, tuning and decay knobs | the mix | CV in: tuning | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern_stopped: power
    pattern_stopped --> pattern_playing: PLAY/STOP
    pattern_playing --> pattern_stopped: PLAY/STOP
    pattern_stopped --> pattern_recording: RECORD+PLAY/STOP
    pattern_recording --> pattern_stopped: PLAY/STOP
    pattern_stopped --> song_stopped: SONG/PATTERN
    song_stopped --> pattern_stopped: SONG/PATTERN
    song_stopped --> song_playing: PLAY/STOP
    song_playing --> song_stopped: PLAY/STOP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.stopped` | PATTERN light, pattern number | (home) | pattern, copy, erase, length, tempo | documented |
| S2 | `pattern.playing` | PATTERN light, playing | PLAY/STOP | the next pattern | documented |
| S3 | `pattern.recording` | PATTERN light, recording; clicks | RECORD+PLAY/STOP | drums; ERASE with a drum rubs it out | documented |
| S4 | `song.stopped` | SONG light, step number | SONG/PATTERN | the song's steps | documented |
| S5 | `song.playing` | SONG light, playing | SONG/PATTERN, PLAY/STOP | nothing | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `pattern.stopped` | | none | documented |
| M2 | `pattern.stopped` | PLAY/STOP | `pattern.playing` | | remote play/stop | documented |
| M3 | `pattern.playing` | PLAY/STOP | `pattern.stopped` | | remote play/stop | documented |
| M4 | `pattern.stopped` | RECORD+PLAY/STOP | `pattern.recording` | | none | documented |
| M5 | `pattern.recording` | PLAY/STOP | `pattern.stopped` | | remote play/stop | documented |
| M6 | `pattern.stopped` | SONG/PATTERN | `song.stopped` | | none | documented |
| M7 | `song.stopped` | SONG/PATTERN | `pattern.stopped` | | none | documented |
| M8 | `song.stopped` | PLAY/STOP | `song.playing` | | remote play/stop | documented |
| M9 | `song.playing` | PLAY/STOP | `song.stopped` | | remote play/stop | documented |
| M10 | `song.stopped` | hold SONG# and two digits | same | another song | none | documented |
| M11 | `song.stopped` | ENTER, INSERT, DELETE, END | same | edits the steps | none | documented |
| M12 | `pattern.stopped` | ERASE+LOAD | same | erases everything | none | documented |
| M13 | `pattern.stopped` | ERASE and two digits | same | erases that pattern | none | documented |
| M14 | `pattern.stopped` | two digits | same | chooses a pattern, 11 to 77 | none | documented |
| M15 | `pattern.stopped` | two digits, the second kept held | same | chooses the pattern of that number in the second bank | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Copy a pattern | `pattern.stopped` | erase the target first; choose the source; hold COPY, type the target | documented |
| T2 | See the free memory | `pattern.stopped` | hold RECORD: per cent | documented |
| T3 | Change an error correct setting | `pattern.stopped` | ERROR CORRECT and its button | documented |
| T4 | Verify a tape | `pattern.stopped` | STORE+LOAD | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M12 | every pattern and song is erased; no question is asked | documented |
| K2 | M13 | if the second digit is held too long, the pattern meant may be the one in the other bank (untried) | inferred |
| K3 | LOAD with an "everything" tape | replaces all patterns and songs | documented |

## Remote navigation

No. The only remote controls are the play/stop socket and the drum triggers, and nothing can be read back.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the panel shows a pattern of the second bank |
