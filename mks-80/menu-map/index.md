# Roland MKS-80: menu map

For the PROM A versions of the October 1984 [owner's manual](https://cdn.roland.com/assets/media/pdf/MKS-80_OM.pdf):
play and edit, patch and tone selection, parameter editing, writing, MIDI channel, and save and load. Parameters are
reached one at a time with the parameter buttons and listed by number on the panel's edit map; they are summarised.
From the manual (read by OCR of the scan) and the [service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd);
nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | BANK 1–8, NUMBER 1–8 | choose a patch or tone 11–88; with MIDI CH held, a bank button sets the channel; with SAVE or LOAD held, banks to move | program change (by function switch) | documented |
| C2 | TONE | enters editing and tone selection; again returns to play | none | documented |
| C3 | PARAMETER FORWARD, BACKWARD | next and previous parameter | none | documented |
| C4 | VALUE UP, DOWN | change the value | IPR | documented |
| C5 | WRITE/EXECUTE | stores an edit; carries out SAVE and LOAD | none | documented |
| C6 | SAVE, LOAD | held, choose a transfer (to MIDI or the cartridge, by the S/L Mode switch) | none | documented |
| C7 | MIDI CH | held with a bank button: the channel; also lifts the protect switch while held | none | documented |
| C8 | AUTO TUNE | tunes all 16 VCOs | none | documented |
| C9 | Switches | Memory Area, Protect, S/L Mode, MIDI Function, Input Selector | none | documented |
| C10 | Knobs | Volume, Tune (±50 cents), Contrast, Dynamics Sens | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> version: power-on with AUTO TUNE+WRITE
    version --> play: a few seconds
    play --> edit: TONE
    edit --> play: TONE
    play --> save: SAVE held
    play --> load: LOAD held
    play --> channel: MIDI CH held
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | channel, memory area, patch number, key mode, lower and upper tone numbers | (home) | patch | documented |
| S2 | `version` | PROM A's version | power-on: AUTO TUNE+WRITE | | documented |
| S3 | `edit` | a tone and its parameter, by number | TONE | tone, parameters | documented |
| S4 | `channel` | the MIDI channel | MIDI CH | channel, with a bank button | documented |
| S5 | `save` | SAVE and the banks chosen | SAVE | banks | documented |
| S6 | `load` | LOAD and the banks chosen | LOAD | banks | documented |
| S7 | `tune` | AUTO TUNE | AUTO TUNE | | documented |
| S8 | `test` | adjustment readings | unknown | trims | documented (by SW-1 on the CPU board, not a key) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `tune` | tunes, then play | none | documented |
| M2 | `tune` | wait | `play` | a few seconds | none | documented |
| M3 | `off` | power-on: AUTO TUNE+WRITE | `version` | | none | documented |
| M4 | `version` | wait | `tune` | then normal start | none | documented; order inferred |
| M5 | `play` | TONE | `edit` | | none | documented |
| M6 | `edit` | TONE | `play` | | none | documented |
| M7 | `play` | AUTO TUNE | `tune` | | none | documented |
| M8 | `play` | MIDI CH | `channel` | held | none | documented |
| M9 | `channel` | MIDI CH | `play` | released | none | inferred |
| M10 | `play` | SAVE | `save` | held | none | documented |
| M11 | `play` | LOAD | `load` | held | none | documented |
| M12 | `save`, `load` | WRITE/EXECUTE | `play` | carries out the transfer, then back | none | documented |
| M13 | `play` | BANK, NUMBER | `same` | another patch | program change, function III | documented |
| M14 | `edit` | PARAMETER FORWARD | `same` | next parameter | none | documented |
| M15 | `edit` | VALUE UP | `same` | | IPR | documented; IPR reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `save` | S/L Mode MIDI, function III, WRITE/EXECUTE | documented |
| T2 | Restore from a computer | `load` | S/L Mode MIDI, function II, Protect off, WRITE/EXECUTE, send | documented |
| T3 | Read the PROM A version | `version` | read it | documented |
| T4 | Tune | `tune` | | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `load` | replaces the chosen banks of memory | documented |
| K2 | `test` | trims meant for a technician with a meter | documented |

## Remote navigation

No. MIDI selects patches and tones, edits parameters and moves memory; nothing presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | How upper and lower tones are chosen for editing, and the exact display text of each state |
| Q2 | How the WRITE procedure stores a tone or patch, step by step |
