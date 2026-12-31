# E-mu Emulator IV and e64: menu map

The modules and their first menus, for the operating system of the 1994 Emulator IV operation manual (version 1), from its menu
maps and procedures; nothing was watched on a unit. Pages below the first soft-key row are listed by what they set, not
mapped. The manual names some soft keys by number and some only by label; where a number is not given it is left out. For EOS 4
on these units, the [E6400 menu map](https://wiki.jamtronix.com/e6400/menu-map/index.md) applies. Sources: [sources.md](https://wiki.jamtronix.com/emulator-iv/sources/index.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Master, Disk, Preset Manage, Preset Edit, Sample Manage, Sample Edit | the six modules; the key's LED lights | ASCII keyboard | documented |
| C2 | F1–F6 | the soft keys under the screen's bottom line | ASCII keyboard | documented |
| C3 | Exit, Enter | back one level or cancel; confirm | ASCII keyboard | documented |
| C4 | Cursor keys, data entry control, Inc/Yes, Dec/No | move between fields, change values | ASCII keyboard | documented |
| C5 | Keypad 0–9 | numbers, preset numbers | ASCII keyboard | documented |
| C6 | Previous Page, Next Page | the pages of a screen (MIDI channels 17–32 in the MIDI Mix) | ASCII keyboard | documented |
| C7 | Assignable keys | each jumps to a chosen screen | ASCII keyboard | documented |
| C8 | Audition | plays the current preset or sample | ASCII keyboard | documented |
| C9 | Volume | output level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power
    off --> update: OS floppy in the drive
    update --> main: Enter or Exit
    main --> master: Master
    main --> disk: Disk
    main --> preset_manage: Preset Manage
    main --> preset_edit: Preset Edit
    main --> sample_manage: Sample Manage
    main --> sample_edit: Sample Edit
    master --> tests: Utilities, Tests
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the current preset, or the MIDI Mix in Multi mode | (home) | preset; in Multi, preset, volume, pan and output per channel | documented |
| S2 | `update` | the floppy's OS version and a question: update flash? | power-on: OS floppy in | – | documented |
| S3 | `master` | Memory Statistics: preset and sample memory | Master | – | documented |
| S4 | `master.utils` | Utilities row: assignable keys, channel volume, tones, recalibration, Tests, About | Master, F1 Utilities | channel status, test tones, volume recalibration | documented |
| S5 | `master.about` | the software version, credits | Master, F1 Utilities, F6 About | – | documented |
| S6 | `tests` | asks for the diagnostics password, then a row of tests | Master, F1 Utilities, F5 Tests | the tests listed in [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#boot-sequence) | documented |
| S7 | `master.bank` | erase bank, name bank, auto-load bank | Master, Bank | – | documented |
| S8 | `master.tune` | tuning offset, transposition, audition key | Master, Tune | – | documented |
| S9 | `master.output` | headroom, output format, output clock, AES boost | Master, Output | – | documented |
| S10 | `master.misc` | contrast, SCSI ID, termination, Mac on SCSI bus, velocity curve, zero-crossing threshold, controller 7 sensitivity, undo, pedal override, beep, Magic Load preset | Master, Miscellaneous | – | documented |
| S11 | `master.midi` | MIDI globals: Mode, Controls, Prefs | Master, F6 MIDI | – | documented |
| S12 | `master.midi-mode` | basic channel and MIDI mode | Master, F6 MIDI, F1 Mode | Omni, Poly or Multi | documented |
| S13 | `master.midi-controls` | the eight controller numbers | Master, F6 MIDI, F2 Controls | – | documented |
| S14 | `disk` | the disk browser: drives, folders, banks, presets, samples | Disk | – | documented |
| S15 | `disk.utils` | Mount drives, Copy System, Format, Install File System, Backup | Disk, F1 Utilities | – | documented |
| S16 | `sample-manage` | the sample list | Sample Manage | – | documented |
| S21 | `sample-manage.utils` | the Utilities row: erase, copy, Dump, defragment | Sample Manage, F1 Utils | – | documented |
| S17 | `sample-manage.dump` | Sample Dump dialog: direction, word size, side | Sample Manage, F1 Utils, F2 Dump | – | documented |
| S18 | `sample-edit` | the waveform | Sample Edit | loops, truncation, DSP tools | documented |
| S19 | `preset-manage` | the preset list | Preset Manage | name, erase, copy, new, export | documented |
| S20 | `preset-edit` | the preset editor: global, links, voices | Preset Edit | voices, zones, filters, envelopes, cords | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `main` | no OS floppy in the drive | none | documented |
| M2 | `off` | power-on: OS floppy in | `update` | | none | documented |
| M3 | `update` | Enter | `main` | after the flash is written | none | documented |
| M4 | `update` | Exit | `main` | the flash is left as it was | none | documented |
| M5 | any | Master | `master` | | ASCII keyboard | documented |
| M6 | `master` | F1 Utilities | `master.utils` | | ASCII keyboard | documented |
| M7 | `master.utils` | F6 About | `master.about` | | ASCII keyboard | documented |
| M8 | `master.utils` | F5 Tests | `tests` | | ASCII keyboard | documented |
| M9 | `master` | Bank | `master.bank` | | ASCII keyboard | documented |
| M10 | `master` | Tune | `master.tune` | | ASCII keyboard | documented |
| M11 | `master` | Output | `master.output` | | ASCII keyboard | documented |
| M12 | `master` | Miscellaneous | `master.misc` | | ASCII keyboard | documented |
| M13 | `master` | F6 MIDI | `master.midi` | | ASCII keyboard | documented |
| M14 | `master.midi` | F1 Mode | `master.midi-mode` | | ASCII keyboard | documented |
| M15 | `master.midi` | F2 Controls | `master.midi-controls` | | ASCII keyboard | documented |
| M16 | `master.*` | Exit | `master` | | ASCII keyboard | documented |
| M17 | `master` | Exit | `main` | | ASCII keyboard | documented |
| M18 | any | Disk | `disk` | | ASCII keyboard | documented |
| M19 | `disk` | F1 Utilities | `disk.utils` | | ASCII keyboard | documented |
| M20 | any | Sample Manage | `sample-manage` | | ASCII keyboard | documented |
| M21 | `sample-manage` | F1 Utils | `sample-manage.utils` | | ASCII keyboard | documented |
| M26 | `sample-manage.utils` | F2 Dump | `sample-manage.dump` | | ASCII keyboard | documented |
| M22 | any | Sample Edit | `sample-edit` | | ASCII keyboard | documented |
| M23 | any | Preset Manage | `preset-manage` | | ASCII keyboard | documented |
| M24 | any | Preset Edit | `preset-edit` | | ASCII keyboard | documented |
| M25 | `tests` | Exit | `master.utils` | | ASCII keyboard | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Find the OS version | `master.about` | read the dialog | documented |
| T2 | Back up the OS | `disk.utils` | CopySys, with the floppy drive chosen | documented |
| T3 | Play 16 parts from a sequencer | `master.midi-mode` | Multi; set each channel in the main MIDI Mix | documented |
| T4 | Send a sample to another sampler | `sample-manage.dump` | Transmit, 14 or 16 bits | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `tests` | AutoTest and the hard-disk write test destroy everything on the hard disk | documented |
| K2 | `disk.utils` | Format erases the disk | documented |
| K3 | `master.bank` | Erase Bank clears every sample and preset in memory | documented |
| K4 | `sample-manage.dump` | on Receive, the incoming sample replaces the one with its number | documented |
| K5 | M3 | the flash is rewritten | documented |

## Remote navigation

Over MIDI: not documented for this version. An ASCII (PC-AT) keyboard reaches every front-panel function (documented). On EOS 3.00b
the code takes E-mu's remote-panel key presses, data-wheel turns and LED commands (`F0 18 7F … 40`, `41`, `42`), as EOS 4 does, but
has no screen dump, LED read or level read, so a script can press keys but cannot see where it has landed
([midi-undocumented.md](https://wiki.jamtronix.com/emulator-iv/midi-undocumented/index.md#remote-front-panel-on-300b-product-7f-f0-18-7f-dd-ss-cc--f7), code; untried). The key
codes were read on EOS 4 ([e6400](https://wiki.jamtronix.com/e6400/menu-map/index.md#remote-navigation)); that 3.00b uses the same codes is not checked.

The `tests` state is from the 1994 manual: the 3.00b image holds none of 4.62's Diagnostics strings, though it carries
"Master Utils", "Test Tones", "TESTING/QUALITY" and an "Incorrect Password" prompt
([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#boot-sequence), code).

## Open questions

| ID | Question |
|---|---|
| Q1 | The soft-key numbers of Bank, Tune, Output and Miscellaneous, and of MIDI Prefs, which the manual names only by label |
| Q2 | The menus of versions 2 and 3 (the Sequencer, the Turbo and sound-ROM pages) |
| Q3 | Whether 3.00b has a Tests page under Master, Utilities at all, and what it holds |
