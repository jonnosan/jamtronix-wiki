# DMX: menu map

For Revision 4 software, from Oberheim's [Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf), with the version display and the
diagnostic EPROM from the [service manual of March 1982](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf) and the key names from
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp). Complete at the level of modes and Revision 4's edit parameters; the cassette keys of the
[owner's manual](https://archive.org/details/JL11362) are not mapped. Earlier software lacks the MIDI pages and some keys behave differently. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 24 drum buttons, three rows (BASS 1–3, SNARE 1–3, HI-HAT CLOSED/ACC/OPEN, TOM 1–6, CYMB 1–3, TAMB 1–2, RIMSHOT, SHAKE 1–2, CLAPS) | play and record the drums; with RECORD or ERASE they also set things in edit pages | Revision 4: MIDI notes; trigger inputs | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| C2 | Keypad 0–9 | sequence and song numbers (digits within a second of each other make one number), edit parameter numbers | none | documented |
| C3 | < and > | step through edit parameters, song parts, steps | none | documented |
| C4 | PLAY (Play/Stop in the service manual) | start and stop | Start footswitch; Revision 4: MIDI Start, Stop | documented |
| C5 | RECORD, ERASE, COPY | record, erase, copy; held with other keys for many functions | none | documented |
| C6 | SONG, EDIT, STEP | song mode, edit (song edit when stopped in song mode, edit parameters otherwise), step mode | Revision 4: MIDI song select | documented |
| C7 | TEMPO, LENGTH, SIGN, QUANT, SWING | show and set those values | Revision 4: MIDI clock sets the pace | documented |
| C8 | Faders: eight voices, metronome, volume | the mix | none | documented |
| C9 | Rear switches: CASSETTE ENABLE, MEMORY PROTECT | cassette mode; write protection | none | documented |
| C10 | Footswitches: START, NEXT | start, pause and continue a song; next sequence or song; vamp | the sockets | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> seq_select: power-on
    off --> ram_bad: power-on, bad memory
    off --> diag: power-on, test EPROM
    seq_select --> seq_play: PLAY
    seq_select --> seq_record: RECORD+PLAY
    seq_select --> seq_step: STEP
    seq_select --> song_select: SONG
    song_select --> song_play: PLAY
    song_select --> song_edit: EDIT
    seq_select --> edit: EDIT
    seq_select --> cassette: CASSETTE ENABLE=ON
    seq_select --> tempo: TEMPO
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `seq.select` | the sequence number | (home) | sequence number; holding RECORD shows memory free | documented |
| S2 | `seq.play` | the playing sequence, and the next one if one is cued (SEQ 0/10) | PLAY | the next sequence, by the keypad | documented |
| S3 | `seq.record` | the sequence recording | RECORD+PLAY | drums; ERASE with drums erases while held; RECORD with a drum records a flam | documented |
| S4 | `seq.step` | the step | STEP | drums on the step; ERASE with drums removes them; arrows step | documented |
| S5 | `song.select` | the song number | SONG | song number | documented |
| S6 | `song.play` | part and sequence, or VAMPING PART nn | SONG, PLAY | | documented |
| S7 | `song.edit` | the song's parts | SONG, EDIT | digits insert a sequence; RECORD+EDIT inserts, ERASE+EDIT deletes a part; LENGTH jumps to a part | documented |
| S8 | `edit.params` | a parameter number and setting | EDIT | parameters 0–23, chosen by the arrows or their number, changed with STEP: 0 auto start; 1 clock source (DMX, MIDI, external 24/48/96, sync to tape); 2 clock out rate; 3–4 count-ins; 5 click in the mix; 6 count style; 7 tempo as BPM or frames; 8 song loop; 9 programmed or manual tempo; 10 song time; 11 bar display; 12 click style; 13 programmable click; 14 drum outputs on/off; 15 trigger input assignments; 16 receive channel; 17 transmit channel; 18 omni; 19 send clock; 20 MIDI echo; 21 MIDI song select; 22 note-to-drum map; 23 bottom note of the map | documented |
| S9 | `tempo.show` | tempo, and the length in minutes and seconds | TEMPO | tempo; TEMPO then EDIT sets frames a second | documented |
| S10 | `tempo.cue` | cue tempo | RECORD+TEMPO | tempo, by tapping STEP or a trigger in quarter notes | documented |
| S11 | `length` | length in bars (parts in a song) | LENGTH | the new length, kept only when LENGTH is pressed again | documented |
| S12 | `signature` | the time signature and click value | SIGN | beats a bar 1–99; beat and click value 1/2 to 1/192 | documented |
| S13 | `quantize` | the quantize value | QUANT | 1/2 to 1/192 (1/192 = off) | documented |
| S14 | `swing` | the swing amount | SWING | swing; reset to 50 % when quantize changes | documented |
| S15 | `cassette` | cassette mode | CASSETTE ENABLE=ON | tape save, load and check; MIDI dumps | documented |
| S16 | `version` | the software version | 3+5+7 | | documented (service manual) |
| S17 | `empty.confirm` | PRESS < > TO EMPTY | ERASE+<+> | | documented |
| S18 | `ram.bad` | DATA MAY BE BAD, then PRESS < > TO CLEAR | power-on: no key | | documented |
| S19 | `datacheck` | SEQUENCE nnn BAD or SONG nn BAD, alternating with ERASE DELETES | power-on: no key | | documented |
| S20 | `diag.menu` | SELECT TEST 0-8 | power-on: no key | STEP lists the tests | documented (service manual) |
| S21 | `diag.display` | test 0: characters on every display | power-on: no key, 0 | | documented (service manual) |
| S22 | `diag.memory` | test 1: socket numbers, MEMORY OK or MEMORY nn ERROR | power-on: no key, 1 | | documented (service manual) |
| S23 | `diag.switch` | test 2: the name of each switch pressed | power-on: no key, 2 | | documented (service manual) |
| S24 | `diag.interrupt` | test 3: fast clicks | power-on: no key, 3 | | documented (service manual) |
| S25 | `diag.triggers` | test 4: all voices sounding | power-on: no key, 4 | 1–3 choose the variation | documented (service manual) |
| S26 | `diag.battery` | test 5: a prompt for RECORD (write) or COPY (check) | power-on: no key, 5 | | documented (service manual) |
| S27 | `diag.beep` | test 6: a beep | power-on: no key, 6 | | documented (service manual) |
| S28 | `diag.cassette` | test 7: the cassette routine | power-on: no key, 7 | | documented (service manual) |
| S29 | `diag.sync` | test 8: clicks with a sync tone | power-on: no key, 8 | | documented (service manual) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `seq.select` | memory good, program EPROMs fitted | none | documented |
| M2 | `off` | power-on: no key | `ram.bad` | the RAM check finds bad data | none | documented |
| M3 | `off` | power-on: no key | `datacheck` | a bad sequence or song is found | none | documented |
| M4 | `off` | power-on: no key | `diag.menu` | diagnostic EPROM in U18 | none | documented (service manual) |
| M5 | `off` | power-on: ERASE | `seq.select` | clears all memory and the edit parameters | none | documented |
| M6 | `ram.bad` | < and > together | `seq.select` | clears memory and the edit parameters | none | documented |
| M7 | `datacheck` | ERASE | same | deletes that item; the check goes on | none | documented |
| M8 | `datacheck` | any other key | `seq.select` | keeps it; the check goes on, then normal running | none | documented; the end state inferred |
| M9 | `seq.select` | PLAY | `seq.play` | | Start footswitch; Revision 4: MIDI Start with AUTO START on | documented |
| M10 | `seq.play` | PLAY | `seq.select` | | Start footswitch; Revision 4: MIDI Stop | documented |
| M11 | `seq.select` | RECORD+PLAY | `seq.record` | | none | documented |
| M12 | `seq.record` | PLAY | `seq.select` | | Start footswitch returns to Select Sequence | documented |
| M13 | `seq.record` | RECORD+PLAY | `seq.play` | punches out; again punches back in at the loop | none | documented |
| M14 | `seq.select` | STEP | `seq.step` | | none | documented |
| M15 | `seq.step` | STEP | `seq.select` | | none | inferred |
| M16 | `seq.select` | SONG | `song.select` | | none | documented |
| M17 | `song.select` | SONG | `seq.select` | | none | inferred |
| M18 | `song.select` | PLAY | `song.play` | | Start footswitch; Revision 4: MIDI Start | documented |
| M19 | `song.play` | PLAY | `song.select` | | Revision 4: MIDI Stop | documented |
| M20 | `song.play` | NEXT footswitch | same | vamps on the current part until pressed again | the socket | documented |
| M21 | `song.select` | EDIT | `song.edit` | stopped | none | documented |
| M22 | `song.edit` | PLAY | `song.play` | starts the song at the part shown | none | documented |
| M23 | `song.edit` | EDIT | `song.select` | | none | inferred |
| M24 | `seq.select`, `song.play` | EDIT | `edit.params` | | none | documented |
| M25 | `edit.params` | > | same | next parameter; a number jumps to it | none | documented |
| M26 | `edit.params` | EDIT | back | | none | inferred |
| M27 | `seq.select`, `song.select` | TEMPO | `tempo.show` | | none | documented |
| M28 | `tempo.show` | TEMPO | back | | none | inferred |
| M29 | `seq.select` | RECORD+TEMPO | `tempo.cue` | | none | documented |
| M30 | `tempo.cue` | TEMPO | `seq.select` | PLAY or RECORD start instead | none | documented |
| M31 | `seq.select` | LENGTH | `length` | | none | documented |
| M32 | `length` | LENGTH | `seq.select` | stores the new length; any other key leaves it unchanged | none | documented |
| M33 | `seq.select` | SIGN | `signature` | | none | documented |
| M34 | `signature` | SIGN | `seq.select` | | none | inferred |
| M35 | `seq.select` | QUANT | `quantize` | | none | documented |
| M36 | `quantize` | QUANT | `seq.select` | | none | inferred |
| M37 | `seq.select` | SWING | `swing` | | none | documented |
| M38 | `swing` | SWING | `seq.select` | | none | inferred |
| M39 | `seq.select` | CASSETTE ENABLE=ON | `cassette` | | none | documented |
| M40 | `cassette` | CASSETTE ENABLE=OFF | `seq.select` | the data check runs | none | documented |
| M41 | `cassette` | TEMPO | same | MIDI SEND ALL: the whole memory out of MIDI Out | none | documented |
| M42 | `cassette` | SIGN | same | sends one sequence (source, target, SIGN again) | none | documented |
| M43 | `cassette` | COPY | same | loads one sequence from tape | none | documented |
| M44 | `any` | 3+5+7 | `version` | | none | documented (service manual) |
| M45 | `version` | release 3, 5, 7 | back | | none | documented (service manual) |
| M46 | `seq.select` | ERASE+<+> | `empty.confirm` | | none | documented |
| M47 | `empty.confirm` | < and > together | `seq.select` | clears sequences and songs, keeps the edit parameters | none | documented |
| M48 | `seq.select` | ERASE+RECORD | same | first time erases the notes, second time deletes the sequence | none | documented |
| M49 | `diag.menu` | 0 | `diag.display` | | none | documented (service manual) |
| M50 | `diag.menu` | 1 | `diag.memory` | | none | documented (service manual) |
| M51 | `diag.menu` | 2 | `diag.switch` | | none | documented (service manual) |
| M52 | `diag.menu` | 3 | `diag.interrupt` | | none | documented (service manual) |
| M53 | `diag.menu` | 4 | `diag.triggers` | | none | documented (service manual) |
| M54 | `diag.menu` | 5 | `diag.battery` | | none | documented (service manual) |
| M55 | `diag.menu` | 6 | `diag.beep` | | none | documented (service manual) |
| M56 | `diag.menu` | 7 | `diag.cassette` | CASSETTE ENABLE on first | none | documented (service manual) |
| M57 | `diag.menu` | 8 | `diag.sync` | | none | documented (service manual) |
| M58 | `diag.display`, `diag.switch`, `diag.interrupt` | PLAY | `diag.menu` | | none | documented (service manual) |
| M59 | `diag.memory` | wait | `diag.menu` | after MEMORY OK; on an error, RECORD goes on | none | documented (service manual) |
| M60 | `diag.battery` | RECORD | same | writes the pattern; then switch off for 10 s | none | documented (service manual) |
| M61 | `diag.battery` | COPY | `diag.menu` | checks the pattern | none | documented (service manual) |
| M62 | `diag.cassette` | CASSETTE ENABLE=OFF | `diag.menu` | | none | documented (service manual) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the software version | `version` | read it while holding the keys | documented |
| T2 | Set the MIDI channels | `edit.params` | 16 and 17, change with STEP | documented |
| T3 | Follow MIDI clock | `edit.params` | 1 to MIDI CLOCK and 0 to AUTO START ON | documented |
| T4 | Map MIDI notes to drums | `edit.params` | 23: hold RECORD, play the bottom note; 22: hold a drum, play its note | documented |
| T5 | Back up the memory over MIDI | `cassette` | TEMPO | documented |
| T6 | Test a unit | `diag.menu` | fit the diagnostic EPROM in U18 first | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M5 | everything is erased, memory protect or not | documented |
| K2 | M6, M47 | memory is cleared | documented |
| K3 | M7, M48 | deletes a sequence or song, or its notes | documented |
| K4 | `cassette` | when a tape leader arrives, memory is cleared to make room; a received MIDI SEND ALL replaces all memory | documented |
| K5 | M41 | can't be stopped once started; a slave receiving it loses its memory | documented |
| K6 | `datacheck` | changing a bad sequence that was kept usually crashes the memory or locks up | documented |

## Remote navigation

No. Early units have no MIDI. On Revision 4, MIDI Start, Stop, clock and song select run the sequencer and notes
play drums, but nothing presses a key or reads the display back.

## Open questions

| ID | Question |
|---|---|
| Q1 | The owner's manual's cassette save, load and check keys, and the earlier software's edit parameters |
| Q2 | How each value page is left (the moves tagged inferred) |
| Q3 | Whether the diagnostic EPROM's test 4 and test 8 are left with PLAY |
| Q4 | Where the trigger and MIDI-only pages differ on Revision 3 |
