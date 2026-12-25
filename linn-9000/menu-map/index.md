# Linn 9000: menu map

The main screens, from the manual and the panel schematic; no unit was watched. Not complete: each option key opens a screen of its own, and their
fields are not mapped.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 18 pads | play a drum; velocity and pressure | trigger inputs; MIDI notes | documented |
| C2 | PLAY, STOP, RECORD | transport; STOP also leads home | footswitches; with 6.62 MIDI start and stop | documented; code |
| C3 | FORWARD, REWIND, LOCATE | place in the sequence | none | documented |
| C4 | DRUMS, SYNTH | which kind of sequence is in hand | none | documented |
| C5 | SELECT SEQUENCE, CREATE SONG, SCREEN EDIT | main screens | none | documented |
| C6 | about 30 option keys (MIDI PARAMETERS, TUNE DRUMS, TIMING CORRECTION and so on) | open one option each | none | documented |
| C7 | 0–9, arrows, ALPHA, ENTER | fill in a screen | none | documented |
| C8 | CANCEL CURRENT OPERATION, HELP! | leave; explain | none | documented |
| C9 | REPEAT, ERASE, TAP TEMPO, CLICK | while playing or recording | none | documented |
| C10 | Sliders, pan pots | the mix, read by the processor | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> home: power
    home --> playing: PLAY
    playing --> home: STOP
    home --> recording: RECORD+PLAY
    recording --> home: STOP
    home --> option: an option key
    option --> home: STOP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `home` | Select Sequence: number, title, bar | (home) | the sequence | documented |
| S2 | `playing` | the bar counts | PLAY | the mix | documented |
| S3 | `recording` | the bar counts, clicks | RECORD+PLAY | notes; ERASE with a pad rubs it out | documented |
| S4 | `option.midi` | MIDI Parameters | MIDI PARAMETERS | echo, bend, sustain, aftertouch, modulation, presets | documented; code |
| S5 | `option.storage` | the disk or cassette menu | DISK/CASSETTE STORAGE | save, load, erase, format | documented; code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `home` | | none | documented |
| M2 | `off` | power with RECORD+ERASE held | `home` | all memory is cleared | none | documented |
| M3 | `home` | PLAY | `playing` | | footswitch; MIDI start (6.62) | documented; code |
| M4 | `playing` | STOP | `home` | | footswitch; MIDI stop (6.62) | documented; code |
| M5 | `home` | RECORD+PLAY | `recording` | | none | documented |
| M6 | `recording` | STOP | `home` | | footswitch | documented |
| M7 | `home` | MIDI PARAMETERS | `option.midi` | | none | documented |
| M8 | `option.midi` | STOP | `home` | | none | documented |
| M9 | `home` | DISK/CASSETTE STORAGE | `option.storage` | | none | documented |
| M10 | `option.storage` | STOP | `home` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the free memory | `home` | MEMORY STATUS | documented |
| T2 | Play a synthesiser through the 9000 | `option.midi` | switch Echo on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | all sequences and settings are erased | documented |
| K2 | `option.storage`, format and erase | what is on the disk is lost | code (the menu text) |

## Remote navigation

No. MIDI plays notes and, with 6.62, starts and stops; no message presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The fields of the other option screens |
