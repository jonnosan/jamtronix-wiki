# Kawai Q-80: menu map

For the original Q-80, from Kawai's [owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html) (1989):
the panel (pp. 17–22), the function table (p. 27), the System, Data Dump and Disk chapters and the menu headings
(pp. 201–203). Pages only: the 16 command menus and the functions of SYSTEM, DATA DUMP and DISK; the edit, record and
event-edit functions are listed but not mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | COMMAND SELECT: CHORD, NOTE DELETE, TIE, REST | each picks one column of the 4 × 4 command grid; pressing again moves its LED down one row. In step record they enter chords, delete notes, ties and rests | none | documented |
| C2 | SELECT (red) | moves the TRACK LEDs between the four rows of the track grid | none | documented |
| C3 | TRACK/NOTE SELECT, 8 keys | with SELECT, turn tracks 1–32 on or off or pick record tracks; note values in step record | none | documented |
| C4 | Increment dial | picks the function inside a command, and changes values | none | documented |
| C5 | CURSOR, STEP BACK | move between fields; both together show the memory left | none | documented |
| C6 | RESET/DELETE, REW/REPLACE, FWD/INSERT | back to the top of the song, bar by bar; delete, replace and insert in editing | Song Position Pointer, as slave | documented |
| C7 | REC, STOP/CANCEL, PLAY/ENTER | transport; STOP and PLAY also answer no and yes on every prompt | Start, Stop, Continue, as slave | documented |
| C8 | EJECT | ejects the disk | none | documented |
| C9 | Display | 2 lines of 16 characters | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> song: power-on
    song --> punch: CHORD
    song --> edit: CHORD x2 or x3
    song --> motif: NOTE DELETE
    song --> track: TIE
    song --> monitor: REST
    monitor --> system: REST
    system --> dump: REST
    dump --> disk: REST
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `song.select` | `PLAY-SNG01`, tempo, song name, time signature | (home) | song 01–10 with the dial; tracks on and off | documented; that it is the start page inferred |
| S2 | `song.locate` | track, bar and beat counter | FWD | bar with REW and FWD | documented |
| S3 | `song.play` | `PLAY-SNGnn` and the running bar | PLAY | tempo with the dial | documented |
| S4 | `song.real-rec` | `REAL-SNGnn` | REC | record tracks, tempo; PLAY starts after a count-in | documented |
| S5 | `song.chain` | `PLAY-CHAIN` | turn dial left past 01 | ten chain steps, repeat on or off | documented |
| S6 | `punch` | punch in/out pages | CHORD | real-time, footswitch or step punch | documented |
| S7 | `edit.bar-track` | bar edit for a track | CHORD x2 | 14 functions by the dial: delete, insert, erase, mix, copy, transpose, move, quantize, note split, note shift, velocity, gate time, make motif, event extract | documented |
| S8 | `edit.event-track` | event edit for a track | CHORD x3 | note, control change, mode, program change, pressure, bend, SysEx events | documented |
| S9 | `motif.select` | motif select and play | NOTE DELETE | motif 00–99; real-time and step record | documented |
| S10 | `motif.copy` | motif copy | NOTE DELETE x2 | | documented |
| S11 | `edit.bar-motif` | bar edit for a motif | NOTE DELETE x3 | 12 functions | documented |
| S12 | `edit.event-motif` | event edit for a motif | NOTE DELETE x4 | | documented |
| S13 | `track.ch` | `TRACK CH 01-16` and the channel of each | TIE | channel per track | documented |
| S14 | `track.repeat` | `REPEAT 01-16`, R under looped tracks | TIE x2 | loop per track | documented |
| S15 | `track.tempo` | `TEMPO TRACK` | TIE x3 | on or off, which track holds the tempo changes | documented |
| S16 | `track.open-motif` | open motif | TIE x4 | | documented |
| S17 | `monitor` | `MONITOR Input` and the channels being received | REST | | documented |
| S18 | `system.channel` | `SYSTEM CHANNEL` | REST x2 | motif record channel | documented |
| S19 | `system.clock` | `SYSTEM CLOCK` | REST x2, turn dial right | INT, MIDI or TAPE | documented |
| S20 | `system.metronome` | the metronome | REST x2, turn dial right x2 | when it sounds | documented |
| S21 | `system.rec-data` | `SYSTEM REC DATA` | REST x2, turn dial right x3 | velocity, pressure, bend, all controls, exclusive, one control | documented |
| S22 | `system.echo` | `SYSTEM ECHO` | REST x2, turn dial right x4 | OFF, THRU or REC | documented |
| S23 | `system.pedal` | `SYSTEM PEDAL` | REST x2, turn dial right x5 | START/STOP, CONT/STOP or PUNCH IN/OUT | documented |
| S24 | `system.step` | step function | REST x2, turn dial right x6 | step record options | documented |
| S25 | `system.protect` | `SYSTEM PROTECT` | REST x2, turn dial right x7 | memory protect on or off | documented |
| S26 | `dump.transmit` | `DUMP TRANSMIT` | REST x3 | data file 01–10, track 01–16 | documented |
| S27 | `dump.receive` | `DUMP RECEIVE` | REST x3, turn dial right | file, track, first block; `Ready` while waiting | documented |
| S28 | `dump.delete` | `DUMP DELETE` | REST x3, turn dial right x2 | file, track or all, block or all | documented |
| S29 | `disk.load` | `DISK LOAD` | REST x4 | destination song, then the file | documented |
| S30 | `disk.save` | the internal song or data file to save | REST x4, turn dial right | | documented |
| S31 | `disk.delete` | `DELETE SONG` or data | REST x4, turn dial right x2 | | documented |
| S32 | `disk.format` | format | REST x4, turn dial right x3 | | documented; the page's text not read |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `song.select` | | none | inferred |
| M2 | `off` | power-on: SELECT | `song.select` | reset | none | documented ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); the page after it inferred |
| M3 | `song.select` | FWD | `song.locate` | | Song Position Pointer as slave | documented |
| M4 | `song.select`, `song.locate` | PLAY | `song.play` | CLOCK on INT | Start as slave | documented |
| M5 | `song.play`, `song.real-rec` | STOP | `song.select` | then RESET for the top of the song | Stop as slave | documented; the page after it inferred |
| M6 | `song.select` | REC | `song.real-rec` | memory protect off | none | documented |
| M7 | `song.select` | turn dial left past 01 | `song.chain` | cursor on the song number | none | documented |
| M8 | `song.select`, `song.locate`, `song.chain` | CHORD | `punch` | | none | documented |
| M9 | `punch` | CHORD | `edit.bar-track` | | none | documented |
| M10 | `edit.bar-track` | CHORD | `edit.event-track` | | none | documented |
| M11 | `edit.event-track` | CHORD | `song.select` | | none | inferred |
| M12 | `motif.*`, `edit.bar-motif`, `edit.event-motif`, `track.*`, `monitor`, `system.*`, `dump.*`, `disk.*` | CHORD | `song.select` | | none | documented |
| M13 | `song.*`, `punch`, `edit.bar-track`, `edit.event-track`, `track.*`, `monitor`, `system.*`, `dump.*`, `disk.*` | NOTE DELETE | `motif.select` | | none | documented |
| M14 | `motif.select` | NOTE DELETE | `motif.copy` | | none | documented |
| M15 | `motif.copy` | NOTE DELETE | `edit.bar-motif` | | none | documented |
| M16 | `edit.bar-motif` | NOTE DELETE | `edit.event-motif` | | none | documented |
| M17 | `song.*`, `punch`, `edit.*`, `motif.*`, `monitor`, `system.*`, `dump.*`, `disk.*` | TIE | `track.ch` | | none | documented |
| M18 | `track.ch` | TIE | `track.repeat` | | none | documented |
| M19 | `track.repeat` | TIE | `track.tempo` | | none | documented |
| M20 | `track.tempo` | TIE | `track.open-motif` | | none | documented |
| M21 | `song.*`, `punch`, `edit.*`, `motif.*`, `track.*` | REST | `monitor` | | none | documented |
| M22 | `monitor` | REST | `system.channel` | | none | documented |
| M23 | `system.*` | REST | `dump.transmit` | | none | documented |
| M24 | `dump.*` | REST | `disk.load` | | none | documented |
| M25 | `system.*`, `dump.*`, `disk.*` | turn dial right | next | function order from the manual's function table | none | documented |
| M26 | `system.*`, `dump.*`, `disk.*` | turn dial left | prev | | none | documented |
| M27 | `system.*`, `dump.*`, `disk.*` | PLAY/ENTER | same | opens the function shown; ENTER again carries it out after `Sure?` | none | documented |
| M28 | `dump.delete`, `disk.delete`, `disk.format` | PLAY/ENTER | same | erases after `Sure?` | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store a synth's patches | `dump.receive` | ENTER, start the synth's dump; the block number steps on per message | documented |
| T2 | Send them back | `dump.transmit` | choose file and track, ENTER | documented |
| T3 | Back up a song | `disk.save` | name the song first; ENTER, ENTER | documented |
| T4 | Follow another sequencer | `system.clock` | MIDI; PLAY then waits for Start | documented |
| T5 | Record from another sequencer in one pass | `track.ch` | give each track the source's channel, CLOCK to MIDI, REC | documented |
| T6 | See memory left | any | CURSOR + STEP BACK together; units of about 60 notes | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | resets the unit; what it clears is not stated | documented; the loss inferred |
| K2 | M28, `dump.delete`, `disk.delete`, `disk.format` | erase data files, disk files or the whole disk after one `Sure?` | documented |
| K3 | `disk.load` | replaces the destination song in memory | documented |
| K4 | `edit.bar-track` | ERASE and DELETE remove bars or whole tracks | documented |

## Remote navigation

No. Nothing documented presses keys or reads the display. With CLOCK set to MIDI, Start, Stop, Continue, Song Position
and Song Select drive the transport and pick songs ([midi-documented.md](https://wiki.jamtronix.com/q-80/midi-documented/index.md#system-messages)), but the
pages above are for hands only.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a COMMAND SELECT key wraps from the bottom row to the top, and what it does first when its column is already lit |
| Q2 | The order of the System functions on the dial: the function table's order is used here |
| Q3 | Where step recording starts from the Song menu |
| Q4 | The format page's prompts, and whether a Q-80 disk can be read by a PC |
