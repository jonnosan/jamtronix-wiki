# Quasimidi Rave-O-Lution 309: menu map

For the first OS as Quasimidi's German manual (1997) describes it; OS 2.0 and later, and the expansions, add pages
that are not mapped. The menus are mapped to the level of their pages; where the manual skips a page (WRITE pages 4 and
6) the row is missing. Nothing was seen on a unit. The F key under a bracketed label on the display chooses it: the
manual names F1 and F3 for two-choice pages, and F1 to F3 for three.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, STOP, RECORD | run and stop the sequencer; RECORD opens the record choice; PLAY again in a song freezes the pattern | none (MIDI start and stop when synced) | documented |
| C2 | EDIT | opens the edit choice, four pages | none | documented |
| C3 | WRITE (also labelled DUMP) | opens the store, initialise and dump pages | none | documented |
| C4 | EXIT | leaves a menu | none | documented |
| C5 | PAGE left, PAGE right | step through the pages of a menu | none | documented |
| C6 | F1, F2, F3 | choose the bracketed item above them | none | documented |
| C7 | EDIT VALUE / TEMPO dial | sets the value on the page; the tempo in play | none | documented |
| C8 | SELECT, one per section | chooses the section that edits and the keyboard act on | none | documented |
| C9 | MUTE, one per section | mutes the section | none | documented |
| C10 | Pattern pads 1–12, SONG/PATTERN < > | call patterns or loop tracks; enter notes in the step sequencer | none | documented |
| C11 | SHIFT/TAP | second functions; four taps set the tempo | none | documented |
| C12 | Section knobs (34), Overblast, volume, LOOP-FADE | sound in real time | controllers on each section's channel, see [midi-documented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-documented/index.md#sound-parameter-controllers) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> init: power-on WRITE
    off --> play: power
    init --> play: F1 or cancel
    play --> edit: EDIT
    play --> write: WRITE
    play --> record: RECORD
    edit --> sound: Sound
    edit --> mix: Mix
    edit --> pattern: Pattern
    edit --> song: Song
    edit --> fx: FX1 FX2 EQ
    edit --> pads: Pads
    edit --> system: System
    record --> pattern: Patt.
    record --> master: Master
    write --> play: EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | song number and name, run state, tempo, e.g. 1:Untitled, (STOP) Tempo:140; (P01) when a pattern plays | (home) | tempo by the dial; patterns by the pads | documented |
| S2 | `init` | Initialize All? [ok] [cancel] | unknown | nothing: F1 clears memory | documented |
| S3 | `edit.page1` | Select Edit, page 1: [Sound] [Mix]; for percussion [Snd] [Set] [Mix] | EDIT | the choice | documented |
| S4 | `edit.page2` | Select Edit, page 2: [Pattern] [Song] | EDIT, PAGE right | the choice | documented |
| S5 | `edit.page3` | Select Edit, page 3: [FX1] [FX2] [EQ] | EDIT, PAGE right x2 | the choice | documented |
| S6 | `edit.page4` | Select Edit, page 4: [Pads] [System] | EDIT, PAGE right x3 | the choice | documented |
| S7 | `sound` | Edit Kick-Sound (or the selected section), pages 1–15: instrument or wave, level, VCF drive, cutoff, resonance, envelope and velocity modulation, accent, EG, LFO, glide, tune | EDIT, F1 | the selected section's sound | documented |
| S8 | `perc.set` | Edit Set n, the twelve sounds of a percussion set | unknown | sample, tune, sends, pan, level per pad sound | documented |
| S9 | `mix` | Edit Mix T: Kick, pages 1–6: sound number, mix level, pan, FX1 send, FX2 send, track mode INT or EXT | EDIT, F3 | the section's mix | documented |
| S10 | `pattern` | Edit P01 T: Kick, pages 1–9: motif (ROM or user), groove, length and clear, drum grid or step record, metronome, record NEW or DUB, quantise, delete controllers and undo, memory free | EDIT, PAGE right, F1 | the pattern's motifs | documented; the F key inferred |
| S11 | `song` | Edit S1 Bar: 1, pages 1–5: pattern, transpose, bars, insert and delete step, copy | EDIT, PAGE right, F3 | the song's steps | documented |
| S12 | `fx.fx1` | effect 1: rooms, halls, plate, delay, pan delay | EDIT, PAGE right x2, F1 | the effect | documented; the F key inferred |
| S13 | `fx.fx2` | effect 2: choruses, flanger, delays | EDIT, PAGE right x2, F2 | the effect | documented; the F key inferred |
| S14 | `fx.eq` | two-band parametric EQ | EDIT, PAGE right x2, F3 | the EQ | documented; the F key inferred |
| S15 | `pads` | Edit Pad assign pages: per pad a pattern, or a loop track (section, motif bank, motif, sound); pad velocity values on pages 41–44 | EDIT, PAGE right x3, F1 | pad assignments | documented |
| S16 | `system.syschan` | Edit System/Midi 1: Sys.Chan | EDIT, PAGE right x3, F3 | System channel | documented |
| S17 | `system.local` | 2: Local | EDIT, PAGE right x3, F3, PAGE right | Local on or off | documented |
| S18 | `system.midisync` | 3: MidiSync | EDIT, PAGE right x3, F3, PAGE right x2 | INT or EXT | documented |
| S19 | `system.rxprgchg` | 4: RxPrgChg | EDIT, PAGE right x3, F3, PAGE right x3 | on or off | documented |
| S20 | `system.rxparam` | 5: RxParam | EDIT, PAGE right x3, F3, PAGE right x4 | on or off | documented |
| S21 | `system.txprgchg` | 6: TxPrgChg | EDIT, PAGE right x3, F3, PAGE right x5 | on or off | documented |
| S22 | `system.txparam` | 7: TxParam | EDIT, PAGE right x3, F3, PAGE right x6 | on or off | documented |
| S23 | `system.txclock` | 8: TxClock | EDIT, PAGE right x3, F3, PAGE right x7 | on or off | documented |
| S24 | `record` | Select Record...: [Master] [Patt.] | RECORD | the choice | documented |
| S25 | `master` | master-track recording, NEW or overdub | RECORD, F1 | panel moves recorded over the song | documented; the F key inferred |
| S26 | `write.storesound` | WRITE page 1: Store Kick? (the selected section), then the destination and [ok] [cancel] | WRITE | the sound slot | documented |
| S27 | `write.storepattern` | WRITE page 2: Store Patt.?, then to Pattern P01 [ok] [cancel] | WRITE, PAGE right to page | the pattern slot | documented |
| S28 | `write.storesong` | WRITE page 3: Store Song?, then a name and the slot | WRITE, PAGE right to page | name, song slot | documented |
| S29 | `write.initpattern` | WRITE page 5: Init Patt.? | WRITE, PAGE right to page | nothing: F1 empties the pattern | documented |
| S30 | `write.sendtemp` | WRITE page 7: Send Temp? | WRITE, PAGE right to page | nothing: F1 sends | documented |
| S31 | `write.sendsounds` | WRITE page 8: Send Sounds? | WRITE, PAGE right to page | nothing: F1 sends | documented |
| S32 | `write.sendsongs` | WRITE page 9: Send Songs? | WRITE, PAGE right to page | nothing: F1 sends | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | documented |
| M2 | `off` | power-on: WRITE | `init` | | none | documented |
| M3 | `init` | F1 | `play` | clears all memory | none | documented |
| M4 | `init` | F3 | `play` | cancel; memory kept | none | documented; the F key inferred |
| M5 | `play` | EDIT | `edit.page1` | | none | documented; the first page inferred |
| M6 | `edit.*` | PAGE right | next | | none | documented |
| M7 | `edit.*` | PAGE left | prev | | none | documented |
| M8 | `edit.page1` | F1 | `sound` | | none | documented |
| M9 | `edit.page1` | F2 | `perc.set` | percussion selected | none | documented |
| M10 | `edit.page1` | F3 | `mix` | | none | documented |
| M11 | `edit.page2` | F1 | `pattern` | | none | inferred |
| M12 | `edit.page2` | F3 | `song` | | none | documented |
| M13 | `edit.page3` | F1 | `fx.fx1` | | none | inferred |
| M14 | `edit.page3` | F2 | `fx.fx2` | | none | inferred |
| M15 | `edit.page3` | F3 | `fx.eq` | | none | inferred |
| M16 | `edit.page4` | F1 | `pads` | | none | documented |
| M17 | `edit.page4` | F3 | `system.syschan` | | none | documented |
| M18 | `system.*` | PAGE right | next | | none | documented |
| M19 | `system.*` | PAGE left | prev | | none | documented |
| M20 | `play` | RECORD | `record` | | none | documented |
| M21 | `record` | F1 | `master` | | none | inferred |
| M22 | `record` | F3 | `pattern` | | none | inferred |
| M23 | `play` | WRITE | `write.storesound` | | none | documented |
| M24 | `write.*` | PAGE right | next | the page after; pages 4 and 6 not mapped | none | documented |
| M31 | `write.*` | PAGE left | prev | | none | documented |
| M25 | `write.*` | EXIT | `play` | | none | documented |
| M26 | `write.sendtemp` | F1 | same | sends the temporary dump | none | documented |
| M27 | `write.sendsounds` | F1 | same | sends all sounds | none | documented |
| M28 | `write.sendsongs` | F1 | same | sends all songs | none | documented |
| M29 | `write.initpattern` | F1 | same | empties the current pattern | none | documented |
| M30 | `sound`, `mix`, `pattern`, `song`, `pads`, `system.*`, `fx.*`, `perc.set`, `master` | EXIT | `play` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channels | `system.syschan` | the dial; the five sections follow | documented |
| T2 | Sync to an external clock | `system.midisync` | EXT; start from the master | documented |
| T3 | Back up everything | `write.sendsounds`, then `write.sendsongs` | record each on a computer, F1 | documented |
| T4 | Start a pattern from empty | `write.initpattern` | F1, then EXIT | documented |
| T5 | Play the 309 from a computer sequencer | `system.local` | OFF, and track mode in `mix` as needed | documented |
| T6 | Store an edited sound | `write.storesound` | F1, choose the slot, F1 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | all user memory back to the factory state | documented |
| K2 | M29 | the current pattern loses all its motifs | documented |
| K3 | Sending a recorded sound or song dump back | replaces the sound or song memory (inferred: a whole-memory dump) | inferred |
| K4 | `write.storesound`, `write.storepattern`, `write.storesong` | the chosen slot is overwritten | documented |

## Remote navigation

No. No documented message presses a key, and nothing reads the display back. A script can only set sound parameters by
controller, select sounds by program change, start and stop by MIDI real-time messages when the unit is synced, and
send a recorded dump back in. Whether SysEx can do more is open ([midi-undocumented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-undocumented/index.md#open-questions)).

## Open questions

| ID | Question |
|---|---|
| Q1 | WRITE pages 4 and 6, and the pages OS 2.0, 3.00a and the expansions add |
| Q2 | Which F key chooses each label on the record, pattern and effect pages |
| Q3 | Whether EDIT opens page 1 or the last page used, and where EXIT goes from each edit page |
| Q4 | Every page here comes from the manual; none has been seen on a unit |
