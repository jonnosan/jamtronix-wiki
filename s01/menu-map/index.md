# Akai S01: menu map

The modes and the parameter matrix, from the S01 manual's specification and dump pages and the 1992 reviews; no unit
was watched. The matrix is complete at the level of its seven columns; how Edit mode is entered from Play is our
inference from the reviews' description of the cursor keys.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | BANK 1–8 | choose a bank; in Play mode, play its sample | MIDI notes and program changes | documented; reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| C2 | → and ↓ cursor keys | move across the matrix's columns and down its rows | none | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| C3 | data entry knob | change the value; with REC held, opens bulk dump mode | none | documented |
| C4 | REC | start sampling; steps through the dump and disk prompts | none | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| C5 | REC LEVEL, REC GAIN, VOLUME | input level, input range, output level | none | documented |
| C6 | MIDI IN 1/2 switch | which MIDI input is used | none | documented |
| C7 | foot switch | playback or sampling | none | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> edit: cursor key
    play --> record: REC
    record --> play: sample taken
    edit --> dump: REC + knob
    dump --> edit: another key
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the bank number; samples play from the bank keys and MIDI | (home) | the bank | documented |
| S2 | `edit.trim` | TRIM column lit | → | start, end, truncate | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| S3 | `edit.loop` | LOOP column lit | →, → | loop point, loop on, off or one-shot | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| S4 | `edit.level` | LEVEL column lit | →, →, → | level, release, velocity on or off | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| S5 | `edit.pitch` | PITCH column lit | →, →, →, → | coarse and fine tune, constant pitch | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| S6 | `edit.midi` | MIDI column lit | →, →, →, →, → | key range, program number, MIDI channel | documented |
| S7 | `edit.setup` | SETUP column lit | →, →, →, →, →, → | MIDI transpose, master tune, program change channel | documented |
| S8 | `edit.disk` | DISK column lit | →, →, →, →, →, →, → | load, save, delete, format | documented |
| S9 | `record` | the four-LED level meter; recording starts at the trigger level | REC | trigger level (100 = by hand) | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| S10 | `dump` | the MIDI channel (device number), then STA or SOI, S or A, then a prompt; blinks while sending | →, →, →, →, →, REC+knob | what to send | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | documented |
| M2 | `play` | → | `edit.trim` | | none | inferred |
| M3 | `edit.*` | → | next, wraps | the next column | none | documented; wrapping inferred |
| M4 | `edit.*` | ↓ | same | the next parameter in the column | none | documented |
| M5 | `play` | REC | `record` | | none | documented |
| M6 | `record` | REC | `play` | starts by hand, or the sample is taken | none | inferred |
| M7 | `edit.midi` | REC+knob | `dump` | with PROG. NO. chosen | none | documented |
| M8 | `dump` | REC | same | the next prompt; at the last one, sends | none | documented |
| M9 | `dump` | another key | `edit.midi` | leaves bulk dump mode | none | documented; where it lands, inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Send a bank's sample as a standard sample dump | `dump` | choose STA, press REC until it sends | documented |
| T2 | Send all settings in the S01's own format | `dump` | choose SOI, then A | documented |
| T3 | Receive a standard sample dump | `record` | trigger level 100, then send the dump | documented |
| T4 | Save everything to disk | `edit.disk` | save, the All file | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | DISK, format and delete | what is on the disk is lost | documented |
| K2 | a received bulk dump | presumably replaces the sample or settings in memory; the manual page read gives no warning | inferred |

## Remote navigation

No. MIDI plays notes, changes programs and carries dumps, and Akai SysEx sets any of 24 panel parameters directly; by the OS 1.0 code, no message presses a key or reads the display (code: [midi-undocumented.md](https://wiki.jamtronix.com/s01/midi-undocumented/index.md#summary)).

## Open questions

| ID | Question |
|---|---|
| Q1 | How Edit mode is entered and left |
| Q2 | Whether → wraps from DISK to TRIM |
