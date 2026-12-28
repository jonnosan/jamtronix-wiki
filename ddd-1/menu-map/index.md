# Korg DDD-1: menu map

From Korg's DDD-1 owner's manual ([Korg download](https://www.korg.com/us/support/download/manual/1/345/3700/)): its function
matrix, MIDI pages, data-transfer pages and system reset. Complete at the level of the six modes and their functions;
what each function's own prompts do is summarised under "Set here". Nothing was watched on a unit, and no program
version is named in the manual.

The panel is a matrix: one of six MODE SELECT keys picks a column, one of eight FUNCTION SELECT keys (f-1 to f-8) a
row, and the matrix printed on the panel names each crossing. A blank crossing does nothing.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 14 instrument keys (pads), velocity sensitive | play voices; choose an instrument on setting pages | notes 25–71 | documented |
| C2 | MODE SELECT 1–6 | pick the mode; the function returns to f-1 | none | documented |
| C3 | FUNCTION SELECT f-1 to f-8 | pick the function within the mode | none | documented |
| C4 | START, STOP/RESET, REC/ENTER, TAP TEMPO | transport, record, confirm, tempo | MIDI Start, Stop, Continue | documented |
| C5 | ROLL, FLAM | rolls and flams while recording | none | documented |
| C6 | Ten-key, +1/YES, −1/NO, cursor keys | values and answers | none | documented |
| C7 | Data slider, volume slider, input level slider | values, level, sampling input | none | documented |
| C8 | Display | 2 lines of 16 characters, backlit | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> play: power-on +1/YES + -1/NO (reset)
    play --> edit: MODE SELECT 2
    play --> song: MODE SELECT 3
    play --> inst: MODE SELECT 4
    play --> system: MODE SELECT 5
    play --> transfer: MODE SELECT 6
    edit --> play: MODE SELECT 1
    song --> play: MODE SELECT 1
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.pattern-select` | PATTERN PLAY/RECORD lit, function PATTERN SELECT | (home) | pattern 00–99 | documented; that it is the start state inferred |
| S2 | `play.time-signature` | PATTERN PLAY/RECORD mode, function TIME SIGNATURE | MODE SELECT 1, f-2 |  | documented |
| S3 | `play.bars` | PATTERN PLAY/RECORD mode, function NUMBER OF BARS | MODE SELECT 1, f-3 | 1–99 | documented |
| S4 | `play.resolution` | PATTERN PLAY/RECORD mode, function RESOLUTION | MODE SELECT 1, f-4 | 1/4 to 1/32 triplet, HIGH (1/96) | documented |
| S5 | `play.roll-flam` | PATTERN PLAY/RECORD mode, function ROLL/FLAM | MODE SELECT 1, f-5 |  | documented |
| S6 | `play.seq-parameter` | PATTERN PLAY/RECORD mode, function SEQ PARAMETER | MODE SELECT 1, f-6 | tune, decay, dynamics per step | documented |
| S7 | `play.tempo` | PATTERN PLAY/RECORD mode, function TEMPO | MODE SELECT 1, f-7 | 40–250 | documented |
| S8 | `play.erase` | PATTERN PLAY/RECORD mode, function ERASE | MODE SELECT 1, f-8 |  | documented |
| S9 | `edit.pattern-select` | PATTERN EDIT mode, function PATTERN SELECT | MODE SELECT 2 |  | documented |
| S10 | `edit.swing` | PATTERN EDIT mode, function SWING | MODE SELECT 2, f-2 | 50–88 % | documented |
| S11 | `edit.copy` | PATTERN EDIT mode, function COPY | MODE SELECT 2, f-3 |  | documented |
| S12 | `edit.append` | PATTERN EDIT mode, function APPEND | MODE SELECT 2, f-4 |  | documented |
| S13 | `edit.memory` | PATTERN EDIT mode, function AVAILABLE MEMORY | MODE SELECT 2, f-7 |  | documented |
| S14 | `edit.clear` | PATTERN EDIT mode, function CLEAR | MODE SELECT 2, f-8 |  | documented |
| S15 | `song.song-select` | SONG PLAY/EDIT mode, function SONG SELECT | MODE SELECT 3 | song 0–9 | documented |
| S16 | `song.create` | SONG PLAY/EDIT mode, function CREATE | MODE SELECT 3, f-2 | parts | documented |
| S17 | `song.repeat` | SONG PLAY/EDIT mode, function REPEAT | MODE SELECT 3, f-3 |  | documented |
| S18 | `song.tempo-change` | SONG PLAY/EDIT mode, function TEMPO CHANGE | MODE SELECT 3, f-4 |  | documented |
| S19 | `song.insert` | SONG PLAY/EDIT mode, function INSERT | MODE SELECT 3, f-5 |  | documented |
| S20 | `song.delete` | SONG PLAY/EDIT mode, function DELETE | MODE SELECT 3, f-6 |  | documented |
| S21 | `song.tempo` | SONG PLAY/EDIT mode, function TEMPO | MODE SELECT 3, f-7 |  | documented |
| S22 | `song.clear` | SONG PLAY/EDIT mode, function CLEAR | MODE SELECT 3, f-8 |  | documented |
| S23 | `inst.setting-select` | INST SETTING mode, function SETTING SELECT | MODE SELECT 4 | setting 0–5 | documented |
| S24 | `inst.touch-sens` | INST SETTING mode, function TOUCH SENS | MODE SELECT 4, f-2 | 0–9 | documented |
| S25 | `inst.total-tune` | INST SETTING mode, function TOTAL TUNE | MODE SELECT 4, f-3 | 0–127 | documented |
| S26 | `inst.total-decay` | INST SETTING mode, function TOTAL DECAY | MODE SELECT 4, f-4 | 0–15 | documented |
| S27 | `inst.output-level` | INST SETTING mode, function OUTPUT LEVEL | MODE SELECT 4, f-5 | 0–15 | documented |
| S28 | `inst.output-assign` | INST SETTING mode, function OUTPUT ASSIGN | MODE SELECT 4, f-6 | outputs 1–6, pan | documented |
| S29 | `inst.inst-assign` | INST SETTING mode, function INST ASSIGN | MODE SELECT 4, f-7 | sound per key, assign mode | documented |
| S30 | `system.metronome` | SYSTEM SETTING mode, function METRONOME | MODE SELECT 5 | click value | documented |
| S31 | `system.trigger-assign` | SYSTEM SETTING mode, function TRIGGER ASSIGN | MODE SELECT 5, f-2 |  | documented |
| S32 | `system.clock` | SYSTEM SETTING mode, function CLOCK | MODE SELECT 5, f-3 | INT, MIDI, TAPE | documented |
| S33 | `system.midi-receive` | SYSTEM SETTING mode, function MIDI RECEIVE | MODE SELECT 5, f-4 | channel 1–16, omni | documented |
| S34 | `system.midi-transmit` | SYSTEM SETTING mode, function MIDI TRANSMIT | MODE SELECT 5, f-5 | channel per key | documented |
| S35 | `system.sampling-set` | SYSTEM SETTING mode, function SAMPLING SET | MODE SELECT 5, f-6 | DSB-1 | documented |
| S36 | `transfer.ram-card` | DATA TRANSFER mode, function RAM CARD | MODE SELECT 6 | save, verify, load | documented |
| S37 | `transfer.tape` | DATA TRANSFER mode, function TAPE | MODE SELECT 6, f-2 | save, verify, load | documented |
| S38 | `transfer.midi` | DATA TRANSFER mode, function MIDI | MODE SELECT 6, f-3 | SysEx save, load, device ID | documented |
| S39 | `transfer.rom-card-check` | DATA TRANSFER mode, function ROM CARD CHECK | MODE SELECT 6, f-8 |  | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play.pattern-select` | | none | inferred |
| M2 | `off` | power-on: +1/YES+-1/NO | `play.pattern-select` | SYSTEM RESET: memory erased | none | documented |
| M3 | any | MODE SELECT 1 | `play.pattern-select` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M4 | `play.*` | f-2 | `play.time-signature` | | none | documented |
| M5 | `play.*` | f-3 | `play.bars` | | none | documented |
| M6 | `play.*` | f-4 | `play.resolution` | | none | documented |
| M7 | `play.*` | f-5 | `play.roll-flam` | | none | documented |
| M8 | `play.*` | f-6 | `play.seq-parameter` | | none | documented |
| M9 | `play.*` | f-7 | `play.tempo` | | none | documented |
| M10 | `play.*` | f-8 | `play.erase` | | none | documented |
| M11 | `play.*` | f-1 | `play.pattern-select` | | none | documented |
| M12 | any | MODE SELECT 2 | `edit.pattern-select` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M13 | `edit.*` | f-2 | `edit.swing` | | none | documented |
| M14 | `edit.*` | f-3 | `edit.copy` | | none | documented |
| M15 | `edit.*` | f-4 | `edit.append` | | none | documented |
| M16 | `edit.*` | f-7 | `edit.memory` | | none | documented |
| M17 | `edit.*` | f-8 | `edit.clear` | | none | documented |
| M18 | `edit.*` | f-1 | `edit.pattern-select` | | none | documented |
| M19 | any | MODE SELECT 3 | `song.song-select` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M20 | `song.*` | f-2 | `song.create` | | none | documented |
| M21 | `song.*` | f-3 | `song.repeat` | | none | documented |
| M22 | `song.*` | f-4 | `song.tempo-change` | | none | documented |
| M23 | `song.*` | f-5 | `song.insert` | | none | documented |
| M24 | `song.*` | f-6 | `song.delete` | | none | documented |
| M25 | `song.*` | f-7 | `song.tempo` | | none | documented |
| M26 | `song.*` | f-8 | `song.clear` | | none | documented |
| M27 | `song.*` | f-1 | `song.song-select` | | song select, stopped | documented |
| M28 | any | MODE SELECT 4 | `inst.setting-select` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M29 | `inst.*` | f-2 | `inst.touch-sens` | | none | documented |
| M30 | `inst.*` | f-3 | `inst.total-tune` | | none | documented |
| M31 | `inst.*` | f-4 | `inst.total-decay` | | none | documented |
| M32 | `inst.*` | f-5 | `inst.output-level` | | none | documented |
| M33 | `inst.*` | f-6 | `inst.output-assign` | | none | documented |
| M34 | `inst.*` | f-7 | `inst.inst-assign` | | none | documented |
| M35 | `inst.*` | f-1 | `inst.setting-select` | | program change 0–5 | documented |
| M36 | any | MODE SELECT 5 | `system.metronome` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M37 | `system.*` | f-2 | `system.trigger-assign` | | none | documented |
| M38 | `system.*` | f-3 | `system.clock` | | none | documented |
| M39 | `system.*` | f-4 | `system.midi-receive` | | none | documented |
| M40 | `system.*` | f-5 | `system.midi-transmit` | | none | documented |
| M41 | `system.*` | f-6 | `system.sampling-set` | | none | documented |
| M42 | `system.*` | f-1 | `system.metronome` | | none | documented |
| M43 | any | MODE SELECT 6 | `transfer.ram-card` | the mode key's LED lights and the function returns to f-1 | none | documented |
| M44 | `transfer.*` | f-2 | `transfer.tape` | | none | documented |
| M45 | `transfer.*` | f-3 | `transfer.midi` | | none | documented |
| M46 | `transfer.*` | f-8 | `transfer.rom-card-check` | | none | documented |
| M47 | `transfer.*` | f-1 | `transfer.ram-card` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `transfer.midi` | choose SAVE, or send the dump request `F0 42 30 12 10 F7` while here | documented |
| T2 | Restore from a computer | `transfer.midi` | choose LOAD, then send the dump | documented |
| T3 | Back up to a RAM card | `transfer.ram-card` | SAVE, then VERIFY | documented |
| T4 | Set the receive channel | `system.midi-receive` | 1–16, omni on or off | documented |
| T5 | Give each key its own transmit channel | `system.midi-transmit` | pick a key, set its channel | documented |
| T6 | Check the cards | `transfer.rom-card-check` | read the result | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases all patterns, songs and instrument settings | documented |
| K2 | `play.erase`, `edit.clear`, `song.clear` | erase notes, patterns or songs | documented |
| K3 | `transfer.ram-card`, `transfer.tape`, `transfer.midi` | a LOAD replaces internal memory | documented |

## Remote navigation

No. MIDI plays the instruments, picks an instrument setting (program change 0–5, only in INST SETTING), selects songs
and positions while stopped in SONG SELECT, and moves whole memory by SysEx; nothing presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The screens inside each function: the manual describes them, but they are not listed state by state here |
| Q2 | Whether the unit really starts in PATTERN PLAY/RECORD at f-1 |
| Q3 | What the DDD-5's panel adds (presets, intro, ending) and how it differs |
