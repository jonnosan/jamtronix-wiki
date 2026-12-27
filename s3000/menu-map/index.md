# Akai S3000 family: menu map

The S3000's modes, from the key and LED names in [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and the reviews; the wave memory test from the
same driver. No unit was watched and no manual page list was read. Mode level only; each mode's pages sit on F1–F8.
The S2800, S3200 and CD3000 share the panel apart from the CD3000's missing keypad and its CD transport keys (reported:
[Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT PROG, EDIT SAMPLE, EDIT PROG, MIDI, DISK, TUNE/LEVEL, UTILITIES, HELP | the mode keys, each with an LED | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| C2 | F1–F8 | soft keys under the screen | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| C3 | 0–9, MARK/#, JUMP/., NAME, ENT/PLAY, +/<, −/> | numbers and names; ENT/PLAY plays | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| C4 | four cursor keys, data knob | the cursor diamond replaces the S1000's cursor dial | none | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| C5 | contrast knob | also switches the backlight | none | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| C6 | MUTE | turns the effects off | none | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |

## Overview

```mermaid
stateDiagram-v2
    off --> mode_select_prog: power
    mode_select_prog --> mode: a mode key
    mode --> help: HELP
    help --> mode: a mode key
    mode --> test_keys: MARK/# + NAME
    test_keys --> test_wave: +/<
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `mode.select-prog` | the program list | (home) | the program in hand | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| S2 | `mode.edit-sample` | sampling and sample-editing pages | EDIT SAMPLE | recording, trim, loops, timestretch, chop, cut, extract | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| S3 | `mode.edit-prog` | program and keygroup pages | EDIT PROG | keygroups, filter, envelopes, LFOs, modulation, effects routing | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| S4 | `mode.midi` | MIDI pages | MIDI | per-program channel, key range, polyphony, priority, transpose; renumbering | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| S5 | `mode.disk` | load, save, delete, format | DISK | drive, partition, volume, item | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| S6 | `mode.tune-level` | tuning and levels | TUNE/LEVEL | master tune, levels | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| S7 | `mode.utilities` | system pages | UTILITIES | not stated | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| S8 | `help` | a description of the page in hand | HELP | nothing | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| S9 | `test-keys` | every LED lit | MARK/#+NAME | nothing | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| S10 | `test.wave` | the wave memory test | MARK/#+NAME, +/< | nothing | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `mode.select-prog` | | none | inferred |
| M2 | `mode.*`, `help` | SELECT PROG | `mode.select-prog` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M3 | `mode.*`, `help` | EDIT SAMPLE | `mode.edit-sample` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M4 | `mode.*`, `help` | EDIT PROG | `mode.edit-prog` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M5 | `mode.*`, `help` | MIDI | `mode.midi` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M6 | `mode.*`, `help` | DISK | `mode.disk` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M7 | `mode.*`, `help` | TUNE/LEVEL | `mode.tune-level` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M8 | `mode.*`, `help` | UTILITIES | `mode.utilities` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M9 | `mode.*` | HELP | `help` | | none | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| M10 | `mode.*` | MARK/#+NAME | `test-keys` | after booting | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M11 | `test-keys` | +/< | `test.wave` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Give every program one MIDI program number, for multitimbral sequencing | `mode.midi` | the renumbering page, All | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| T2 | Turn the backlight on | any | press the contrast knob | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| T3 | Test the wave memory | `test.wave` | wait for the result | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | SELECT PROG, the save and delete keys | changes apply without a confirming key, and program save and delete keys are easy to press by mistake; deletion is instant | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| K2 | `test.*` | a memory test may overwrite wave memory; how to leave is not stated (probably a power cycle) | inferred |
| K3 | DISK, format and delete | what is on the disk is lost | inferred |

## Remote navigation

No. No message is known that presses a key or reads the screen (reported: [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) for the family's SysEx set).
SysEx writes change parameters directly and the screen redraws after them unless the sender holds that back
([midi-documented.md](https://wiki.jamtronix.com/s3000/midi-documented/index.md#conventions)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Every mode's pages |
| Q2 | Whether MARK/# + NAME leads to more than the wave test, as on the S1100 |
| Q3 | How the CD3000's CD keys map to the modes |
