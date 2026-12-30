# Casio RZ-1: menu map

For Casio's only known program, from the owner's manual ([typeset copy](https://manuals.fdiskc.com/flat/Casio%20RZ-1%20owners%20Manualpdf.pdf));
button names as printed and as listed by the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp), which
also gives the power-on RAM test. Complete at the level of the seven modes; editing inside pattern record and song edit is
summarised. The panel drawing above the table follows the manual's control-panel figure (page 6). Nothing was watched on a
unit; the test screens' texts come from our read of the program (code).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 12 instrument keys, SAMPLE 1–4 | play sounds; pick a sample bank in SAMPLING | notes | documented |
| C2 | ACCENT, MUTE | play the next hits accented or muted | velocity bands | documented |
| C3 | PATTERN, SONG | pattern play or song play | song select | documented |
| C4 | EDIT/RECORD | pattern record from pattern play; song edit from song play | none | documented |
| C5 | START/STOP, CONTINUE START | transport | MIDI Start, Stop, Continue | documented |
| C6 | RESET/COPY, DELETE, INSERT/AUTO-COMPENSATE, CHAIN/BEAT | editing | none | documented |
| C7 | SAMPLING | sampling mode | none | documented |
| C8 | MT SAVE, MT LOAD | tape mode | none | documented |
| C9 | MIDI CH, MIDI CLOCK | MIDI pages | none | documented |
| C10 | Ten-key 0–9 (note values 1/2 to 1/96), YES (▲), NO (▼), TEMPO ▲ ▼ | numbers, answers, tempo | none | documented |
| C11 | Sliders: ten levels, master volume, sampling level | levels | none | documented |
| C12 | Display | 16 characters, backlit | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern_play: power-on
    off --> ramtest: power-on four keys
    pattern_play --> song_play: SONG
    song_play --> pattern_play: PATTERN
    pattern_play --> pattern_record: EDIT/RECORD
    song_play --> song_edit: EDIT/RECORD
    pattern_play --> sampling: SAMPLING
    pattern_play --> mt: MT SAVE or MT LOAD
    pattern_play --> midi: MIDI CH or MIDI CLOCK
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern-play` | "PLAY PTN=00" | (home) | pattern 00–99, tempo | documented |
| S2 | `song-play` | "PLAY SONG=01" | SONG | song 01–20 | documented |
| S3 | `pattern-record` | "RECORD PTN=00"; in step writing "00:STEP=01 01 BAR" | EDIT/RECORD | real-time or step writing, measures, beat | documented |
| S4 | `song-edit` | "STEP=01 PTN=**" | SONG, EDIT/RECORD | a pattern for each step, up to 99 | documented |
| S5 | `sampling` | "SAMPLING 1", the bank | SAMPLING | bank 1–4, linked banks | documented |
| S6 | `mt.save-rhythm` | "MT SAVE RHYTHM ?" | MT SAVE | | documented |
| S7 | `mt.save-sample` | "MT SAVE SAMPLE ?" | MT SAVE, NO | | documented |
| S8 | `mt.load-rhythm` | "MT LOAD RHYTHM ?" | MT LOAD | | documented |
| S9 | `mt.load-sample` | "MT LOAD SAMPLE ?" | MT LOAD, NO | | documented |
| S10 | `mt.run` | "MT LOAD RUN!" then "MT LOAD OK!" or "MT LOAD ERROR" (and the same for save) | MT LOAD, YES | | documented |
| S11 | `midi.channel` | "CH=01 NOTE=ENA" | MIDI CH | channel 01–16; NOTE ENA or DIS | documented |
| S12 | `midi.clock` | "CLOCK=INT" | MIDI CLOCK | INT or EXT | documented |
| S13 | `ramtest` | a RAM test; the program's test screens are `PUSH  KEY 01` and `RAM 1** 2** 3**` | power-on: EDIT/RECORD+DELETE+INSERT/AUTO-COMPENSATE+CHAIN/BEAT | | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)); screens code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `pattern-play` | or song play, if that was in use at power-off | none | documented |
| M2 | `off` | power-on: EDIT/RECORD+DELETE+INSERT/AUTO-COMPENSATE+CHAIN/BEAT | `ramtest` | | none | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| M3 | `pattern-play`, `pattern-record`, `midi.*`, `mt.*`, `sampling` | SONG | `song-play` | | song select | documented |
| M4 | `song-play`, `song-edit`, `midi.*`, `mt.*`, `sampling` | PATTERN | `pattern-play` | | none | documented |
| M5 | `pattern-play` | EDIT/RECORD | `pattern-record` | | none | documented |
| M6 | `song-play` | EDIT/RECORD | `song-edit` | | none | documented |
| M7 | `pattern-play`, `song-play` | SAMPLING | `sampling` | | none | documented |
| M8 | `sampling` | a SAMPLE key | same | arms that bank; sampling starts when the input passes the threshold, then the mode is left | none | documented |
| M9 | `pattern-play`, `song-play` | MT SAVE | `mt.save-rhythm` | | none | documented |
| M10 | `mt.save-rhythm` | NO | `mt.save-sample` | | none | documented |
| M11 | `pattern-play`, `song-play` | MT LOAD | `mt.load-rhythm` | | none | documented |
| M12 | `mt.load-rhythm` | NO | `mt.load-sample` | | none | documented |
| M13 | `mt.save-rhythm`, `mt.save-sample`, `mt.load-rhythm`, `mt.load-sample` | YES | `mt.run` | start the recorder | none | documented |
| M14 | `mt.run` | wait | back | after OK; RESET stops a load with an error | none | documented |
| M15 | `pattern-play`, `song-play` | MIDI CH | `midi.channel` | | none | documented |
| M16 | `pattern-play`, `song-play` | MIDI CLOCK | `midi.clock` | | none | documented |
| M17 | `midi.channel` | MIDI CH | back | | none | documented |
| M18 | `midi.clock` | MIDI CLOCK | back | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up samples to tape | `mt.save-sample` | YES, recorder in record | documented |
| T2 | Back up to a computer | `pattern-play` | send the SysEx request from a computer ([midi-undocumented.md](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md)) | reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-midi-sysex/)) |
| T3 | Sample a sound | `sampling` | set the level, press a SAMPLE key, play the sound | documented |
| T4 | Slave to a sequencer | `midi.clock` | EXT | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `mt.run` | a load replaces rhythm or sample memory | documented |
| K2 | M8 | sampling overwrites that bank | documented |
| K3 | `ramtest` | not known whether it keeps memory | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |

## Remote navigation

No. MIDI plays the sounds, runs the sequencer and selects songs, and the reported SysEx moves memory, but nothing presses a
key or reads the display (code: [X4](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md#X4)).

## Open questions

| ID | Question |
|---|---|
| Q1 | How the RAM test moves between its key and RAM screens, and how it ends |
| Q2 | How verify is chosen in MT mode |
| Q3 | Whether the owner's manual's chain, copy and insert prompts have pages of their own |
