# Korg DSM-1: menu map

The eleven mode keys and the numbered functions inside each, from the owner's manual (no version is named in it), and the factory TEST menu, from the Version 13 code; no unit was watched. Complete at the level of modes; each function's fields are not mapped, and the keys that open the TEST menu are not known.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, SYSTEM, COMBINATION, EDIT SYSTEM, EDIT M.SOUND, PROGRAM | mode keys | PLAY: Mode Data, mode 0 | documented |
| C2 | SAMPLE, HARMONIC SYNTHESIS, EDIT SOUND, MAKE/REMAKE M.SOUND, DISK UTILITY | mode keys | none | documented |
| C3 | 0–9 numeric keys | choose a function inside a mode | none | documented |
| C4 | Data entry wheel, DEC, INC, RESOLUTION | change a value; step ×1, ×100 or ×1000 | parameter change messages for programs | documented |
| C5 | Cursor keys (also YES and NO), ENTER | move the cursor, answer, confirm | none | documented |
| C6 | Gain switch, record level, trigger level, mix level, contrast | sampling input and output, display | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> mode_system: power
    mode_system --> mode_play: PLAY
    mode_play --> mode_system: SYSTEM
    mode_play --> mode: any mode key
    mode --> remote_edit: SysEx mode B
    remote_edit --> mode_play: PLAY
    off --> test: power-on, keys not known
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `mode.system` | F1 Get SYSTEM, asking for a Performance disk | (home) | 1 get system, 2 save system, 3 get DSS-1 system, 4 system MIDI channel, 5 play back, 6 audio trigger | documented |
| S2 | `mode.play` | combination number and name, tuning | PLAY | combination; ENTER shows programs or channels | documented |
| S3 | `mode.combination` | select function | COMBINATION | combinations: timbres, type, write | documented |
| S4 | `mode.edit-system` | select function | EDIT SYSTEM | system-wide settings | documented |
| S5 | `mode.edit-multisound` | select function | EDIT M.SOUND | multisound names, keys, loading from Work disk | documented |
| S6 | `mode.program` | select function (01–42) | PROGRAM | program parameters, rename, write | documented |
| S7 | `mode.sample` | select bank, then function (0–9) | SAMPLE | monitor, auto and manual sampling | documented |
| S8 | `mode.harmonic` | select function | HARMONIC SYNTHESIS | 1 monitor program, 2 get, 3 select, 4 edit and synthesize, 5 and 6 save | documented |
| S9 | `mode.edit-sound` | select function | EDIT SOUND | 01 select multisound, 02 monitor program, 11–18 start/end/loop, reverse, link, mix, loops, pitch, data edit | documented |
| S10 | `mode.make-multisound` | select function | MAKE/REMAKE M.SOUND | build or rebuild a multisound | documented |
| S11 | `mode.disk-utility` | select function (0–9) | DISK UTILITY | 0 format, 1 status, 2 protect, 3–7 directories, 8 and 9 delete | documented |
| S12 | `remote-edit` | not stated | SysEx Mode Data mode B | nothing from the panel; only PLAY works | documented; code (the code names it `MIDI REMOTE EDIT`) |
| S13 | `test` | the banner `'87. 8.21 ver.13 : TEST` and a list of tests | unknown | Panel Sw & LED, Foot Switch, Data Entry, Input Level, Output Jack, MIDI, HSI, FDD 2HD (Single), WAVE RAM, TRIGGER LEVEL, VR1 to VR3 adjust, NOISE LEVEL, Recover Memory ([T1](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#T1) to [T13](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#T13)) | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `mode.system` | | none | documented |
| M2 | `mode.*` | PLAY | `mode.play` | | `F0 42 3n 15 42 00 cc pp ff F7` | documented |
| M3 | `mode.*` | SYSTEM | `mode.system` | | none | documented |
| M4 | `mode.*` | COMBINATION | `mode.combination` | | none | documented |
| M5 | `mode.*` | EDIT SYSTEM | `mode.edit-system` | | none | documented |
| M6 | `mode.*` | EDIT M.SOUND | `mode.edit-multisound` | | none | documented |
| M7 | `mode.*` | PROGRAM | `mode.program` | | none | documented |
| M8 | `mode.*` | SAMPLE | `mode.sample` | | none | documented |
| M9 | `mode.*` | HARMONIC SYNTHESIS | `mode.harmonic` | | none | documented |
| M10 | `mode.*` | EDIT SOUND | `mode.edit-sound` | | none | documented |
| M11 | `mode.*` | MAKE/REMAKE M.SOUND | `mode.make-multisound` | | none | documented |
| M12 | `mode.*` | DISK UTILITY | `mode.disk-utility` | | none | documented |
| M13 | `mode.*` | SysEx Mode Data mode B | `remote-edit` | sent by a host | `F0 42 3n 15 42 0B cc pp ff F7` | documented |
| M14 | `remote-edit` | PLAY | `mode.play` | | `F0 42 3n 15 42 00 cc pp ff F7` | documented |
| M15 | `mode.disk-utility` | 0, choose disk kind, ENTER, YES | same | formats the disk | none | documented |
| M16 | `mode.system` | 2, ENTER, YES | same | saves over the system on the disk | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a performance | `mode.system` | 1, insert the Performance disk, ENTER | documented |
| T2 | Load a DSS-1 system | `mode.system` | 3, choose A–D, ENTER | documented |
| T3 | Play a sound without a keyboard | `mode.system` | 5 sets the note; a foot switch or (6) the audio input triggers it | documented |
| T4 | See what is on a disk | `mode.disk-utility` | 1 for status, 3–7 for directories | documented |
| T5 | Ask the unit which mode it is in | any | send Mode Request `F0 42 3n 15 12 F7` | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M15 | the whole disk is erased | documented |
| K2 | M16 | the system already on the disk is overwritten | documented |
| K3 | `mode.disk-utility` functions 8 and 9 | delete multisounds or harmonics data from a Work disk | documented |
| K4 | `remote-edit` | the panel and non-SysEx MIDI are ignored until PLAY or a Mode Data message | documented |
| K5 | power off | wave memory is lost; save first | documented |
| K6 | `test` | which tests write to wave memory or the disk, and what Recover Memory does, were not determined | code |

## Remote navigation

Partly. A host can ask for the current mode (Mode Request, answered by Mode Data), set Play or Remote Edit mode and choose a combination and the program being edited; it cannot press keys or read the display, and the code read found no message that does either. Remote Edit is a lock-out rather than a trap: PLAY or a Mode Data message with mode 0 leaves it.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `remote-edit` | the panel is locked | yes, M13 | Mode Data with mode 0, or PLAY on the panel | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The function lists of Combination, Edit System, Program and Make/Remake modes in full |
| Q2 | What the display shows in remote edit mode |
| Q3 | Which keys held at power-on open `test`, and how it is left |
