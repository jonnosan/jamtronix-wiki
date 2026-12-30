# SP-12: menu map

For software 2.3, from E-mu's [owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf),
and for the debug EPROM from the [service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf).
Complete at the level of modules, numbered functions and Special functions; step and song editing are not mapped.
Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Play buttons (8), bank select | play the 32 sound locations in four banks | MIDI notes | documented |
| C2 | Sliders 1–8; TUNE/DECAY · MIX · MULTIMODE | levels, tuning or decay, multi-mode values; slider 1 scrolls lists | none | documented |
| C3 | RUN/STOP, RECORD/EDIT, TAP/REPEAT | transport, recording, tap tempo, repeat | footswitches; MIDI clock in | documented |
| C4 | Module buttons: SET-UP, CASSETTE/DISK, SYNC, SAMPLE | open a module | none | documented |
| C5 | SEGMENT/SONG and the programming buttons | segment and song editing | none | documented |
| C6 | Keypad, ENTER, YES, NO, ← →, TEMPO | values and answers | none | documented |
| C7 | Display | 2 lines of 16 characters, backlit | none | documented |
| C8 | Knobs: GAIN (Sample), MIX VOLUME, METRONOME VOLUME | sample input gain; the mix out's level; the click's level | none | reported (names: [Reverb listing 106024276](https://reverb.com/item/106024276-e-mu-systems-sp-12-turbo-1985-1987), photo 1); the mix level documented ([IO1](https://wiki.jamtronix.com/sp-12/hardware/index.md#IO1)) |

## Overview

```mermaid
stateDiagram-v2
    off --> perform: power
    off --> debug_menu: power-on with the debug EPROM
    perform --> setup_menu: SET-UP
    setup_menu --> special_catalog: 23
    perform --> io_menu: CASSETTE/DISK
    perform --> sync_menu: SYNC
    perform --> sample_vu: SAMPLE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `perform` | the current segment or song and tempo | (home) | play, record, choose segments | documented; the start state inferred |
| S2 | `setup.menu` | a request for a function, 11 to 23 | SET-UP | | documented |
| S3 | `setup.function` | 11 multi-pitch, 12 multi-level, 13 exit multi mode, 14 dynamic buttons, 15 define mix, 16 select mix, 17 channel assign, 18 decay/tune select, 19 loop/truncate, 20 delete sound, 21 first song step, 22 MIDI parameters | SET-UP, function number | | documented |
| S4 | `special.catalog` | Catalog Functions, slider 1 to scroll; 12 clear all memory, 13 memory remaining, 14 write SMPTE, 15 clear sound memory, 16 clear sequences, 17 copy sound, 18 swap sounds, 19 default decay, 20 decay/tune range | SET-UP, 23 | | documented |
| S5 | `io.menu` | the Cassette/Disk module: 1 cassette, 2 disk | CASSETTE/DISK | | documented |
| S6 | `io.operation` | the operation chosen, 0 to 9 ([file-formats.md](https://wiki.jamtronix.com/sp-12/file-formats/index.md#cassette-and-disk-operations)) | CASSETTE/DISK, 2 | | documented |
| S7 | `sync.menu` | 1 internal, 2 MIDI, 3 SMPTE, 4 click | SYNC | clock source | documented |
| S8 | `sample.vu` | a VU meter; gain, assign, threshold, length, arm, force | SAMPLE | | documented |
| S9 | `debug.menu` | Diagnostic 1.6, asking for a test number (an image read shows Diagnostic 1.8 and Enter Test #) | power-on: debug EPROM in IC114 | | documented; the 1.8 texts code |
| S10 | `debug.test` | the test chosen, 01 to 17 ([boot-and-firmware.md](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#the-debug-eprom)) | power-on: debug EPROM in IC114, two digits | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `perform` | | none | documented; inferred |
| M2 | `off` | power-on: debug EPROM in IC114 | `debug.menu` | after its memory test | none | documented |
| M3 | `debug.menu` | two digits | `debug.test` | leading zero needed | none | documented |
| M4 | `debug.test` | ENTER | `debug.menu` | | none | documented |
| M5 | `perform` | SET-UP | `setup.menu` | | none | documented |
| M6 | `setup.menu` | function number | `setup.function` | 11 to 22 | none | documented |
| M7 | `setup.menu` | 23 | `special.catalog` | | none | documented |
| M8 | `special.catalog` | a function number | same | runs it; the clearing functions ask first | none | documented |
| M9 | `perform` | CASSETTE/DISK | `io.menu` | | none | documented |
| M10 | `io.menu` | 1 | `io.operation` | cassette | none | documented |
| M11 | `io.menu` | 2 | `io.operation` | disk | none | documented |
| M12 | `io.operation` | NO | same | stops the operation | none | documented |
| M13 | `perform` | SYNC | `sync.menu` | | none | documented |
| M14 | `perform` | SAMPLE | `sample.vu` | | none | documented |
| M15 | `setup.*`, `special.*` | SET-UP | `perform` | | none | documented; inferred |
| M16 | `io.*` | CASSETTE/DISK | `perform` | | none | documented; inferred |
| M17 | `sync.menu` | SYNC | `perform` | | none | documented; inferred |
| M18 | `sample.vu` | SAMPLE | `perform` | | none | documented; inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Format a 1541 disk | `io.operation` | (disk) 0 | documented |
| T2 | Back up sounds to tape | `io.operation` | (cassette) 2, then verify with 8 | documented |
| T3 | See free memory | `special.catalog` | 13 | documented |
| T4 | Move a sound to another location | `special.catalog` | 17, the source, the target, YES | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M8 | 12 clears all sequences and RAM sounds and puts the ROM sounds back in their places; 15 and 16 clear sounds or sequences | documented |
| K2 | `io.operation` | formatting erases a disk; loading replaces memory | documented |
| K3 | `debug.*` | needs the unit opened and the program EPROM taken out | documented |

## Remote navigation

No. MIDI plays sounds and can clock the sequencer; nothing presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The panel changes in later software (2.4, 2.6), such as the MIDIdisk functions |
| Q2 | How the module is left (assumed here to be the module button again, as on the SP-1200) |
