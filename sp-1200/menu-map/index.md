# SP-1200: menu map

For E-mu's 1987 software, from the [owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)
and, for the power-on diagnostics, the [service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010);
rows marked R are the Rossum reissue's additions, from its [documentation page](https://www.rossum-electro.com/pages/documentation)
and, for the Special functions 26 to 29, from the texts in the reissue's firmware 1.04 ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read), code).
Complete at the level of modules, functions, Special functions and the two boot-EPROM modes; the programming module's
step and song editing is not mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Play buttons (8), SELECT (bank A–D) | play the 32 sounds; with dynamics on, force sets loudness | MIDI notes 36–67 | documented |
| C2 | Sliders 1–8, TUNE/DECAY · MIX · MULTI MODE | levels, tuning or decay, multi-mode values; slider 1 also scrolls lists | none | documented |
| C3 | RUN/STOP, RECORD, TAP/REPEAT | transport, recording, tap tempo or repeat | MIDI start, stop; footswitches | documented |
| C4 | Module buttons: SET-UP, DISK, SYNC, SAMPLE | open a module, which asks for a function number | none | documented |
| C5 | SEGMENT/SONG and the programming buttons | segment or song mode; erase, copy, swing, time signature, step program, song editing | song select | documented |
| C6 | Keypad 0–9, ENTER, YES, NO, ← → , TEMPO | values, answers, cursor | none | documented |
| C7 | Display | 2 lines of 16 characters, backlit | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> boot: power-on, no key
    boot --> perform: insert the OS disk
    off --> diag: power-on SETUP
    boot --> diag: SETUP
    off --> importer: power-on DISK
    boot --> importer: DISK
    perform --> setup: SET-UP
    setup --> special: 23
    perform --> disk: DISK
    perform --> sync: SYNC
    perform --> sample: SAMPLE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `boot` | a request for a disk | power-on: no key | | documented |
| S2 | `perform` | the current segment or song and tempo | (home) | play, record, choose segments | documented; that it is the state after loading inferred |
| S3 | `setup.menu` | a request for a function, 11 to 23 | SET-UP | | documented |
| S4 | `setup.function` | the page of the function chosen: 11 multi-pitch, 12 multi-level, 13 exit multi mode, 14 dynamic buttons, 15 define mix, 16 select mix, 17 channel assign, 18 decay/tune select, 19 loop/truncate, 20 delete sound, 22 MIDI parameters | SET-UP, function number | | documented |
| S5 | `special.catalog` | Catalog Functions, slider 1 to scroll; keying a number runs it: 12 clear all memory, 13 memory remaining, 14 write SMPTE, 15 clear sound memory, 16 clear sequences, 17 copy sound, 18 swap sounds, 19 default decay, 20 initial decay/tune, 21 name sound, 22 dynamic allocation, 23 send a sound dump, 24 request a sound dump, 25 reverse sound | SET-UP, 23 | | documented |
| S6 | `special.version` | the software version | SET-UP, 23, slider 1 to the end | | documented |
| S7 | `disk.menu` | the Disk module | DISK | | documented |
| S8 | `disk.format` | Format Disk, asking yes or no; NO goes on to Copy Software | DISK, 9 | | documented |
| S9 | `sync.menu` | the Sync module: 1 internal, 2 MIDI, 3 SMPTE, 4 click | SYNC | clock source | documented |
| S10 | `sample.vu` | a VU meter with peak hold; 1 and 3 gain, 2 assign, 4 threshold, 5 length, 7 arm, 9 force | SAMPLE | | documented |
| S11 | `diag.cpu-ram` | test 1, CPU RAM, `0x2000`–`0xFFFF`; errors give the address and chip | power-on: SETUP | | documented |
| S12 | `diag.rom` | test 2, the ROM checksum | power-on: SETUP, ENTER | | documented |
| S13 | `diag.sound-ram` | test 3, sound RAM, two passes, a few minutes | power-on: SETUP, ENTER x2 | | documented |
| S14 | `diag.button` | test 4, the name of each button or footswitch pressed | power-on: SETUP, ENTER x3 | | documented |
| S15 | `diag.lcd` | test 5, every dot lit | power-on: SETUP, ENTER x4 | | documented |
| S16 | `diag.led` | test 6, an LED chase | power-on: SETUP, ENTER x5 | | documented |
| S17 | `diag.slider` | test 7, the eight slider values, 0–127 | power-on: SETUP, ENTER x6 | | documented |
| S18 | `diag.sample-trim` | test 8, the sample offset, to be trimmed with RT1 to about 800 | power-on: SETUP, ENTER x7 | | documented |
| S19 | `diag.midi` | test 9, MIDI loop-back: In to Out, then ENTER; ← repeats | power-on: SETUP, ENTER x8 | | documented |
| S20 | `diag.smpte` | test 10, SMPTE loop-back at 30 and 24 frames; ← repeats | power-on: SETUP, ENTER x9 | | documented |
| S21 | `diag.dynamic` | test 11, each play button's force, 0–200 | power-on: SETUP, ENTER x10 | | documented |
| S22 | `diag.floppy` | test 12: 1 verify only, 2 write and verify, 3 back | power-on: SETUP, ENTER x11 | | documented |
| S23 | `importer.source` | 1 cassette, 2 MidiDisk | power-on: DISK | | documented |
| S24 | `importer.menu` | 1 sequences, 2 sounds, 3 make disk | power-on: DISK, 1 | | documented |
| S25 | `reissue.eeprom` | R: the EEPROM update prompts | power-on: SYNC | | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| S26 | `special.lcd` | R: LCD Control, with the backlight colour and a brightness in per cent | SET-UP, 23, 26 | backlight colour, brightness | code (1.04); documented that 26 sets the backlight ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| S27 | `special.folder` | R: Create Folder, asking whether to make a subfolder, the name set with slider 1 and the arrows | SET-UP, 23, 27 | | code (1.04) |
| S28 | `special.update` | R: Update Software, asking for a card with the new software and ENTER, then a power cycle | SET-UP, 23, 28 | | code (1.04); documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| S29 | `special.legacy` | R: Receive Legacy Bank, waiting for a transfer over MIDI; ENTER cancels | SET-UP, 23, 29 | | code (1.04) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `boot` | | none | documented |
| M2 | `boot` | insert the OS disk | `perform` | the OS loads | none | documented |
| M3 | `off` | power-on: SETUP | `diag.cpu-ram` | | none | documented |
| M4 | `boot` | SETUP | `diag.cpu-ram` | before a disk goes in | none | documented |
| M5 | `diag.*` | ENTER | next | each test, in order | none | documented |
| M6 | `diag.floppy` | 3 | `diag.button` | the manual also says it goes back to test 1 | none | documented |
| M7 | `diag.floppy` | 1 | same | verify passes until 3 is held | none | documented |
| M8 | `diag.floppy` | 2 | same | write and verify passes | none | documented |
| M9 | `off` | power-on: DISK | `importer.source` | | none | documented |
| M10 | `boot` | DISK | `importer.source` | before a disk goes in | none | documented |
| M11 | `importer.source` | 1 | `importer.menu` | cassette into SMPTE In | none | documented |
| M12 | `importer.source` | 2 | `importer.menu` | MidiDisk | none | documented |
| M13 | `importer.menu` | 3 | same | writes what was loaded to the disk in the drive | none | documented |
| M14 | `perform` | SET-UP | `setup.menu` | | none | documented |
| M15 | `setup.menu` | function number | `setup.function` | 11 to 22 | none | documented |
| M16 | `setup.menu` | 23 | `special.catalog` | | none | documented |
| M17 | `special.catalog` | slider 1 to the end | `special.version` | | none | documented |
| M18 | `special.catalog` | a function number | same | runs it, with a question first for the clearing functions | none | documented |
| M19 | `perform` | DISK | `disk.menu` | | none | documented |
| M20 | `disk.menu` | 9 | `disk.format` | | none | documented |
| M21 | `disk.menu` | 0 to 8 | same | load, save or catalog | none | documented; numbering partly inferred |
| M22 | `perform` | SYNC | `sync.menu` | | none | documented |
| M23 | `perform` | SAMPLE | `sample.vu` | | none | documented |
| M24 | `setup.*`, `special.*` | SET-UP | `perform` | | none | documented |
| M25 | `disk.*` | DISK | `perform` | | none | documented |
| M26 | `sync.menu` | SYNC | `perform` | | none | documented |
| M27 | `sample.vu` | SAMPLE | `perform` | | none | documented |
| M28 | `off` | power-on: TUNE/MIX/MULTI | `perform` | R: filter envelopes off; firmware 1.02 on | none | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| M29 | `off` | power-on: SYNC | `reissue.eeprom` | R only | none | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| M30 | `special.catalog` | 28 | `special.update` | R: Update Software from the memory card | none | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| M31 | `special.catalog` | 26 | `special.lcd` | R | none | code (1.04); documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| M32 | `special.catalog` | 27 | `special.folder` | R | none | code (1.04) |
| M33 | `special.catalog` | 29 | `special.legacy` | R | none | code (1.04) |
| M34 | `special.legacy` | ENTER | `special.catalog` | R: cancels the wait; where it returns is not traced | none | code (1.04); the return state inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the software version | `special.version` | read it | documented |
| T2 | Test a unit | `diag.cpu-ram` | ENTER through the tests | documented |
| T3 | Import SP-12 work | `importer.menu` | 1 or 2 for each tape, then 3 with a formatted disk in | documented |
| T4 | Send a sound to another sampler | `special.catalog` | 23, then the sound's play button | documented |
| T5 | Update the OS on your disks | `disk.format` | NO, then YES to Copy Software for each disk | documented |
| T6 | See free memory | `special.catalog` | 13 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M8 | write and verify destroys everything on the floppy; switching off during it may unformat the disk | documented |
| K2 | M13 | overwrites both the sequences and the sounds on the disk, even if only one kind was loaded | documented |
| K3 | M18 | 12, 15 and 16 clear memory; 17 and 25 change sounds in place; 24 replaces a sound | documented |
| K4 | `disk.format` | YES formats the disk in the drive | documented |
| K5 | `reissue.eeprom` | updates the EEPROM; Rossum advises against doing it needlessly | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| K6 | `special.update` | R: replaces the reissue's firmware with the file on the card | documented ([Rossum](https://www.rossum-electro.com/pages/documentation)) |
| K7 | `special.legacy` | R: a received bank very probably replaces the sounds and sequences in memory | inferred |

## Remote navigation

No. MIDI plays sounds, selects songs and runs the sequencer; no message presses a key or reads the display, and the
diagnostics and importer need hands on the panel at power-on. In the reissue's 1.04 the display is only written, apart from its busy flag, and no message
that reads it or presses a key was found (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | What SET-UP 21 is in the SP-1200 (on the SP-12 it sets the first song step) |
| Q2 | Where test 12 returns to (M6) |
| Q3 | The reissue's memory-card pages (load, save, catalog, rename, delete), whose texts are in 1.04 but not yet mapped |
