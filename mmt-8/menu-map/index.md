# Alesis MMT-8: menu map

For software 1.0x–1.11, from Alesis's MMT-8 instruction manual ([ManualsLib](https://www.manualslib.com/manual/207506/Alesis-Mmt-8.html)),
the service manual ([ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html)) and two 1988 reviews; button
names as listed by the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp). Complete at
the level of the modes and the held-key pages (clock, click, filter, tape); the record, step edit and song edit
screens are summarised. Most function keys show their page while held, and PAGE UP / PAGE DOWN step through it.
Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PART, SONG, EDIT | part mode, song mode, edit of the current part or song; each has an LED | none | documented |
| C2 | PLAY, STOP/CONTINUE, RECORD, `<<`, `>>` | transport; `<<` and `>>` rewind and fast-forward, and with a typed number locate to a beat (1.09 on) | MIDI Start, Stop, Continue, with clock source MIDI & INTERNAL | documented |
| C3 | TRACK 1–8 | mute or play a track; with RECORD held, choose the record track | none | documented |
| C4 | LOOP, MIDI ECHO | on/off, each with an LED | none | documented |
| C5 | TEMPO, LENGTH, QUANT, TRANS, NAME, MERGE, MIDI CHAN | part functions, held to show their page | none | documented |
| C6 | COPY, ERASE | copy or erase parts, tracks, songs or selected data | none | documented |
| C7 | CLOCK, CLICK, MIDI FILTER, TAPE | global pages, held, stepped with PAGE UP / PAGE DOWN | none | documented |
| C8 | Keypad 0–9, `+`, `-`, PAGE UP, PAGE DOWN | numbers and values; page steps | none | documented |
| C9 | Display | 2 lines of 16 characters, backlit | none | reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| C10 | Footswitch | start and stop | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> part: power-on
    off --> diag: power-on LOOP+QUANT
    diag --> part: all tests pass
    part --> song: SONG
    song --> part: PART
    part --> edit_part: EDIT
    song --> edit_song: EDIT
    part --> func: function key held
    part --> clock: CLOCK held
    part --> metronome: CLICK held
    part --> filter: MIDI FILTER held
    part --> tape: TAPE held
    part --> recording: RECORD, PLAY
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `part` | the part number and name | (home) | play; track mutes | documented; that it is the start state inferred |
| S2 | `song` | the song number | SONG | play; track mutes | documented |
| S3 | `edit-part` | each event of the part in turn: time, note, velocity, length, channel | EDIT | move, change, erase or add events | documented |
| S4 | `edit-song` | song, step and part number | SONG, EDIT | the part, transpose and tracks of each step | documented |
| S5 | `recording` | the beat count, RECORD lit | RECORD+TRACK 1 then PLAY | | documented |
| S6 | `func.tempo` | the tempo | TEMPO held | tempo | documented |
| S7 | `func.length` | the part length in beats | LENGTH held | change the length, at the end or the top | documented |
| S8 | `func.memory` | the memory left | RECORD+LENGTH | | documented |
| S9 | `func.quant` | the quantize value | QUANT held | 1/2 to 1/64 with triplets; note start, end, both, keep duration | documented; the modes reported ([Sound On Sound, Jan 1988](https://www.muzines.co.uk/articles/alesis-mmt-8-midi-recorder/3459)) |
| S10 | `func.trans` | the transpose amount | TRANS held | transpose tracks | documented |
| S11 | `func.name` | the name | NAME held | 14 characters | documented |
| S12 | `func.merge` | a merge prompt | MERGE held | merge tracks | documented |
| S13 | `func.midi-chan` | a track's channel | MIDI CHAN held | channel per track for this part | documented |
| S14 | `func.copy` | a copy prompt | COPY held | part, track, song or selected data | documented |
| S15 | `func.erase` | an erase prompt | ERASE held | part, track, song or selected data | documented |
| S16 | `clock.source` | clock page 1 | CLOCK held | 1 MIDI & INTERNAL, 2 INTERNAL ONLY, 3 TAPE SYNC | documented |
| S17 | `clock.out` | clock page 2 | CLOCK held, PAGE DOWN | MIDI clock out | documented; which page key inferred |
| S18 | `clock.auto-start` | clock page 3 | CLOCK held, PAGE DOWN x2 | AUTO START | documented that there are three pages; the third's subject inferred |
| S19 | `metronome.value` | the click value | CLICK held | 1/2 to 1/64, keypad 0–9 | documented |
| S20 | `metronome.record` | record click | CLICK held, PAGE DOWN | on/off | documented; which page key inferred |
| S21 | `metronome.play` | play click and count-in | CLICK held, PAGE DOWN x2 | on/off; count-in 0–99 beats | documented |
| S22 | `filter.notes` | a filter page | MIDI FILTER held | `+` on, `-` off | documented; order reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| S23 | `filter.bend` | a filter page | MIDI FILTER held, PAGE DOWN | on/off | reported |
| S24 | `filter.aftertouch` | a filter page | MIDI FILTER held, PAGE DOWN x2 | on/off | reported |
| S25 | `filter.controllers` | a filter page | MIDI FILTER held, PAGE DOWN x3 | on/off | reported |
| S26 | `filter.program` | a filter page | MIDI FILTER held, PAGE DOWN x4 | on/off | reported |
| S27 | `filter.sysex` | a filter page | MIDI FILTER held, PAGE DOWN x5 | on/off | reported |
| S28 | `filter.channel` | the channel to record | MIDI FILTER held, PAGE DOWN x6 | ALL (00) or 1–16 | documented (the last page) |
| S29 | `tape.save` | save all to tape | TAPE held | RECORD starts | documented |
| S30 | `tape.midi-dump` | send all parts and songs out MIDI | TAPE held, PAGE DOWN | RECORD sends | documented |
| S31 | `tape.verify` | verify tape | TAPE held, PAGE UP | RECORD starts | documented; the order inferred |
| S32 | `tape.load-all` | load all parts and songs | TAPE held, PAGE UP x2 | RECORD starts | documented; the order inferred |
| S33 | `tape.load-part` | load one part | TAPE held, PAGE UP x3 | keypad picks the part | documented; the order inferred |
| S34 | `tape.load-song` | load one song | TAPE held, PAGE UP x4 | keypad picks the song | documented; the order inferred |
| S35 | `diag` | factory self test: MMT8 DIAGNOSTICS, then RAM, EPROM, LED TEST, MIDI IN/OUT TEST and TAPE IN/OUT TEST in turn, each with an OK or ERROR line; an error stays on screen | power-on: LOOP+QUANT | | the screens and order code ([boot-and-firmware.md](https://wiki.jamtronix.com/mmt-8/boot-and-firmware/index.md#self-test)); the keys reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#if-something-goes-wrong), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `part` | | none | inferred |
| M2 | `off` | power-on: ERASE+PAGE UP+PAGE DOWN | `part` | memory cleared | none | documented |
| M3 | `off` | power-on: LOOP+QUANT | `diag` | | none | reported; a two-key combination in the reset code (code) |
| M32 | `diag` | every test passes | `part` | memory initialised | none | code |
| M4 | `part`, `edit-part` | SONG | `song` | | none | documented |
| M5 | `song`, `edit-song` | PART | `part` | | none | documented |
| M6 | `part` | EDIT | `edit-part` | the part is not empty (1.11) | none | documented |
| M7 | `song` | EDIT | `edit-song` | | none | documented |
| M8 | `part` | RECORD+TRACK 1 then PLAY | `recording` | after the count-in | none | documented |
| M9 | `recording` | STOP/CONTINUE | `part` | | MIDI Stop | documented |
| M10 | `part`, `song` | TEMPO held | `func.tempo` | | none | documented |
| M11 | `part` | LENGTH held | `func.length` | | none | documented |
| M12 | `part`, `song` | RECORD+LENGTH | `func.memory` | | none | documented |
| M13 | `part` | QUANT held | `func.quant` | | none | documented |
| M14 | `part` | TRANS held | `func.trans` | | none | documented |
| M15 | `part`, `song` | NAME held | `func.name` | | none | documented |
| M16 | `part` | MERGE held | `func.merge` | | none | documented |
| M17 | `part` | MIDI CHAN held | `func.midi-chan` | | none | documented |
| M18 | `part`, `song` | COPY held | `func.copy` | | none | documented |
| M19 | `part`, `song` | ERASE held | `func.erase` | | none | documented |
| M20 | `part`, `song` | CLOCK held | `clock.source` | | none | documented |
| M21 | `part`, `song` | CLICK held | `metronome.value` | | none | documented |
| M22 | `part`, `song` | MIDI FILTER held | `filter.notes` | | none | documented |
| M23 | `part`, `song` | TAPE held | `tape.save` | stopped | none | documented |
| M24 | `clock.*`, `metronome.*`, `filter.*` | PAGE DOWN | next | key still held | none | documented |
| M25 | `clock.*`, `metronome.*`, `filter.*` | PAGE UP | prev | key still held | none | documented |
| M26 | `tape.save` | PAGE DOWN | `tape.midi-dump` | TAPE held | none | documented |
| M27 | `tape.midi-dump` | PAGE UP | `tape.save` | TAPE held | none | inferred |
| M28 | `tape.save` | PAGE UP | `tape.verify` | TAPE held | none | inferred |
| M29 | `tape.verify`, `tape.load-all`, `tape.load-part` | PAGE UP | next | TAPE held | none | inferred |
| M30 | `tape.*` | RECORD | same | starts the save, verify, load or dump shown; STOP/CONTINUE aborts | none | documented |
| M31 | `func.*`, `clock.*`, `metronome.*`, `filter.*`, `tape.*` | release the key | back | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `tape.midi-dump` | RECORD; the computer records the SysEx | documented |
| T2 | Restore from a computer | `part` | send the dump; it replaces memory without asking, and after a memory clear send it twice | documented; the second send reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#saving-and-loading-songs)) |
| T3 | Follow another sequencer | `clock.source` | 1 (MIDI & INTERNAL) | documented |
| T4 | Record SysEx or aftertouch | `filter.sysex` or `filter.aftertouch` | `+`; both are off by default | documented |
| T5 | See free memory | `func.memory` | | documented |
| T6 | Jump to a beat | `part` | hold `<<` or `>>` and type the beat (1.09 on) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases all parts, songs and settings | documented |
| K2 | `func.erase` | erases a part, track, song or selected data | documented |
| K3 | M30, on the load-all page | replaces memory with the tape's contents | documented |
| K4 | any state, a SysEx dump arriving | replaces memory without asking | documented |
| K5 | `diag` | the RAM test writes over all of memory; the unit then starts with memory initialised | code |

## Remote navigation

No. The stock software answers no message that presses a key or reads the display; MIDI only runs the transport
(Start, Stop, Continue, song position) and loads a dump. [SLOP-8](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#remote-control-over-midi)
adds part, track and transport control by notes and program changes on one channel, but still no key presses or
display read. The [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) emulator can press keys and read the LCD in a
simulated unit, which is the practical way to script the stock panel (reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | The order of the tape pages after verify, and whether PAGE DOWN from the dump page wraps |
| Q2 | The subject of the third clock page |
| Q4 | Whether the filter order in the review matches every version |
