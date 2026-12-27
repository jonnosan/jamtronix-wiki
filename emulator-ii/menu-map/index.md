# Emulator II: menu map

For operating system 3.1 (3.1 HD on the hard-disk model), from the restored [EII+ owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html):
its contents list, the MIDI set-up pages and the hard-disk supplement. Only the parts read are mapped: the module
level, MIDI set-up, the hard-disk functions and the Special module. Button names are as the manual gives them;
nothing was watched on a unit.

The panel works by modules: a module button is pressed, then the keypad picks a function by number, and pressing
the module button again leaves it (documented: [owner's manual, guided tour](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Module buttons (Sample, Digital Processing, Analog Processing, Preset Definition, Disk, Sequencer, Special and others) | open a module | none | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| C2 | Keypad 0–9 | function numbers and values | none | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126)) |
| C3 | Sliders A–D | move through a page's options and set values | none | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126)) |
| C4 | Keyboard, wheels, pedal, footswitch | play; MIDI notes and controllers do the same | MIDI | documented; reported ([Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| C5 | Backlit LCD | shows the page | none | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power, boot a disk
    play --> preset_definition: Preset Definition
    preset_definition --> play: Preset Definition
    play --> disk: Disk
    disk --> play: Disk
    play --> special: Special
    special --> play: Special
    play --> sequencer: Sequencer
    sequencer --> play: Sequencer
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset | (home) | choose a preset | documented |
| S2 | `preset-definition.menu` | Preset Definition, waiting for a function number | Preset Definition | | documented |
| S3 | `preset-definition.midi` | MIDI set-up | Preset Definition, 30 | basic channel, mode, patch change, local control, transmit reset | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126)) |
| S4 | `disk.menu` | Disk module | Disk | | documented |
| S5 | `disk.get-bank-2` | get a bank from drive 2 (the hard disk on an EII+HD) | Disk, 2 | which bank | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S6 | `disk.save-bank` | save the bank | Disk, 7 | where to | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S7 | `disk.format-floppy` | format a floppy on a hard-disk system | Disk, 8 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S8 | `special.menu` | Special module; its catalogue lists what it holds | Special | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)) |
| S9 | `special.copy-hd-software` | Special 17: copy the hard-disk software | Special, 17 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S10 | `special.hd-backup` | Special 18: automatic hard-disk backup | Special, 18 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S11 | `special.enter-error-list` | Special 19: enter the drive's error list | Special, 19 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S12 | `special.error-scan` | Special 20: scan the hard disk for errors | Special, 20 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S13 | `special.error-location` | Special 21: show where hard-disk errors are | Special, 21 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S14 | `special.format-hd` | Special 22: format the hard disk | Special, 22 | | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| S15 | `sequencer.menu` | Sequencer module | Sequencer | setup: external clock, auto-correct (setup 3), SMPTE start (setup 5) | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power, boot a disk | `play` | the OS loads from the floppy, or from the hard disk with drive 1 empty | none | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| M2 | `play` | Preset Definition | `preset-definition.menu` | | none | documented |
| M3 | `preset-definition.menu` | 30 | `preset-definition.midi` | | none | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126)) |
| M4 | `preset-definition.*` | Preset Definition | `play` | | none | documented |
| M5 | `play` | Disk | `disk.menu` | | none | documented |
| M6 | `disk.menu` | 2 | `disk.get-bank-2` | | none | documented |
| M7 | `disk.menu` | 7 | `disk.save-bank` | | none | documented |
| M8 | `disk.menu` | 8 | `disk.format-floppy` | | none | documented |
| M9 | `disk.*` | Disk | `play` | | none | documented |
| M10 | `play` | Special | `special.menu` | | none | documented |
| M11 | `special.menu` | 17 | `special.copy-hd-software` | | none | documented |
| M12 | `special.menu` | 18 | `special.hd-backup` | | none | documented |
| M13 | `special.menu` | 19 | `special.enter-error-list` | | none | documented |
| M14 | `special.menu` | 20 | `special.error-scan` | | none | documented |
| M15 | `special.menu` | 21 | `special.error-location` | | none | documented |
| M16 | `special.menu` | 22 | `special.format-hd` | | none | documented |
| M17 | `special.*` | Special | `play` | | none | documented |
| M18 | `play` | Sequencer | `sequencer.menu` | | none | documented |
| M19 | `sequencer.menu` | Sequencer | `play` | | none | documented |
| M20 | `play` | program change on the preset's channel | same | another preset, if patch change is on | MIDI program change | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set a preset's MIDI channel | `preset-definition.midi` | keypad 01–16 | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=126)) |
| T2 | Stop it following another unit's program changes | `preset-definition.midi` | patch change: no | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127)) |
| T3 | See which special functions this OS has | `special.menu` | call up its catalogue | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)) |
| T4 | Load a bank from the hard disk | `disk.get-bank-2` | pick the bank | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `special.format-hd` | erases the hard disk | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| K2 | `special.enter-error-list` | changes the drive's list of bad places | documented; inferred (effect) |
| K3 | `disk.format-floppy` | erases the floppy | documented |
| K4 | `disk.save-bank` | overwrites the bank saved there | inferred |
| K5 | `off` with a write under way | a power cut during a hard-disk write can crash the disk; recovery is by the hard-disk software floppy | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |

## Remote navigation

No key-press or screen-read message is documented. MIDI chooses presets and plays notes; editors work over the
RS-422 port by a protocol that is not published (reported: [gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The function numbers of the other modules, and Special 1–16 |
| Q2 | How the debug ROM's menus look |
