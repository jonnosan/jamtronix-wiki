# Yamaha RX5: menu map

From the [RX5 owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf), and the hidden
test screens from the code of V1.12 ([boot-and-firmware.md](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#power-on-keys)); nothing was watched
on a unit. The RX5 starts in Pattern mode. PATTERN/SONG swaps Pattern and Song modes; the pattern and song keys have
two printed functions, the upper one for Pattern mode and the lower one for Song mode. Seven mode keys open the other
modes (EDIT VOICE, CHAIN, KEY ASSIGN, CASSETTE/CARTRIDGE, SYNC, UTILITY, MIDI), each remembering its last job; JOB
followed by a job number on the 10-key panel opens a job (written here as `JOB 09`), and further jobs in the same mode
need only JOB and the number. Any mode key or PATTERN/SONG leaves. Values change with the DATA ENTRY slider or
-1/NO and +1/YES. The MIDI and utility jobs are mapped one by one; the jobs of the other modes are listed in each
mode's row.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Instrument keys A–X (24) | play the instruments; with ACCENT 1 or 2 held, accented | MIDI notes | documented |
| C2 | ACCENT 1, ACCENT 2 | accents; ACCENT 1 held at power-on reloads the presets | none | documented |
| C3 | START/ENTER, STOP/CONTINUE/SHIFT | run and stop; enter; edit compare and shift | Start, Stop, Continue | documented |
| C4 | PATTERN/SONG | swaps Pattern and Song modes | none | documented |
| C5 | REAL TIME WRITE/EDIT SONG, STEP WRITE/INSERT, QUANTIZE/DELETE, SWING/REPEAT, CLICK/TEMPO CHANGE, EDIT PATTERN/VOLUME CHANGE, CLEAR, COPY | pattern functions (upper) and song functions (lower) | none | documented |
| C6 | REVERSE, DAMP, TEMPO | reverse and damp the next notes; tempo | none | documented |
| C7 | Mode keys: EDIT VOICE, CHAIN, SYNC, UTILITY, KEY ASSIGN, CASSETTE/CARTRIDGE, MIDI; JOB | open a mode; choose a job | none | documented |
| C8 | 10-key panel, -1/NO, +1/YES | numbers; no and yes | none | documented |
| C9 | Sliders: MASTER VOLUME, CLICK VOLUME, TEMPO, DATA ENTRY, 12 instrument volumes | levels and values | none | documented |
| C10 | POWER | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern_select: power-on
    off --> cart_new: power-on, new cartridge
    off --> test_entry: power-on, switch combination
    test_entry --> test_run: +1/YES
    pattern_select --> song_select: PATTERN/SONG
    song_select --> pattern_select: PATTERN/SONG
    pattern_select --> voice: EDIT VOICE
    pattern_select --> chain: CHAIN
    pattern_select --> key: KEY ASSIGN
    pattern_select --> cassette: CASSETTE/CARTRIDGE
    pattern_select --> sync: SYNC
    pattern_select --> util: UTILITY
    pattern_select --> midi: MIDI
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.select` | the pattern number | (home) | pattern 00–99; play | documented |
| S2 | `pattern.realtime` | REAL WRITE and the pattern | REAL TIME WRITE/EDIT SONG | notes, quantize, swing, click | documented |
| S3 | `pattern.step` | the step grid | STEP WRITE/INSERT | notes at steps | documented |
| S4 | `song.select` | the song number | PATTERN/SONG | song 00–19; play, repeat | documented |
| S5 | `song.edit` | the song's parts | PATTERN/SONG, REAL TIME WRITE/EDIT SONG | insert, delete, part copy, repeats, tempo and volume changes; song jobs #01–#04 (search mark, set mark, song name, initial tempo) | documented |
| S6 | `chain` | Song Chain mode | CHAIN | jobs: chain play, edit chain, chain name, chain clear | documented |
| S7 | `voice` | Edit Voice mode | EDIT VOICE | jobs #01–#09: select voice, pitch, envelope, bend, level, loop, store, initialize, recall | documented |
| S8 | `key` | Key Assign mode | KEY ASSIGN | jobs #01–#09: voice assign, parameter assign, multi voice, multi step, accent levels, output channel, save and load key data, copy voice | documented |
| S9 | `cassette` | Cassette mode | CASSETTE/CARTRIDGE | jobs #01–#05 save, #11–#15 load, #21 on verify | documented; the key's two modes inferred |
| S10 | `cartridge` | Cartridge mode, CART LED | CASSETTE/CARTRIDGE x2 | jobs #01–#04 save, #11–#14 load, #21–#24 verify, #30 format | documented; the key's two modes inferred |
| S11 | `sync` | the sync mode | SYNC | internal, MIDI, tape or external clock | documented |
| S12 | `util.patmem` | remaining pattern memory | UTILITY, JOB 01 | | documented |
| S13 | `util.songmem` | remaining song memory | UTILITY, JOB 02 | | documented |
| S14 | `util.protect` | memory protect | UTILITY, JOB 03 | on or off | documented |
| S15 | `util.changevoice` | change voice | UTILITY, JOB 04 | | documented |
| S16 | `util.clearpat` | clear all patterns | UTILITY, JOB 05 | | documented |
| S17 | `util.clearsong` | clear all songs | UTILITY, JOB 06 | | documented |
| S18 | `midi.chmsg` | channel message | MIDI, JOB 01 | on or off | documented |
| S19 | `midi.rxch` | receive channel | MIDI, JOB 02 | 1–16 | documented |
| S20 | `midi.txch` | transmit channel | MIDI, JOB 03 | each instrument's channel | documented |
| S21 | `midi.noteassign` | note number assign | MIDI, JOB 04 | note number mode, or tunable note mode | documented |
| S22 | `midi.noteinit` | initialize note | MIDI, JOB 05 | | documented |
| S23 | `midi.egvel` | E.G. velocity | MIDI, JOB 06 | | documented |
| S24 | `midi.gate` | gate time | MIDI, JOB 07 | | documented |
| S25 | `midi.device` | device number | MIDI, JOB 08 | off, 1–16 | documented |
| S26 | `midi.rxbulk` | Receive Bulk ? | MIDI, JOB 09 | +1/YES sends a request | documented |
| S27 | `midi.txbulk` | Transmit Bulk ? | MIDI, JOB 10 | +1/YES sends | documented |
| S28 | `cart.new` | a prompt to take the new cartridge's voices | power-on: no key | | documented |
| S29 | `test.entry` | the version (V1.12, 20 Dec 1986) and a test entry yes/no prompt | power-on: a switch combination (not traced) | | code |
| S30 | `test.run` | a test number to enter, then the test's name and its result | power-on: a switch combination (not traced), +1/YES | tests 1, 2 and 4–14 | code; that the prompt's yes is +1/YES inferred |
| S31 | `boot.demo` | a prompt to load the demo data, then "Are you sure" | power-on: one key (not traced) | | code |
| S32 | `boot.nobattery` | no battery, change it; the unit stops here | power-on: no key | the battery is flat | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `pattern.select` | | none | documented |
| M2 | `off` | power-on: ACCENT 1 | `pattern.select` | reloads preset patterns and songs | none | documented |
| M3 | `off` | power-on: -1/NO+ +1/YES+START | `pattern.select` | initialises all | none | reported ([Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html)); end state inferred |
| M4 | `off` | power-on: no key | `cart.new` | a different wave cartridge is in | none | documented |
| M5 | `cart.new` | -1/NO | `pattern.select` | keeps the old voices | none | documented |
| M6 | `cart.new` | +1/YES x2 | `pattern.select` | takes the new voices | none | documented |
| M7 | `pattern.select` | PATTERN/SONG | `song.select` | | none | documented |
| M8 | `song.*` | PATTERN/SONG | `pattern.select` | | none | documented |
| M9 | `pattern.select` | REAL TIME WRITE/EDIT SONG | `pattern.realtime` | | none | documented |
| M10 | `pattern.select` | STEP WRITE/INSERT | `pattern.step` | | none | documented |
| M11 | `song.select` | REAL TIME WRITE/EDIT SONG | `song.edit` | | none | documented |
| M12 | `any` | EDIT VOICE | `voice` | | none | documented |
| M13 | `any` | CHAIN | `chain` | | none | documented |
| M14 | `any` | KEY ASSIGN | `key` | | none | documented |
| M15 | `any` | CASSETTE/CARTRIDGE | `cassette` | | none | inferred |
| M16 | `cassette` | CASSETTE/CARTRIDGE | `cartridge` | | none | inferred |
| M17 | `any` | SYNC | `sync` | | none | documented |
| M18 | `any` | UTILITY | `util.*` | the last utility job | none | documented |
| M19 | `any` | MIDI | `midi.*` | the last MIDI job | none | documented |
| M20 | `util.*` | JOB 01 | `util.patmem` | | none | documented |
| M21 | `util.*` | JOB 02 | `util.songmem` | | none | documented |
| M22 | `util.*` | JOB 03 | `util.protect` | | none | documented |
| M23 | `util.*` | JOB 04 | `util.changevoice` | | none | documented |
| M24 | `util.*` | JOB 05 | `util.clearpat` | | none | documented |
| M25 | `util.*` | JOB 06 | `util.clearsong` | | none | documented |
| M26 | `midi.*` | JOB 01 | `midi.chmsg` | | none | documented |
| M27 | `midi.*` | JOB 02 | `midi.rxch` | | none | documented |
| M28 | `midi.*` | JOB 03 | `midi.txch` | | none | documented |
| M29 | `midi.*` | JOB 04 | `midi.noteassign` | | none | documented |
| M30 | `midi.*` | JOB 05 | `midi.noteinit` | | none | documented |
| M31 | `midi.*` | JOB 06 | `midi.egvel` | | none | documented |
| M32 | `midi.*` | JOB 07 | `midi.gate` | | none | documented |
| M33 | `midi.*` | JOB 08 | `midi.device` | | none | documented |
| M34 | `midi.*` | JOB 09 | `midi.rxbulk` | | none | documented |
| M35 | `midi.*` | JOB 10 | `midi.txbulk` | | none | documented |
| M36 | `midi.rxbulk` | +1/YES | same | sends a request; shows Receiving Bulk, then Bulk Received | none | documented |
| M37 | `midi.txbulk` | +1/YES | same | sends; shows Now Transmitting | a request from the other unit | documented |
| M38 | `any` | PATTERN/SONG | `pattern.select` | leaving a mode | none | documented; which of the two modes inferred |
| M39 | `off` | power-on: a switch combination (not traced) | `test.entry` | | none | code |
| M40 | `test.entry` | +1/YES | `test.run` | | none | code; the key inferred |
| M41 | `test.entry` | -1/NO | `pattern.select` | the boot goes on | none | code; the key and the end state inferred |
| M42 | `off` | power-on: one key (not traced) | `boot.demo` | | none | code |
| M43 | `boot.demo` | +1/YES x2 | `pattern.select` | loads the demo data | none | code; the key and the end state inferred |
| M44 | `off` | power-on: no key | `boot.nobattery` | the battery reads below the lower threshold | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer over MIDI | `midi.device` | turn on, then `midi.txbulk`, +1/YES | documented |
| T2 | Load a dump from a computer | `midi.device` | turn on; memory protect off; `midi.rxbulk`, then send | documented |
| T3 | Play one voice chromatically from a keyboard | `midi.noteassign` | tunable note mode | documented |
| T4 | Follow MIDI clock | `sync` | MIDI | documented |
| T5 | Save to a RAM4 cartridge | `cartridge` | a save job (#01–#04) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | overwrites patterns 00–54 and songs 00–02 with the presets | documented |
| K2 | M3 | erases everything | reported |
| K3 | `midi.rxbulk` | a received bulk dump erases all data first | documented |
| K4 | `util.clearpat`, `util.clearsong` | clear all patterns or songs | documented |
| K5 | `cartridge` | job #30 formats the cartridge; load jobs replace memory | documented |
| K6 | M6 | the new cartridge's voices replace the voice edit memory | documented |
| K7 | `test.run` | Test 1 (ROM and RAM) and Test 8 (RAM cartridge) write and read RAM, and may overwrite what is there | inferred |
| K8 | M43 | loads the demo data over the patterns and songs it covers | inferred |

## Remote navigation

No. MIDI notes, program change (tunable mode), song select, clock and transport reach the RX5, and a bulk dump
moves its whole memory, but nothing presses a key or reads the LCD. In the code the LCD text and the key scan both sit
in RAM ([memory map](https://wiki.jamtronix.com/rx5/hardware/index.md#memory-map)), so a modified program could offer both; the stock one doesn't (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether CASSETTE/CARTRIDGE steps between the two modes as mapped |
| Q2 | Which mode PATTERN/SONG returns to from another mode |
| Q3 | The jobs of Edit Voice, Key Assign and Chain modes page by page |
| Q4 | Which keys open `test.entry` and `boot.demo`, and the screens of each service test |
