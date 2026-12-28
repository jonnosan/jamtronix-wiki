# Drumulator: menu map

For the software the [E-mu Drumulator service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf) of 1983 describes (P1.05,
with P2.00's song edit mode not mapped), from its summary of functions, button test and debug package. Complete at the
level of modes, value pages, cassette and the hidden modes; the [owner's manual](https://web.archive.org/web/20250709000635/https://www.theemus.com/documentation/drumulator/Drumulator_Owners_Manual.pdf)
was not read. Nothing was watched on a unit. Most buttons carry two labels, one for each mode; the moves use the label of the function.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | RUN/STOP | start and stop; its light flashes at each segment's start | Run/Stop footswitch | documented |
| C2 | PLAY A–D | play the sound assigned to each; hold one and press a sound key to assign | Gate A–D; serial bytes in computer mode | documented |
| C3 | PERC/DRUM | switches the six sound keys between percussion (upper labels) and drums (lower) | none | documented |
| C4 | Sound keys 1–6 (BASS/CLAVE, SNARE/COWBELL, CLAPS/RIM, HI-HAT/HI TOM, HI-HAT/MID TOM, RIDE/LOW TOM) | choose sounds; also digits, auto-correct and metronome values, bank and segment numbers | none | documented |
| C5 | MET/TRIG (7, LOAD in cassette mode), MEM (8, SAVE in cassette mode) | metronome and trigger rate; memory left | none | documented |
| C6 | LEVEL, ACCENT, TEMPO and the slider | mix levels, accents, tempo | none | documented |
| C7 | SONG/SEGMENT | the mode; lights show which | none | documented |
| C8 | Programming keys: AUTO CORRECT/SELECT, SWING/REPEAT, COPY/END, MEAS. LENGTH/<, SEG. LENGTH/>, ERASE/INSERT, RECORD/DELETE, ENTER | segment functions (first label) or song functions (second) | none | documented |
| C9 | CASSETTE, EXTERNAL CLOCK | cassette mode; external clock on or off, and the divider while held | none | documented |
| C10 | MIX VOLUME, METRONOME VOLUME | levels | none | documented |
| C11 | Footswitches: RUN/STOP, REPEAT | start and stop; leave a repeat, or next song when stopped | the sockets | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> song_stopped: power-on
    off --> bad: power-on, memory changed
    off --> debug: power-on, debug PROM
    song_stopped --> segment_stopped: SONG/SEGMENT
    segment_stopped --> song_stopped: SONG/SEGMENT
    segment_stopped --> segment_running: RUN/STOP
    segment_stopped --> segment_recording: RECORD+RUN/STOP
    song_stopped --> song_running: RUN/STOP
    segment_stopped --> cassette: CASSETTE
    segment_stopped --> extclock: EXTERNAL CLOCK held
    extclock --> computer: RUN/STOP
    extclock --> pads: RECORD
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `song.stopped` | 01 and a segment number: the song and its step | (home) | song (SELECT + 1–8); steps with < and >, INSERT, DELETE, END, REPEAT; SELECT + LEVEL copies levels | documented; that it is the power-on state inferred from the display |
| S2 | `song.running` | the song playing | RUN/STOP | REPEAT leaves a loop | documented |
| S3 | `segment.stopped` | bank and segment, 11 to 66 | SONG/SEGMENT | segment by two digits; sound assignments | documented |
| S4 | `segment.running` | the segment playing | SONG/SEGMENT, RUN/STOP | | documented |
| S5 | `segment.recording` | rc and the segment number; metronome running | SONG/SEGMENT, RECORD+RUN/STOP | play buttons record; ERASE with a play button erases notes while held | documented |
| S6 | `segment.assign` | AS | SONG/SEGMENT, RECORD+RUN/STOP, RECORD | sound assignments, without recording | documented |
| S7 | `level` | LE | LEVEL | per-sound level 0–15 with the slider | documented |
| S8 | `accent` | AC | ACCENT | per-sound accent 0–15 | documented |
| S9 | `tempo` | T and the tempo, 40–240 | TEMPO | tempo with the slider | documented |
| S10 | `tempo-changes` | tempo change amounts for keys 1–8 | TEMPO, TEMPO | up to eight percentages | documented |
| S11 | `met` | ME and the rate | MET/TRIG | 8, 8/3, 16, 16/3, 32, 32/3; MET/TRIG again for quarter notes | documented |
| S12 | `memory` | MM and the percentage left | MEM | | documented |
| S13 | `autocorrect` | AU and the value | SONG/SEGMENT, AUTO CORRECT | six values; twice for high resolution | documented |
| S14 | `swing` | SG 50 | SONG/SEGMENT, SWING | six swing settings by keys 1–6 | documented |
| S15 | `copy` | co, flashing | SONG/SEGMENT, COPY | target segment, or the same one and 1–8 to append | documented |
| S16 | `meas-length` | ML and the value | SONG/SEGMENT, MEAS. LENGTH | denominator, then numerator, with < and > | documented |
| S17 | `seg-length` | SL and the value | SONG/SEGMENT, SEG. LENGTH | measures; or RUN/STOP to set it in real time | documented |
| S18 | `cassette.idle` | CASS | CASSETTE | | documented |
| S19 | `cassette.save` | SAVE; the light blinks | CASSETTE, SAVE | | documented |
| S20 | `cassette.check` | CHEK | CASSETTE, SAVE+LOAD | | documented |
| S21 | `cassette.load` | the light blinks, then GOOd or bAd | CASSETTE, LOAD | | documented |
| S22 | `extclock` | EC and the divider, while held | EXTERNAL CLOCK held | divider with < and >: 01 for 24, 02 for 48, 04 for 96 a quarter note | documented |
| S23 | `computer` | everything dark | EXTERNAL CLOCK held, RUN/STOP | serial bytes play sounds | documented |
| S24 | `pads` | PADS | EXTERNAL CLOCK held, RECORD | not implemented in this software | documented |
| S25 | `version` | the software revision | MEM, CASSETTE | | documented |
| S26 | `poof` | POOF, flashing | SONG/SEGMENT, ERASE+CASSETTE | | documented |
| S27 | `bad` | bAd | power-on: no key | | documented |
| S28 | `debug.select` | -- and a test number | power-on: no key | PLAY A steps the test number, 00 to 13 | documented |
| S29 | `debug.test` | the test's own display | power-on: no key, RUN/STOP | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `song.stopped` | after about four seconds of all lights | none | documented |
| M2 | `off` | power-on: no key | `bad` | the battery RAM changed while off | none | documented |
| M3 | `off` | power-on: no key | `debug.select` | debug PROMs in 12K and 1E | none | documented |
| M4 | `bad` | SONG/SEGMENT | `segment.stopped` | then clear with POOF | none | documented; the display after it inferred |
| M5 | `song.stopped` | SONG/SEGMENT | `segment.stopped` | | none | documented |
| M6 | `segment.stopped` | SONG/SEGMENT | `song.stopped` | | none | documented |
| M7 | `segment.stopped` | RUN/STOP | `segment.running` | an empty segment just beeps | footswitch | documented |
| M8 | `segment.running` | RUN/STOP | `segment.stopped` | | footswitch | documented |
| M9 | `segment.stopped` | RECORD+RUN/STOP | `segment.recording` | | none | documented |
| M10 | `segment.recording` | RUN/STOP | `segment.stopped` | | footswitch | documented |
| M11 | `segment.recording` | RECORD | `segment.assign` | | none | documented |
| M12 | `segment.assign` | RECORD | `segment.recording` | | none | documented |
| M13 | `song.stopped` | RUN/STOP | `song.running` | | footswitch | documented |
| M14 | `song.stopped` | SELECT+RUN/STOP | `song.running` | from the step shown | none | documented |
| M15 | `song.running` | RUN/STOP | `song.stopped` | | footswitch | documented |
| M16 | `song.stopped` | SELECT+1 | same | chooses song 1 (keys 1–8, songs 1–8) | none | documented |
| M17 | `segment.stopped`, `song.stopped` | LEVEL | `level` | | none | documented |
| M18 | `segment.stopped`, `song.stopped` | ACCENT | `accent` | | none | documented |
| M19 | `segment.stopped`, `song.stopped` | TEMPO | `tempo` | | none | documented |
| M20 | `tempo` | TEMPO | `tempo-changes` | | none | documented |
| M21 | `segment.stopped`, `song.stopped` | MET/TRIG | `met` | in song mode it programs a trigger step | none | documented |
| M22 | `segment.stopped`, `song.stopped` | MEM | `memory` | held | none | documented |
| M23 | `segment.stopped` | AUTO CORRECT | `autocorrect` | | none | documented |
| M24 | `segment.stopped` | SWING | `swing` | | none | documented |
| M25 | `segment.stopped` | COPY | `copy` | | none | documented |
| M26 | `segment.stopped` | MEAS. LENGTH | `meas-length` | | none | documented |
| M27 | `segment.stopped` | SEG. LENGTH | `seg-length` | | none | documented |
| M28 | `level`, `accent`, `tempo`, `tempo-changes`, `met`, `autocorrect`, `swing`, `copy`, `seg-length` | ENTER | back | stores the value | none | documented |
| M29 | `meas-length` | ENTER x2 | back | denominator, then numerator | none | documented |
| M30 | `memory` | release MEM | back | | none | documented |
| M31 | `memory` | CASSETTE | `version` | MEM still held | none | documented |
| M32 | `version` | release both | back | | none | inferred |
| M33 | `segment.stopped`, `song.stopped` | CASSETTE | `cassette.idle` | | none | documented |
| M34 | `cassette.idle` | CASSETTE | back | | none | documented |
| M35 | `cassette.idle` | SAVE | `cassette.save` | | none | documented |
| M36 | `cassette.idle` | SAVE+LOAD | `cassette.check` | | none | documented |
| M37 | `cassette.idle` | LOAD | `cassette.load` | LOAD held with a segment number loads only that one | none | documented |
| M38 | `cassette.save`, `cassette.check`, `cassette.load` | wait | `cassette.idle` | when the tape ends | none | documented |
| M39 | `segment.stopped`, `song.stopped` | EXTERNAL CLOCK held | `extclock` | a short press switches external clock on or off | none | documented |
| M40 | `extclock` | release EXTERNAL CLOCK | back | | none | documented |
| M41 | `extclock` | RUN/STOP | `computer` | | none | documented |
| M42 | `computer` | ENTER | `segment.stopped` | | none | documented; the state returned to inferred |
| M43 | `extclock` | RECORD | `pads` | | none | documented |
| M44 | `pads` | EXTERNAL CLOCK | back | or CASSETTE | none | documented |
| M45 | `segment.stopped` | ERASE+CASSETTE | `poof` | | none | documented |
| M46 | `poof` | ERASE+ENTER | `segment.stopped` | clears all data; a beep | none | documented |
| M47 | `segment.stopped` | ERASE+ENTER | same | after keying a segment while holding ERASE: erases it | none | documented |
| M48 | `debug.select` | PLAY A | same | next test number | none | documented |
| M49 | `debug.select` | RUN/STOP | `debug.test` | | none | documented |
| M50 | `debug.test` | RUN/STOP | `debug.select` | test 10 returns to test 00; test 13 can halt, needing a power cycle | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the software revision | `version` | read it | documented |
| T2 | Play it from a computer | `computer` | send 9,600-baud bytes to CLK/CASS IN | documented |
| T3 | Follow a 48 or 96 clock | `extclock` | set 02 or 04, then switch external clock on | documented |
| T4 | Back up to tape | `cassette.idle` | SAVE, three times on a fresh tape; then check | documented |
| T5 | Clear a bAd memory | `poof` | ENTER while holding ERASE | documented |
| T6 | Test a board | `debug.select` | fit the debug PROMs first | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M46 | every segment and song is erased | documented |
| K2 | M47 | the segment is erased | documented |
| K3 | `cassette.load` | replaces the memory with the tape's | documented |
| K4 | `computer` | the panel stops working until ENTER | documented |
| K5 | `debug.test` | tests 6, 7 and 9 overwrite the battery RAM | documented |

## Remote navigation

No. Nothing reads the display, and no message presses a key. In computer mode serial bytes (and, with P3.00 and a
retrofit, MIDI notes) play sounds, but the panel is dead until ENTER.

## Open questions

| ID | Question |
|---|---|
| Q1 | P2.00's song edit mode and 64 songs: which keys reach them |
| Q2 | The power-on state: song or segment mode |
| Q3 | Where the computer mode returns to |
