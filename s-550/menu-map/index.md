# Roland S-550 and S-330: menu map

The six modes of the S-550 with its 1.x system, from the owner's manual's contents and its booting chapter, and the
mode list in Roland's supplemental notes; the S-330 has the same modes. Complete at the level of modes and their main
pages; the pages inside each are listed, not their fields. Nothing was watched on a unit. Normal use is with a
monitor and the mouse: MODE, MENU, SUB MENU and COMMAND (COM) are on-screen menus as well as panel keys.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | shows the mode list: PLAY, EDIT, UTILITY, FUNC, MIDI, DISK | none | documented |
| C2 | MENU, SUB MENU | the pages of a mode, and the choices on a page | none | documented |
| C3 | COMMAND | the commands of a page (load, save, sample, and so on) | none | documented |
| C4 | EXECUTE | carries out the selected item | none | documented |
| C5 | Cursor keys (4) | move the selection | none | documented |
| C6 | DEC/NO, INC/YES | change a value; answer a question | none | documented |
| C7 | Ten keys 0–9, ENTER | numbers and names; 1, 2 or 3 held at power-on picks the controller | none | documented |
| C8 | Mouse (MU-1), RC-100 | the same, on screen; the RC-100 copies the panel keys at a distance | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> boot: power
    boot --> play: system disk
    play --> edit: MODE then EDIT
    play --> utility: MODE then UTILITY
    play --> func: MODE then FUNC
    play --> midi: MODE then MIDI
    play --> disk: MODE then DISK
    edit --> play: MODE then PLAY
    utility --> play: MODE then PLAY
    func --> play: MODE then PLAY
    midi --> play: MODE then PLAY
    disk --> play: MODE then PLAY
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `boot` | "Please Insert System Disk" | unknown | the system disk; then a second sound disk for Block II | documented |
| S2 | `play` | the standard display; split and voice-group displays | (home) | the patch in each part | documented |
| S3 | `edit` | Tone PRM, Loop, LFO, TVF, TVA, Tone Map, Patch PRM, Split, Patch Map; Delete, Copy/Move, Disp Wave | MODE then EDIT | tones and patches | documented |
| S4 | `utility` | Wave Scope, Sampling, Truncate, Mix, Combine, D-Filter, Wave Loop, Wave Draw, Trig Play, UTL Backup, Convert | MODE then UTILITY | sampling and wave edits | documented |
| S5 | `func` | Master (incl. controller mode), Initialize | MODE then FUNC | master tune, voice mode, multi parts, outputs | documented |
| S6 | `midi` | Message, Prog No., Monitor | MODE then MIDI | receive channels and switches, SysEx switch and device ID, program table | documented |
| S7 | `disk` | Load, Load P.PRM, Load Tone, DIR Patch, DIR Tone, Label Set, Save, Save P.PRM, Format, Backup, Save SYS, Change SYS | MODE then DISK | load and save | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `boot` | | none | documented |
| M2 | `off` | power-on: 2 | `boot` | S-550: mouse chosen (S-330: Down) | none | documented |
| M3 | `off` | power-on: 3 | `boot` | S-550: RC-100 chosen (S-330: Right) | none | documented |
| M4 | `off` | power-on: 1 | `boot` | S-550: panel only (S-330: Left) | none | documented |
| M5 | `boot` | system disk | `play` | the program and Block I loaded | none | documented |
| M6 | `play` | MODE then EDIT | `edit` | | none | documented |
| M7 | `play` | MODE then UTILITY | `utility` | the advanced utility pages need the system disk in the drive | none | documented; reported ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| M8 | `play` | MODE then FUNC | `func` | | none | documented |
| M9 | `play` | MODE then MIDI | `midi` | | none | documented |
| M10 | `play` | MODE then DISK | `disk` | | none | documented |
| M11 | `edit`, `utility`, `func`, `midi`, `disk` | MODE then PLAY | `play` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Allow SysEx | `midi` | Message: System Exclusive on, set the device ID | documented |
| T2 | Sample a sound | `utility` | Sampling: choose a tone, time, rate, then COMMAND and Manual or a trigger | documented |
| T3 | Keep your controller choice | `disk` | Save SYS | documented |
| T4 | Read an S-50 disk | `utility` | Convert | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `disk` Format, Save, Save SYS | what is on the disk is replaced | documented |
| K2 | `func` Initialize | parameters reset | documented |
| K3 | `off` | switching off loses all of memory | documented |
| K4 | `utility` Sampling | recording over a tone replaces its wave, and any sub-tone using that wave is emptied | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |

## Remote navigation

No. MIDI plays notes and moves data by SysEx ([midi-documented.md](https://wiki.jamtronix.com/s-550/midi-documented/index.md)); no message presses a key,
moves the pointer or reads the screen.

## Open questions

| ID | Question |
|---|---|
| Q1 | The page lists of the CD-5 and HD5-IF systems, which add pages to Disk |
| Q2 | The S-330's own page names, where they differ |
