# Akai S3000XL family: menu map

The eleven modes named in Akai's S2000/S3000XL SysEx document, the mode keys and LEDs in [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), and the
wave memory tests from the same driver. No unit was watched by us. Mode level only: pages within each mode are not
mapped. The S2000 has the same eight mode keys with a 16 × 2 character display, two soft keys and PAGE keys; the XL
models have F1–F8 under a graphic display.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SINGLE, MULTI, SAMPLE, EFFECTS, EDIT, GLOBAL, SAVE, LOAD | the mode keys, each with an LED | S2000: SCSI command 20 key presses (reported) | documented; reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| C2 | F1–F8 (XL); two soft keys (S2000) | page actions | S2000: SCSI command 20 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| C3 | PAGE UP, PAGE DOWN; cursor keys | move between pages and fields | S2000: SCSI command 20 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| C4 | 0–9, MARK/#, JUMP/., NAME, ENT/PLAY, +/<, −/> (XL; the CD3000XL has no keypad) | numbers, names, play | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| C5 | data knob | change a value | S2000: SCSI command 20 data bytes | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| C6 | EXIT/PLAY (S2000) | back to the main page | S2000: SCSI command 20, key 5 | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| C7 | contrast knob | also switches the backlight | none | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play_single: power
    play --> edit: EDIT
    play --> load: LOAD
    play --> save: SAVE
    play --> global: GLOBAL
    load --> play: a mode key
    save --> play: a mode key
    global --> play: a mode key
    edit --> play: a mode key
    play --> test_keys: MARK/# + NAME
    test_keys --> test_wave: +/<
    off --> test_wave: PAGE UP held (S2000)
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.single` | the program in hand | (home) | the program | documented; the power-on mode, reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| S2 | `play.multi` | the multi: 16 parts | MULTI | parts | documented |
| S3 | `play.sample` | sampling | SAMPLE | recording | documented |
| S4 | `play.effects` | effects (with an EB16) | EFFECTS | effect choice | documented |
| S5 | `edit.single` | program editing | EDIT | keygroups, filter, envelopes, LFOs | documented |
| S6 | `edit.multi` | multi part editing | MULTI, EDIT | part settings | documented |
| S7 | `edit.sample` | sample editing | SAMPLE, EDIT | trim, loops, timestretch, normalise | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| S8 | `edit.effects` | effect editing | EFFECTS, EDIT | effect parameters | documented |
| S9 | `load` | load from disk or flash | LOAD | device, partition, volume, type of load | documented |
| S10 | `save` | save to disk or flash | SAVE | device, item | documented |
| S11 | `global` | MIDI and system settings, disk formatting | GLOBAL | MIDI, SCSI ID, format | documented; reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| S12 | `test-keys` | every LED lit (XL) | MARK/#+NAME | nothing | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| S13 | `test.wave` | the wave memory test | MARK/#+NAME, +/< | nothing | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play.single` | | none | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| M2 | `play.*`, `edit.*`, `load`, `save`, `global` | SINGLE | `play.single` | | S3000XL: miscellaneous byte 91 = 0 by SysEx | documented; remote reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| M3 | `play.*`, `edit.*`, `load`, `save`, `global` | MULTI | `play.multi` | | S3000XL: byte 91, number not known | documented |
| M4 | `play.*`, `edit.*`, `load`, `save`, `global` | SAMPLE | `play.sample` | | S3000XL: byte 91, number not known | documented |
| M5 | `play.*`, `edit.*`, `load`, `save`, `global` | EFFECTS | `play.effects` | | S2000: SCSI command 20, key 12 | documented; remote reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| M6 | `play.*` | EDIT | `edit.=` | the edit mode of the mode in hand | none known | documented |
| M7 | `play.*`, `edit.*`, `save`, `global` | LOAD | `load` | | S3000XL: byte 91 = 10; S2000: SCSI command 20, key 8 | documented; remote reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| M8 | `play.*`, `edit.*`, `load`, `global` | SAVE | `save` | | S3000XL: byte 91 = 9; S2000: SCSI command 20, key 25 | documented; remote reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| M9 | `play.*`, `edit.*`, `load`, `save` | GLOBAL | `global` | | S3000XL: byte 91 = 8; S2000: SCSI command 20, key 13 | documented; remote reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| M10 | `play.*` | MARK/#+NAME | `test-keys` | XL models, after booting | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M11 | `test-keys` | +/< | `test.wave` | | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M12 | `off` | power-on: PAGE UP | `test.wave` | S2000 | none | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| M13 | `play.*`, `edit.*`, `load`, `save`, `global` | SysEx byte 91 = 11 | `off` | S3000XL: a crash, the unit needs a power cycle | the miscellaneous byte write | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Start the S2000's OS from a hard disk | `global` | format the hard disk; then SAVE, the hard disk, System; start with no floppy in the drive | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| T2 | Set the sampler's own SCSI ID (6 from the factory) | `global` | the disk and SCSI page | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)) |
| T3 | Turn the backlight on | any | press the contrast knob | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M13 | the firmware crashes; only a power cycle recovers it | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| K2 | GLOBAL, the format page | the disk is erased | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K3 | LOAD | loading everything replaces what is in memory; a type-of-load write by SysEx here starts a load | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| K4 | `test.*` | a memory test may overwrite wave memory | inferred |

## Remote navigation

Partly. On an S3000XL, writing miscellaneous byte 91 by SysEx changes the mode, and the screen redraws itself, but pages
inside a mode and the soft keys are not reachable; on the stock S2000 OS, the SCSI command `20` presses any key, turns
the data wheel and can jump straight to a mode and page (both reported, tried on units by [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md) and
[yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)). Neither reads the screen; a script knows the mode by reading byte 91 back.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `save`, `load` with the device selector on an empty floppy drive | the page has no media to show; the unit sends one malformed reply and then stops answering | yes: byte 91 = 9 or 10 while byte 0 is 0 | power cycle | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X2 | any state, a SysEx exchange cut off by the sender | the unit waits and stops answering | yes | power cycle | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |

Select a device with media (byte 0 = 1, hard disk) before sending a script to LOAD or SAVE (reported: [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Byte 91's values for MULTI, SAMPLE, EFFECTS and the edit modes |
| Q2 | The pages within each mode |
| Q3 | Whether the XL models' OS has the S2000's SCSI command `20` |
