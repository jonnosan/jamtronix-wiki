# Casio FZ-10M: menu map

Modes, sub-modes and their functions from the FZ-1 owner's manual, and the System Tools menu from the FZ-1 service manual; no unit was watched and no version is named. The FZ-10M runs the same menus (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); the ROM version B program holds the EFFECT/MIDI, MIDI FUNCTION, dump-device and REMOTE MODE menu text (code). The rack panel is drawn in the FZ-20M service manual (documented); the FZ-10M is taken to have the same front (inferred), and MAME's FZ-10M input map has the same keys: the numeric keys, +/Yes and −/No, the cursors, ENTER, Escape, DISPLAY, PLAY, MODIFY, CALL/SET MENU, TRANSPOSE and TUNE (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)). Complete at the level of sub-modes and functions.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, MODIFY | the two modes | none | documented |
| C2 | Cursor keys, ENTER, ESCAPE | move the cursor; go down a level; go up a level | none | documented |
| C3 | Value slider, value keys (− / NO, + / YES), ten-keys | values, answers, numbers | none | documented |
| C4 | DISPLAY | page the display; held at power-on, adds System Tools | none | documented (FZ-1 owner's manual; FZ-1 and FZ-20M service manuals) |
| C5 | TUNE, TRANSPOSE, CALL/SET MENU | tuning; transposition; stored menu shortcuts | none | documented (FZ-1) |
| C6 | Volume, sampling level sliders | output, input | none | documented (FZ-1) |
| C7 | LCD, 96 × 64 dots | menus, values, waveforms | none: no read-back found | documented (FZ-1); the rack's position documented (FZ-20M service manual) |
| C8 | POWER | on, off; with DISPLAY held, System Tools | none | documented (FZ-20M service manual) |

## Overview

```mermaid
stateDiagram-v2
    off --> modify_menu: power
    off --> modify_menu_tools: DISPLAY held
    modify_menu --> modify: ENTER on an item
    modify --> modify_menu: ESCAPE
    modify_menu --> play: PLAY
    play --> modify_menu: MODIFY
    modify_menu_tools --> system_tools: SYSTEM TOOLS
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `modify.menu` | MAIN MENU: SOURCE SELECT, VOICE EDIT, BANK EDIT, EFFECT/MIDI, DATA DUMP, OPT SOFTWARE | (home) | nothing | documented (service manual figure); inferred (the state at a normal power-on) |
| S2 | `modify.source-select` | functions | SOURCE SELECT then ENTER | sampling, wave synthesis, mix write, cross-mix write, reverse write | documented |
| S3 | `modify.voice-edit` | functions | VOICE EDIT then ENTER | define voice, truncate, DCA and DCF envelopes, loop, LFO, velocity, tune, keyboard, dump, copy, delete, replace | documented |
| S4 | `modify.bank-edit` | functions | BANK EDIT then ENTER | define bank, areas: voice, original, highest, lowest key, touch, level, MIDI and output channel; dump, copy, delete | documented |
| S5 | `modify.effect-midi` | functions | EFFECT/MIDI then ENTER | bend range, mod wheel, aftertouch, foot volume, MIDI function, dump effect | documented |
| S6 | `modify.data-dump` | functions | DATA DUMP then ENTER | full, bank, voice, effect dump (load, save, merge, verify, erase); select device (disk, MIDI, port; remote mode); format disk | documented |
| S7 | `modify.opt-software` | the loaded optional program's menu | OPT SOFTWARE then ENTER | whatever the program offers (diagnostics, HDD Operator on the FZ-20M) | documented (service manual) |
| S8 | `play` | bank play, voice play, load execute | PLAY | which bank or voice plays; load everything from disk | documented |
| S9 | `modify.menu-tools` | MAIN MENU with SYSTEM TOOLS added | power-on: DISPLAY | nothing | documented (FZ-1 and FZ-20M service manuals) |
| S10 | `system-tools` | FLOPPY CHECK, LCD CHECK; the ROM version | power-on: DISPLAY, SYSTEM TOOLS then ENTER | floppy read or write test by logical sector; LCD test | documented (FZ-1 and FZ-20M service manuals); both items and the version text are in the FZ-10M program (code) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `modify.menu` | | none | inferred |
| M2 | `off` | power-on: DISPLAY | `modify.menu-tools` | | none | documented (FZ-1 and FZ-20M service manuals) |
| M3 | `modify.menu`, `modify.menu-tools` | SOURCE SELECT then ENTER | `modify.source-select` | | none | documented |
| M4 | `modify.menu`, `modify.menu-tools` | VOICE EDIT then ENTER | `modify.voice-edit` | | none | documented |
| M5 | `modify.menu`, `modify.menu-tools` | BANK EDIT then ENTER | `modify.bank-edit` | | none | documented |
| M6 | `modify.menu`, `modify.menu-tools` | EFFECT/MIDI then ENTER | `modify.effect-midi` | | none | documented |
| M7 | `modify.menu`, `modify.menu-tools` | DATA DUMP then ENTER | `modify.data-dump` | | none | documented |
| M8 | `modify.menu`, `modify.menu-tools` | OPT SOFTWARE then ENTER | `modify.opt-software` | a program file is loaded | none | documented |
| M9 | `modify.menu-tools` | SYSTEM TOOLS then ENTER | `system-tools` | | none | documented (FZ-1 service manual) |
| M10 | `modify.source-select`, `modify.voice-edit`, `modify.bank-edit`, `modify.effect-midi`, `modify.data-dump` | ESCAPE | `modify.menu` | from a function's top level | none | documented |
| M11 | `modify.*`, `system-tools` | PLAY | `play` | | none | documented |
| M12 | `play` | MODIFY | `modify.menu` | | none | documented |
| M13 | `system-tools` | ESCAPE | `modify.menu-tools` | | none | inferred |
| M14 | `play` | LOAD EXECUTE, ENTER, YES | same | loads every item on the disk | none | documented |
| M15 | `modify.data-dump` | FORMAT DISK, FORMAT EXEC, YES | same | erases the disk | none | documented |
| M16 | any | a computer sends a remote load or merge command | same | in remote mode, the unit loads what arrives | `F0 44 02 00 7n 7F …` | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a disk | `play` | LOAD EXECUTE, ENTER, YES | documented |
| T2 | Send everything to another FZ | `modify.data-dump` | select device MIDI (or PORT); FULL DUMP, save on this unit, load on the other | documented |
| T3 | Let a computer drive dumps | `modify.data-dump` | SELECT DEVICE, REMOTE MODE | documented |
| T4 | Read the ROM version | `system-tools` | shown in the menu | documented (FZ-1 service manual) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M15 | the disk is erased | documented |
| K2 | M14 | what is in memory is replaced | documented |
| K3 | `system-tools` | the floppy check's write test destroys the disk in the drive | documented (FZ-1 service manual) |
| K4 | M16 | memory is replaced by what the computer sends | documented |

## Remote navigation

No. MIDI and the port carry notes and data dumps; in remote mode a computer can start a save, load, merge or verify (documented), but no document describes a key press or a display read; the program's remote dispatch was not traced, so the code neither confirms nor rules one out.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the FZ-10M's front matches the FZ-20M drawing in every key (a photo of an FZ-10M front would settle it) |
| Q2 | The state shown at a normal power-on (the main menu is assumed) |
| Q3 | The functions inside each optional program |
