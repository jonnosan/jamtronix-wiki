# Drumtraks: menu map

For the software of Sequential's operation manual CM400A (November 1983, display summary December 1983), from that
manual ([polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)). Complete at the level of the two function
selectors, build mode, cassette and the hidden functions. Nothing was watched on a unit. The function LEDs show where
you are; two SELECT keys step them, which a [March 1984 review](https://www.muzines.co.uk/articles/sequential-circuits-drumtraks/1581) found awkward (reported).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 13 instrument keys | play; record in record mode; with a knob turned, set that instrument's volume or tuning | MIDI notes | documented |
| C2 | ACCENT | held, accents the instruments played | MIDI velocity | documented |
| C3 | RUN/STOP | start and stop | footswitch; MIDI Start (song mode), Stop | documented |
| C4 | TEMPO SLOWER, FASTER | tempo; both held show it | MIDI clock | documented |
| C5 | Keypad 0–9 | pattern and song numbers (two digits), values | MIDI song select | documented |
| C6 | INC, DEC | next and previous number or value | NEXT/REPEAT footswitch steps patterns and songs | documented |
| C7 | SELECT PATTERN FUNCTIONS | steps the pattern LEDs: PATTERN #, RECORD MODE, ERASE INSTRUMENT, ERROR CORRECT, SWING %, TIME SIGNATURE, # OF MEASURES, ERASE PATTERN, COPY / APPEND TO | none | documented |
| C8 | SELECT SONG FUNCTIONS | steps the song LEDs: SONG #, ERASE SONG, COPY / APPEND TO, BUILD MODE, and in build mode PATTERNS, VOL CHANGE, TEMPO CHANGE, INSERT, DELETE | none | documented |
| C9 | ENTER | confirms; with a digit, the hidden functions | none | documented |
| C10 | CASSETTE SAVE, CASSETTE LOAD | tape save; verify and load | none | documented |
| C11 | Knobs: PER INSTRUMENT VOLUME, TUNING, METRONOME VOLUME, MASTER VOLUME | levels and tuning | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power-on
    pattern --> pattern_running: RUN/STOP
    pattern --> song: SELECT SONG FUNCTIONS
    song --> pattern: SELECT PATTERN FUNCTIONS
    song --> song_running: RUN/STOP
    song --> build: ENTER on BUILD MODE
    song --> cassette: CASSETTE SAVE or LOAD
    pattern --> tempo: both TEMPO
    pattern --> test: ENTER+7, ENTER+8
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.number` | PATTERN # lit; the pattern number on the right | (home) | pattern 00–98 by two digits or INC/DEC; while running, the next pattern is cued | documented |
| S2 | `pattern.record` | RECORD MODE | SELECT PATTERN FUNCTIONS | | documented |
| S3 | `pattern.erase-instrument` | ERASE INSTRUMENT, a symbol on the left | SELECT PATTERN FUNCTIONS x2 | instrument keys erase while held, during recording | documented |
| S4 | `pattern.error-correct` | ERROR CORRECT and the note value | SELECT PATTERN FUNCTIONS x3 | 1/2 to 1/96 with INC/DEC | documented |
| S5 | `pattern.swing` | SWING % and the value | SELECT PATTERN FUNCTIONS x4 | 50–70 % with INC/DEC, stopped, beat value 4 only | documented |
| S6 | `pattern.time-signature` | TIME SIGNATURE, as 4/4 | SELECT PATTERN FUNCTIONS x5 | only for an erased pattern | documented |
| S7 | `pattern.measures` | # OF MEASURES and the count | SELECT PATTERN FUNCTIONS x6 | 1–99 (100 in the specifications) | documented |
| S8 | `pattern.erase` | ERASE PATTERN | SELECT PATTERN FUNCTIONS x7 | two digits: that pattern is cleared | documented |
| S9 | `pattern.copy` | COPY / APPEND TO | SELECT PATTERN FUNCTIONS x8 | the destination's two digits | documented |
| S10 | `pattern.running` | RUN lit; the panel blinks on each loop's first beat | RUN/STOP | | documented |
| S11 | `pattern.recording` | RUN lit, metronome clicking | SELECT PATTERN FUNCTIONS, RUN/STOP | instrument keys overdub | documented |
| S12 | `song.number` | SONG # and the song number | SELECT SONG FUNCTIONS | song 00–98; while running, the next song is cued | documented |
| S13 | `song.erase` | ERASE SONG | SELECT SONG FUNCTIONS x2 | two digits: that song is cleared; SELECT twice escapes after one digit | documented |
| S14 | `song.copy` | COPY / APPEND TO | SELECT SONG FUNCTIONS x3 | destination | documented |
| S15 | `song.build` | BUILD MODE, before ENTER | SELECT SONG FUNCTIONS x4 | | documented |
| S16 | `song.running` | the song playing | SELECT SONG FUNCTIONS, RUN/STOP | | documented |
| S17 | `build.patterns` | BUILD MODE and PATTERN #: step number left, pattern or E (end) right | SELECT SONG FUNCTIONS x4, ENTER | each step's pattern; INC/DEC step through | documented |
| S18 | `build.vol-change` | VOL CHANGE | SELECT SONG FUNCTIONS x4, ENTER, SELECT SONG FUNCTIONS | relative volume ±16 | documented |
| S19 | `build.tempo-change` | TEMPO CHANGE | SELECT SONG FUNCTIONS x4, ENTER, SELECT SONG FUNCTIONS x2 | relative tempo ±15, or the initial tempo at step 00 | documented |
| S20 | `build.insert` | INSERT | SELECT SONG FUNCTIONS x4, ENTER, SELECT SONG FUNCTIONS x3 | ENTER inserts a step | documented |
| S21 | `build.delete` | DELETE | SELECT SONG FUNCTIONS x4, ENTER, SELECT SONG FUNCTIONS x4 | ENTER deletes the step | documented |
| S22 | `tempo.show` | T and the tempo, while both keys are held | both TEMPO | | documented |
| S23 | `tempo.clock` | decimal points showing the clock source | both TEMPO, ENTER | INC/DEC: internal, 24, 48, 96, MIDI | documented |
| S24 | `memory` | per cent free, on the left | INC+DEC | | documented |
| S25 | `midi-channel` | the channel number | ENTER+0 | 1–16 with INC/DEC | documented |
| S26 | `cassette.save` | a pilot tone, then the data | SELECT SONG FUNCTIONS, CASSETTE SAVE | | documented |
| S27 | `cassette.verify` | CASSETTE LOAD lit; off when good, blinking on error | SELECT SONG FUNCTIONS, CASSETTE SAVE, wait, CASSETTE LOAD | | documented |
| S28 | `cassette.load` | CASSETTE LOAD lit; off when loaded, blinking on error | SELECT SONG FUNCTIONS, CASSETTE LOAD | | documented |
| S29 | `test.midi` | service: MIDI In looped to Out | ENTER+7 | | documented |
| S30 | `test.clock` | service: Clock In looped to Out | ENTER+8 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `pattern.number` | | none | documented |
| M2 | `pattern.*` | SELECT PATTERN FUNCTIONS | next | stopped | none | documented; what follows the last LED not stated |
| M3 | `pattern.number` | RUN/STOP | `pattern.running` | an empty pattern stops at once | footswitch | documented |
| M4 | `pattern.running` | RUN/STOP | `pattern.number` | | footswitch | documented |
| M5 | `pattern.record` | RUN/STOP | `pattern.recording` | | footswitch | documented |
| M6 | `pattern.recording` | RUN/STOP | `pattern.record` | | footswitch | documented |
| M7 | `pattern.swing` | RUN/STOP | `pattern.running` | returns to PATTERN # and starts | footswitch | documented |
| M8 | `pattern.*` | SELECT SONG FUNCTIONS | `song.number` | | none | inferred |
| M9 | `song.*` | SELECT PATTERN FUNCTIONS | `pattern.number` | | none | inferred |
| M10 | `song.*` | SELECT SONG FUNCTIONS | next | stopped | none | documented |
| M11 | `song.number` | RUN/STOP | `song.running` | | footswitch; MIDI Start | documented |
| M12 | `song.running` | RUN/STOP | `song.number` | | footswitch; MIDI Stop | documented |
| M13 | `song.number`, `pattern.number` | 0 | same | the first of two digits; the second selects (shown with 0, any digit) | MIDI song select (songs) | documented |
| M14 | `song.build` | ENTER | `build.patterns` | | none | documented |
| M15 | `build.*` | SELECT SONG FUNCTIONS | next | | none | documented |
| M16 | `build.*` | ENTER x2 | `song.number` | at a step, writes an end and leaves build mode | none | documented; the state after it inferred |
| M17 | `build.insert`, `build.delete` | ENTER | same | inserts or deletes a step | none | documented |
| M18 | `pattern.number`, `song.number` | both TEMPO | `tempo.show` | held | none | documented |
| M19 | `tempo.show` | ENTER | `tempo.clock` | both TEMPO still held | none | documented |
| M20 | `tempo.show`, `tempo.clock` | release both TEMPO | back | | none | inferred |
| M21 | `pattern.number`, `song.number` | INC+DEC | `memory` | held | none | documented |
| M22 | `memory` | release INC+DEC | back | | none | inferred |
| M23 | `pattern.number`, `song.number` | ENTER+0 | `midi-channel` | held | none | documented |
| M24 | `midi-channel` | release ENTER and 0 | back | | none | inferred |
| M25 | `song.number` | CASSETTE SAVE | `cassette.save` | | none | documented |
| M26 | `cassette.save` | CASSETTE LOAD | `cassette.verify` | after CASSETTE LOAD starts blinking | none | documented |
| M27 | `cassette.save` | wait | same | when done, CASSETTE LOAD blinks | none | documented |
| M28 | `song.number` | CASSETTE LOAD | `cassette.load` | | none | documented |
| M29 | `cassette.verify`, `cassette.load` | wait | `song.number` | when the light goes out | none | inferred |
| M30 | `pattern.number`, `song.number` | 7+8+9+INC+DEC | same | clears all memory | none | documented |
| M31 | `pattern.number`, `song.number` | ENTER+3 | same | sends a program dump request | none | documented |
| M32 | `pattern.number`, `song.number` | ENTER+4 | same | key events out on (ENTER+5 off) | none | documented |
| M33 | `pattern.number`, `song.number` | ENTER+1 | same | clock out 24, square (ENTER+2: 48, pulses) | none | documented |
| M34 | `pattern.number`, `song.number` | ENTER+7 | `test.midi` | halts if the loop fails | none | documented |
| M35 | `pattern.number`, `song.number` | ENTER+8 | `test.clock` | halts if the loop fails | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `midi-channel` | INC/DEC while holding ENTER and 0 | documented |
| T2 | Follow MIDI clock | `tempo.clock` | DEC until the leftmost point lights (MIDI Start also selects it) | documented |
| T3 | Back up to tape | `cassette.save` | then verify with CASSETTE LOAD | documented |
| T4 | Copy one Drumtraks to another | `pattern.number` | on the receiving unit, ENTER+3 | documented |
| T5 | Record a new pattern | `pattern.erase` | erase it first, then RECORD MODE and RUN/STOP | documented |
| T6 | Check the MIDI ports | `test.midi` | cable MIDI Out to In first | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M30 | all patterns and songs are erased | documented |
| K2 | `pattern.erase`, `song.erase` | the second digit erases at once | documented |
| K3 | `cassette.load` | replaces the whole memory | documented |
| K4 | M31 | the other unit's dump replaces this unit's whole memory | documented |
| K5 | `test.midi`, `test.clock` | the unit halts if the loop fails; how to leave either is not given | documented |

## Remote navigation

No. MIDI plays instruments, selects songs, starts and stops, and moves the whole memory, but no message presses a key or
reads the display (documented; the firmware read finds none either, code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the SELECT keys wrap after the last LED, and what SELECT PATTERN FUNCTIONS does from a song function |
| Q2 | How the service tests end when the loop passes |
| Q3 | Which state follows a finished verify or load |
