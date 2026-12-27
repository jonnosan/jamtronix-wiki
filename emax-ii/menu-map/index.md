# Emax II: menu map

For the Emax II operating system described in the 1989 operation manual. The Master module, with its Special
submodule, is mapped page by page from the manual's [Master chapter](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf);
the other modules are listed by their numbered functions from the [contents](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/18_00-Contents.pdf)
but not mapped inside. The diagnostics are from E-mu's service document ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)). Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons: Master, Sample, Digital Processing, Preset Management, Preset Definition, Dynamic Processing | open a module; pressing it again (de-activating it) returns to preset select | none | documented |
| C2 | Numeric keypad 0–9 | chooses a preset (two digits), a module's function, or a value | MIDI program change chooses a preset | documented |
| C3 | Data slider | scrolls choices and values | none | documented |
| C4 | ENTER | confirms; returns from a function to its module | none | documented |
| C5 | YES, NO | answer questions | none | documented |
| C6 | TRANSPOSE, DRIVE SELECT, LOAD BANK | function buttons beside the keypad | none | documented |
| C7 | Sequencer buttons: Play, Record, Stop, Select Sequence, Manage, Setup | the 16-track sequencer | MIDI start; song select | documented |
| C8 | Wheels, volume slider | performance | MIDI pitch bend, controllers | documented |
| C9 | Display | 2 lines of 16 characters | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power, OS loads
    play --> master_menu: Master
    master_menu --> special_menu: 9
    special_menu --> diag_code: 9
    diag_code --> diag_menu: 3629
    play --> sample_menu: Sample
    play --> digital_menu: Digital Processing
    play --> preset_man_menu: Preset Management
    play --> preset_def_menu: Preset Definition
    play --> dynamic_menu: Dynamic Processing
    play --> drive_select: DRIVE SELECT
    play --> drive_load: LOAD BANK
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | P and two digits, the current preset's name | (home) | the preset, from the keypad | documented |
| S2 | `master.menu` | the Master module, asking for a function | Master | | documented |
| S3 | `master.tune` | tuning in cents | Master, 1 | +45 to −48 cents | documented |
| S4 | `master.memory` | free sample words and preset bytes | Master, 2 | | documented |
| S5 | `master.velocity` | velocity curve 01–14, and the velocity of each key played | Master, 3 | the curve, stored with the preset | documented |
| S6 | `master.erase-all` | a question before clearing all memory | Master, 4 | | documented |
| S7 | `master.format` | a warning, then the drive to format | Master, 5 | floppy (SCSI 0) or a hard disk ID | documented |
| S8 | `master.erase-hd` | the hard-disk bank to erase | Master, 6 | | documented |
| S9 | `master.bird-run` | a joke page | Master, 7 | | documented |
| S10 | `master.backup` | Backup/Restore, functions 0–9 | Master, 8 | custom backup, hard disk to hard disk or floppy, restore | documented |
| S11 | `special.menu` | Special, offering 1 to 8 | Master, 9 | | documented |
| S12 | `special.copy-software` | Copy Software: warns that memory is erased, then source and target drives | Master, 9, 1 | | documented |
| S13 | `special.midi-master` | MIDI Master: one channel for the unit, overflow, bank load by program change | Master, 9, 2 | | documented |
| S14 | `special.recalibrate` | the control to calibrate | Master, 9, 3 | wheels, pedal, sliders, footswitch type, LCD contrast | documented |
| S15 | `special.audition` | Audition Note | Master, 9, 4 | the note; keys 0–9 play it | documented |
| S16 | `special.analyzer` | MIDI Analyzer, In or Out, then the messages | Master, 9, 5 | | documented |
| S17 | `special.boot-id` | the preferred boot drive | Master, 9, 6 | SCSI 0 (floppy) to 7; ENTER stores it | documented |
| S18 | `special.headroom` | headroom, 0–15 dB | Master, 9, 7 | | documented |
| S19 | `special.install` | Install Disk | Master, 9, 8 | | documented |
| S20 | `special.version` | the operating system version | Master, 9, data slider to the top | | documented |
| S21 | `diag.code` | Emax2Diagnostics, asking for a code | Master, 9, 9 | | documented ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)) |
| S22 | `diag.menu` | Emax2Diagnostics and a test number: 1 bank RAM, 2 GRAM, 3 RS-422, 4 floppy write/verify, 5 floppy verify, 6 panel, 7 adjust features, 8 HD diagnostics (its own list of 8), 9 serial number | Master, 9, 9, 3629 | the test, by keypad or by slider and ENTER | documented ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)) |
| S23 | `sample.menu` | Sample: 1 VU and gain, 2 place sample, 3 rate, 4 length, 5 threshold, 6 arm, 7 force, 8 stop, 0 change sample | Sample | | documented |
| S24 | `digital.menu` | Digital Processing: 0 change voice, 1 truncate, 2 loop, 3 release loop, 4 loop mode, 5 taper, 6 splice, 7 combine, 8 crossfade loop, 9 digital effects | Digital Processing | | documented |
| S25 | `preset-man.menu` | Preset Management: 1 load, 2 save compressed, 3 create, 4 erase, 5 copy, 6 rename, 7 size, 8 save all 16-bit | Preset Management | | documented |
| S26 | `preset-def.menu` | Preset Definition: 1 copy voice, 2 edit assignment, 3 erase voice, 4 stereo voice, 5 crossfade, 6 arpeggiator, 7 MIDI, 8 pitch-bend range, 9 realtime controls, 0 stack presets | Preset Definition | | documented |
| S27 | `dynamic.menu` | Dynamic Processing, two-digit functions: 00 change voice, 11 attenuation, tuning and delay, 12 VCA envelope, 13 filter, 14 filter envelope, 15 LFO, 16 LFO destinations, 17–18 velocity, 19 pan, 20 chorus, 21 keyboard mode, 22 control enable | Dynamic Processing | | documented |
| S28 | `drive.select` | the SCSI drive to use, 0 being the floppy | DRIVE SELECT | | documented |
| S29 | `drive.load` | the bank to load | LOAD BANK | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power, OS loads | `play` | a formatted disk in the floppy drive or on the boot SCSI ID | none | documented |
| M2 | `play` | Master | `master.menu` | | none | documented |
| M3 | `master.menu` | 1 | `master.tune` | | none | documented |
| M4 | `master.menu` | 2 | `master.memory` | | none | documented |
| M5 | `master.menu` | 3 | `master.velocity` | | none | documented |
| M6 | `master.menu` | 4 | `master.erase-all` | | none | documented |
| M7 | `master.menu` | 5 | `master.format` | | none | documented |
| M8 | `master.menu` | 6 | `master.erase-hd` | | none | documented |
| M9 | `master.menu` | 7 | `master.bird-run` | | none | documented |
| M10 | `master.menu` | 8 | `master.backup` | | none | documented |
| M11 | `master.menu` | 9 | `special.menu` | | none | documented |
| M12 | `special.menu` | 1 | `special.copy-software` | | none | documented |
| M13 | `special.menu` | 2 | `special.midi-master` | | none | documented |
| M14 | `special.menu` | 3 | `special.recalibrate` | | none | documented |
| M15 | `special.menu` | 4 | `special.audition` | | none | documented |
| M16 | `special.menu` | 5 | `special.analyzer` | | none | documented |
| M17 | `special.menu` | 6 | `special.boot-id` | | none | documented |
| M18 | `special.menu` | 7 | `special.headroom` | | none | documented |
| M19 | `special.menu` | 8 | `special.install` | | none | documented |
| M20 | `special.menu` | data slider to the top | `special.version` | | none | documented |
| M21 | `special.menu` | 9 | `diag.code` | not offered on the menu: one past the last item | none | documented |
| M22 | `diag.code` | 3629 | `diag.menu` | | none | documented |
| M23 | `master.*`, `special.*` | ENTER | `master.menu` | after a function | none | documented |
| M24 | `master.*`, `special.*`, `diag.*` | Master | `play` | | none | documented; for `diag.*` inferred |
| M25 | `play` | Sample | `sample.menu` | | none | documented |
| M26 | `play` | Digital Processing | `digital.menu` | | none | documented |
| M27 | `play` | Preset Management | `preset-man.menu` | | none | documented |
| M28 | `play` | Preset Definition | `preset-def.menu` | | none | documented |
| M29 | `play` | Dynamic Processing | `dynamic.menu` | | none | documented |
| M30 | `sample.menu` | Sample | `play` | | none | documented |
| M31 | `digital.menu` | Digital Processing | `play` | | none | documented |
| M32 | `preset-man.menu` | Preset Management | `play` | | none | documented |
| M33 | `preset-def.menu` | Preset Definition | `play` | | none | documented |
| M34 | `dynamic.menu` | Dynamic Processing | `play` | | none | documented |
| M35 | `play` | DRIVE SELECT | `drive.select` | | none | documented |
| M36 | `play` | LOAD BANK | `drive.load` | | none | documented |
| M37 | `drive.*` | ENTER | `play` | the drive is chosen or the bank loads | none | documented |
| M38 | `play` | two digits on the keypad | same | another preset | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS version | `special.menu` | move the data slider all the way up | documented |
| T2 | Update the OS on your disks | `special.copy-software` | source drive with the new OS, then each target | documented |
| T3 | Boot from the hard disk by default | `special.boot-id` | choose the ID, ENTER | documented |
| T4 | Check incoming MIDI | `special.analyzer` | choose In, ENTER | documented |
| T5 | Back up a hard disk to floppies | `master.backup` | 6, 7 or 8 | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `master.erase-all` | clears all presets, voices, samples and sequences in memory | documented |
| K2 | `master.format` | erases the disk chosen, floppy or hard disk, and writes the running OS on it | documented |
| K3 | `master.erase-hd` | erases a hard-disk bank | documented |
| K4 | `special.copy-software` | clears memory before loading the OS | documented |
| K5 | `special.install` | changes what the unit enables; use only E-mu's disks | documented; inferred |
| K6 | `diag.menu` | test 4 destroys the floppy's data; HD test 4 destroys the hard disk's; HD test 3 may; test 7 rewrites the enabled options; leaving the HD read test with ENTER turns error correction back on | documented |
| K7 | `special.midi-master` | with HD Load set, a program change to that preset makes the next one load a hard-disk bank, replacing memory | documented |
| K8 | `master.backup` | Floppy Restore overwrites hard-disk banks | documented |

## Remote navigation

No. No documented or reported message presses a key or reads the display. Program change chooses presets, and the
SysEx on [midi-undocumented.md](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md) edits parameters without moving the panel.

## Open questions

| ID | Question |
|---|---|
| Q2 | How the sequencer's Manage and Setup functions are reached from the panel |
| Q3 | Whether the Emax command `00`–`08` requests (machine status included) work on the Emax II |
