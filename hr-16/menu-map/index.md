# Alesis HR-16 and HR-16B: menu map

For software 1.0x–2.03, from Alesis's HR-16 instructions ([ManualsDir](https://www.manualsdir.com/manuals/724207/alesis-hr-16b-mmt-8.html?page=24))
and the HR-16/HR-16B service manual ([ManualsDir](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=14)); button
names as listed by the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp). Complete at the
level of the function buttons, the MIDI/UTIL pages, the tape pages and the self test; record and step editing are not
mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 16 drum pads (KICK, SNARE, CLOSED HAT, MID HAT, OPEN HAT, CLAPS, PERC 1–4, TOM 1–4, RIDE, CRASH) | play voices; force read by piezos; select a voice on editing pages | notes, with RECEIVE MIDI DRUMS on | documented |
| C2 | PATT, SONG | pattern or song mode | SysEx `01` selects a pattern or song | documented |
| C3 | PLAY, STOP/CONTINUE, RECORD | transport and record | MIDI Start, Stop, Continue; SysEx `02` presses RECORD | documented |
| C4 | TEMPO, QUANT, SWING, LENGTH, OFFSET | timing pages | SysEx `03` (quantize, swing), `04` (length) | documented; OFFSET named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) (reported) |
| C5 | VOICE, TUNE, MIX | the current pattern's voice settings | SysEx `08` | documented |
| C6 | COPY, INSERT, DELETE, ERASE, FILL | editing | SysEx `05` (copy), `0A` (erase) | documented; INSERT, DELETE, FILL named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) (reported) |
| C7 | MIDI/UTIL | the 15 global settings | none | documented |
| C8 | TAPE | held: the tape and dump pages | SysEx `07` requests the dump | documented |
| C9 | Keypad 0–9, `< -`, `> +`, data slider | values and page steps | none | documented |
| C10 | Display | 2 lines of 16 characters | none | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: power-on
    off --> diag: power-on QUANT+MIDI/UTIL
    pattern --> song: SONG
    song --> pattern: PATT
    pattern --> func: function button
    pattern --> midi: MIDI/UTIL
    pattern --> tape: TAPE held
    pattern --> dac_adjust: PATT+VOICE
    diag --> pattern: STOP after the DAC test
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern` | the pattern number and name | (home) | play, record | documented; that it is the start state inferred |
| S2 | `song` | the song number | SONG | | documented |
| S3 | `func.tempo` | the tempo | TEMPO | 20–255 | documented |
| S4 | `func.quant` | the quantize value | QUANT | 1/4 to 1/384 | documented |
| S5 | `func.swing` | the swing amount | SWING | 50 % up | documented |
| S6 | `func.length` | the pattern length | LENGTH | beats, at the end or the top | documented |
| S7 | `func.voice` | each pad's sound | VOICE | sound 0–48 per pad | documented |
| S8 | `func.tune` | each pad's pitch | TUNE | −16 to +15 | documented |
| S9 | `func.mix` | each pad's level, pan and output | MIX | | documented |
| S10 | `func.copy` | a copy prompt | COPY | pattern, drum or song | documented |
| S11 | `func.erase` | an erase prompt | ERASE | | documented |
| S12 | `midi.util` | a function number and value | MIDI/UTIL | 01 channel, 02 receive drums, 03 transmit drums, 04 notes, 05 echo, 06 program change, 07 clock source, 08 clock out, 09 auto start, 10 click value, 11 click in play, 12 manual voice/tune/mix, 13 pad dynamics, 14 song loop, 15 SysEx enable | documented; page 15 from the service manual only |
| S13 | `tape.midi-dump` | the SysEx dump page | TAPE, < - | RECORD sends the dump | documented |
| S14 | `tape.save` | save all patterns and songs to tape | TAPE | RECORD starts | documented |
| S15 | `tape.verify` | check the tape | TAPE, > + | | documented |
| S16 | `tape.load-all` | load everything | TAPE, > + x2 | | documented |
| S17 | `tape.load-pattern` | load one pattern | TAPE, > + x3 | | documented |
| S18 | `tape.load-song` | load one song | TAPE, > + x4 | | documented; the order inferred |
| S19 | `diag.rom` | test 1, EPROM | power-on: QUANT+MIDI/UTIL | | documented |
| S20 | `diag.ram` | test 2, SRAM | power-on: QUANT+MIDI/UTIL, wait | | documented |
| S21 | `diag.midi` | test 3, MIDI loop-back | power-on: QUANT+MIDI/UTIL, wait x2 | | documented |
| S22 | `diag.tape` | test 4, tape loop-back | power-on: QUANT+MIDI/UTIL, wait x3 | | documented |
| S23 | `diag.led` | test 5, each LED for a few seconds | power-on: QUANT+MIDI/UTIL, wait x4 | | documented |
| S24 | `diag.dac` | test 6, a tom once a second for trimming R90 | power-on: QUANT+MIDI/UTIL, wait x5 | | documented |
| S25 | `dac-adjust` | the same tom, from normal use | PATT+VOICE | | documented (1.07 on) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `pattern` | | none | inferred |
| M2 | `off` | power-on: ERASE+DELETE+RECORD | `pattern` | memory cleared | none | documented |
| M3 | `off` | power-on: QUANT+MIDI/UTIL | `diag.rom` | | none | documented |
| M4 | `diag.*` | wait | next | each test runs and hands on to the next | none | documented |
| M5 | `diag.dac` | STOP | `pattern` | | none | documented; the state after it inferred |
| M6 | `pattern` | SONG | `song` | | SysEx `01` | documented |
| M7 | `song`, `func.*`, `midi.*` | PATT | `pattern` | | SysEx `01` | documented |
| M8 | `pattern`, `song` | TEMPO | `func.tempo` | | none | documented |
| M9 | `pattern` | QUANT | `func.quant` | | none | documented |
| M10 | `pattern` | SWING | `func.swing` | | none | documented |
| M11 | `pattern` | LENGTH | `func.length` | | none | documented |
| M12 | `pattern` | VOICE | `func.voice` | | none | documented |
| M13 | `pattern` | TUNE | `func.tune` | | none | documented |
| M14 | `pattern` | MIX | `func.mix` | | none | documented |
| M15 | `pattern`, `song` | COPY | `func.copy` | | none | documented |
| M16 | `pattern`, `song` | ERASE | `func.erase` | | none | documented |
| M17 | `pattern`, `song` | MIDI/UTIL | `midi.util` | | none | documented |
| M18 | `midi.util` | keypad or `< -` `> +` | same | changes the value of the function shown | none | documented |
| M19 | `pattern`, `song` | TAPE | `tape.save` | keep TAPE held through the next moves | none | documented |
| M20 | `tape.*` | > + | next | TAPE held | none | documented |
| M21 | `tape.*` | < - | prev | TAPE held | none | documented |
| M22 | `tape.*` | RECORD | same | starts the save, verify, load or dump shown; STOP aborts | none | documented |
| M23 | `tape.*` | release TAPE | back | before RECORD | none | inferred |
| M24 | `pattern` | PATT+VOICE | `dac-adjust` | stopped | none | documented |
| M25 | `dac-adjust` | STOP | `pattern` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `tape.midi-dump` | RECORD; or send SysEx `07` with SYSEX ENABLE on | documented |
| T2 | Find the software version | a SysEx dump | read offset `0E7` ([file-formats.md](https://wiki.jamtronix.com/hr-16/file-formats/index.md#memory-layout)) | documented |
| T3 | Test a unit | `diag.rom` | loop MIDI and tape first; memory is erased | documented |
| T4 | Trim the DAC | `dac-adjust` | turn R90 for least buzz at the end of each hit | documented |
| T5 | Let a computer choose patterns | `midi.util` | 06 on (program change) or 15 on (SysEx `01`) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases all patterns, songs and settings | documented |
| K2 | `diag.*` | the self test erases all user memory | documented |
| K3 | `func.erase` | erases the pattern or song | documented |
| K4 | `tape.load-all` | replaces memory with the tape's contents | documented |

## Remote navigation

Partly. With SYSEX ENABLE on, a computer can select a pattern or song, press RECORD, set quantize, swing and length,
enter and step through step edit, change voices and erase, and check it is being heard (command `09`)
([midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#sysex-commands)). It cannot press the other buttons or read the display, so
the panel pages above are for hands only.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | after SysEx 05 | the unit ignores MIDI for several seconds while it makes room | yes | wait, then send `09` and wait for its answer | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | How a MIDI/UTIL function number is chosen (keypad, arrows or both) |
| Q2 | What OFFSET, INSERT, DELETE and FILL do on each page |
| Q3 | The order of the tape pages after load one pattern |
