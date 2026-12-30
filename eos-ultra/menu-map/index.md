# E-mu EOS Ultra series: menu map

The boot loader's prompts and the top level of EOS 4.x on an Ultra, at page level, from E-mu's EOS 4.0 manual, its 4.7 addendum,
the E-Loader manual and the technical documents; nothing was watched on a unit. The menus below the modules are those of the
Classic EOS, mapped in full in the [E6400 menu map](https://wiki.jamtronix.com/e6400/menu-map/index.md); the Ultras add effects and RFX pages, the Beat Munger
and MIDI triggers, not mapped here. Soft keys are named by their labels. Sources: [sources.md](https://wiki.jamtronix.com/eos-ultra/sources/index.md).

The panel drawing is the E6400's: E-mu's Ultra parts list gives the Ultra front panel the same parts as the E6400's (38 switches,
8 red and 2 green LEDs, the 240 × 64 LCD, the same bezel, insert panel, mounting plate and knobs), with its own overlay and lens
(documented: technical documents, pp. 114–115 and 136–137). The printed names drawn are the E6400 overlay's; the Ultra overlay was
not read.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Preset Manage, Sample Manage, Preset Edit, Sample Edit, Master, Disk | the six modules | remote-panel key press | documented; reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| C2 | F1–F6 | the soft keys | remote-panel key press | documented; reported |
| C3 | Enter, Exit | confirm, back; Enter held at power-on asks for an OS over MIDI | remote-panel key press (not at power-on) | documented; reported |
| C4 | Cursor keys, data wheel, Inc, Dec, keypad | fields and values | remote-panel key press and wheel | documented; reported |
| C5 | Assignable keys, Audition | jump to a chosen screen; play | remote-panel key press | documented; reported |
| C6 | ASCII keyboard (D-WAM socket) | the panel's functions and naming | — | documented |
| C7 | Previous Page, Next Page | the pages of a group | remote-panel key press | documented |
| C8 | Volume | the output level | none | documented |
| C9 | floppy drive | banks, MIDI, WAVE and AIFF files, OS updates | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power
    off --> loader_floppy: OS floppy in
    off --> loader_midi: Enter held
    loader_floppy --> main: Enter, then Burn
    loader_midi --> main: download, then commit
    main --> master: Master
    main --> disk: Disk
    main --> preset_manage: Preset Manage
    main --> preset_edit: Preset Edit
    main --> sample_manage: Sample Manage
    main --> sample_edit: Sample Edit
    master --> tests: Utils, Tests
    master --> flash: Bank, Flash
    disk --> format: Utilities, Format
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the preset screen, or the multimode mixer | (home) | preset, channel mix | documented |
| S2 | `loader-floppy` | "Update FLASH from floppy?", then "Loading OS…", then "Burn to flash?" | power-on: OS floppy in | – | documented (4.7 addendum) |
| S3 | `loader-midi` | "Download OS from MIDI?", then "Searching for OS…", progress, a checksum | power-on: Enter | – | documented (E-Loader manual); reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta)) |
| S4 | `master` | the Master module | Master | – | documented |
| S5 | `tests` | the diagnostics password, then the tests | Master, Utils, Tests | the tests in [boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#boot-sequence) | documented |
| S6 | `flash` | Resident Flash: presets, sequences, RFX plug-ins; Erase | Master, Bank, Flash | – | documented (4.7 addendum) |
| S7 | `disk` | the disk browser | Disk | – | documented |
| S8 | `format` | Format: FAT or E-mu file system | Disk, Utilities, Format | file system type | documented (4.7 addendum) |
| S9 | `preset-manage` | preset list | Preset Manage | – | documented |
| S10 | `preset-edit` | the preset editor | Preset Edit | – | documented |
| S11 | `sample-manage` | sample list | Sample Manage | – | documented |
| S12 | `sample-edit` | the waveform and tools | Sample Edit | – | documented |
| S13 | `master.utils` | the Master module's Utilities soft keys | Master, Utils | – | documented |
| S14 | `master.bank` | the Master module's Bank soft keys | Master, Bank | – | documented |
| S15 | `disk.utils` | the Disk module's Utilities soft keys | Disk, Utilities | – | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `main` | | none | documented |
| M2 | `off` | power-on: OS floppy in | `loader-floppy` | | none | documented |
| M3 | `off` | power-on: Enter | `loader-midi` | | none | documented |
| M4 | `loader-floppy` | Enter, then Enter at "Burn to flash?" | `main` | the flash is rewritten | none | documented |
| M5 | `loader-midi` | the download, then Enter to commit | `main` | the flash is rewritten | an OS by MIDI File Dump | documented |
| M6 | any | Master | `master` | | remote-panel key press | documented; reported |
| M7 | `master` | Utils | `master.utils` | | remote-panel key press | documented |
| M8 | `master.utils` | Tests | `tests` | | remote-panel key press | documented |
| M9 | `master` | Bank | `master.bank` | | remote-panel key press | documented |
| M10 | `master.bank` | Flash | `flash` | | remote-panel key press | documented |
| M11 | any | Disk | `disk` | | remote-panel key press | documented; reported |
| M12 | `disk` | Utilities | `disk.utils` | | remote-panel key press | documented |
| M13 | `disk.utils` | Format | `format` | | remote-panel key press | documented |
| M14 | any | Preset Manage | `preset-manage` | | remote-panel key press | documented |
| M15 | any | Preset Edit | `preset-edit` | | remote-panel key press | documented |
| M16 | any | Sample Manage | `sample-manage` | | remote-panel key press | documented |
| M17 | any | Sample Edit | `sample-edit` | | remote-panel key press | documented |
| M18 | `master`, `disk` | Exit | `main` | | remote-panel key press | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Install an OS over MIDI | `loader-midi` | send the `.dli` with E-Loader or [emu.tools](https://www.emu.tools/) | documented; reported |
| T2 | Erase RFX plug-ins before installing 4.7 | `flash` | Erase, RFX Plugin, OK | documented |
| T3 | Make a disk a PC can read | `format` | FAT, OK | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M4, M5 | the OS flash is rewritten; a failed transfer leaves the loader waiting for another | documented; inferred |
| K2 | `format` | erases the disk | documented |
| K3 | `flash` | Erase removes the flash objects chosen | documented |
| K4 | `tests` | AutoTest and the hard-disk write test destroy the disk's data | documented |

## Remote navigation

Yes, by the reported remote front panel ([midi-undocumented.md](https://wiki.jamtronix.com/eos-ultra/midi-undocumented/index.md#remote-front-panel)): keys, wheel and screen
reads, worked on an E4XT Ultra and an E5000 by others. The exact bytes for the Classic are in the
[E6400 menu map](https://wiki.jamtronix.com/e6400/menu-map/index.md#remote-navigation); they have not been checked on an Ultra here. Nothing remote reaches the
loader prompts, which come before EOS runs.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `tests` | on the Classic, a running test stops SysEx being read ([e6400](https://wiki.jamtronix.com/e6400/menu-map/index.md#traps-for-a-script)); assumed the same here | yes, by key presses | the panel or the power switch | inferred |
| X2 | `loader-midi` | the loader waits for an OS | no: it needs Enter held at power-on | power off | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The Ultra-only pages (effects, RFX, Beat Munger, MIDI triggers) and their soft keys |
| Q2 | Whether the remote panel's key codes on an Ultra match the Classic's |
