# Sequential Prophet 2002: menu map

Partial. The panel has no menus: with PRESET lit, the bottom row of switches plays presets and starts disk work; with PRESET
off, a Control Group switch picks a row of the parameter matrix and a column switch the parameter in it, shown on a small LED
display and set with the value knob or INC/DEC, EXECUTE confirming or toggling. This page is from the
[operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf) (CM2000C, April 1986)
and reviews; the full matrix (every row and column) is not transcribed here. No unit was watched.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PRESET switch | on at power-up; on: presets and disk; off: the parameter matrix | none | documented |
| C2 | Control Group (row) switches | with PRESET off, choose a row of the matrix; they light as clip indicators while sampling | none | documented |
| C3 | Column switches: PRESETS 1–12, ARP, STACK, SAVE, LOAD | with PRESET on, their labelled functions; with PRESET off, the parameter in the row; while sampling, a level bar graph with peak hold | none | documented |
| C4 | PARAMETER VALUE knob, INC/DEC | change the value or option shown; INC/DEC step finely, and move between edit points when editing a sample | none | documented |
| C5 | EXECUTE | starts disk operations, enters values, toggles on/off settings (shown as `+`) | none | documented |
| C6 | Display | short codes and values (for example `Fd`, `nd`, `Er`); `+` also stands for a sharp, a right channel or a leading 2 | none | documented |
| C7 | Keyboard, wheels (Prophet 2000) | five-octave velocity keyboard; pitch wheel; mod wheel | MIDI notes and wheels | documented |

The painted section labels on the panel do not match the grid; the row and column switches are what select (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)).

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power
    off --> diagnostics: power-on with the 879 disk, footswitch in AUX
    preset --> load: LOAD
    preset --> save: SAVE
    preset --> parameter: PRESET off
    parameter --> parameter: another row or column
    parameter --> preset: PRESET on
    load --> preset: EXECUTE or another switch
    save --> preset: EXECUTE or another switch
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number | (home) | the preset (1–12), arpeggiator and stack on/off | documented |
| S2 | `load` | a load option: `L` whole disk, `LA`/`Lb` one half, `-LA`/`-Lb` a disk half into the other memory half, `int` the built-in wavetable presets | LOAD | what to load | documented |
| S3 | `save` | a save option: `Ss` whole, `SA`/`Sb` and `-SA`/`-Sb` halves, `Cc`/`CA`/`Cb` (and `-` forms) compare, `Fd` format | SAVE | what to save, compare or format | documented |
| S4 | `parameter` | the value of the chosen parameter | PRESET off | that parameter, chosen by row and column switches | documented |
| S5 | `diagnostics` | `??`, then each test's codes | POWER off, power-on: 879 disk in and footswitch in AUX | test 1–8 by preset switch | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `preset` | a disk in the drive loads at once | none | documented |
| M2 | `off` | power-on: 879 disk in and footswitch in AUX | `diagnostics` | the disk autoloads | none | documented |
| M3 | `preset` | LOAD | `load` | | none | documented |
| M4 | `preset` | SAVE | `save` | | none | documented |
| M5 | `load` | EXECUTE | `preset` | after the load; any other switch leaves without loading | none | documented |
| M6 | `save` | EXECUTE | `preset` | after the save, compare or format | none | documented |
| M7 | `preset` | PRESET off | `parameter` | then a row and a column switch | none | documented |
| M8 | `parameter` | row then column | same | another parameter | none | documented |
| M9 | `parameter` | PRESET | `preset` | | none | documented |
| M10 | any | POWER off | `off` | the only way out of `diagnostics` | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the filter's sustain | `parameter` | the analogue row, then 7 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| T2 | Set a loop | `parameter` | the loop point moves from one zero crossing to the next as the value changes | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| T3 | Delete a sample or all memory | `parameter` | DELETE (SAMPLE row, column 8), choose the sample, `A`, `b` or `AL`, EXECUTE | documented |
| T4 | Read the memory size | `parameter` | SIZE (SAMPLE row, column 3), through its range | documented |
| T5 | Copy a preset, and tell the software level | `parameter` | COPY/APPEND (SAMPLE row, LOAD column); 1P–12P choose a source preset, which appear only on 3.0 | documented |
| T6 | Double the MIDI rate | `parameter` | MIDI OPTIONS, `bA`, EXECUTE (`+bA`) | documented |
| T7 | Copy a disk | `save` or `load` | press EXECUTE, then hold PRESET until the transfer ends: control data only | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `load` | replaces the sounds, presets, maps and sample memory of the half or halves it holds | documented |
| K2 | `parameter` (DELETE), or the SysEx delete (F0 01 11 7E) | clears a sample, a half or all of sample memory; a recover function exists | documented |
| K3 | `save` | formatting (Fd) erases the disk; it also writes the unit's software level on it | documented |
| K4 | `load`, `save` | the unit ignores the keyboard and MIDI meanwhile | documented |

## Remote navigation

No. Nothing in the manual presses a panel switch or reads the display over MIDI. Every sound, preset and map can, however, be read and
written by SysEx ([midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#parameter-dumps)), so an editor does not need the panel. The program agrees: it only reads the panel switches, at `$4006`, and no SysEx
handler writes to them (code, [hardware.md](https://wiki.jamtronix.com/prophet-2002/hardware/index.md#input-ports)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The full matrix transcribed: every row and column and the parameter it selects |
| Q2 | The sampling functions' paths (record, threshold, trim, loops) in the same detail |
