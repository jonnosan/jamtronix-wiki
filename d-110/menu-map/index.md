# Roland D-110: menu map

For the software described in the [D-110 owner's manual](https://static.roland.com/assets/media/pdf/D-110_OM.pdf)
(1988) and, for the test mode, Roland's service notes (June 1988, on
[soundprogramming.net](https://soundprogramming.net/synthesizers/roland/roland-d-110/)). Complete at the level of the
eight modes and the System and Data Transfer pages; the edit pages of patches, timbres, tones and the rhythm setup are
summarised as one state each, since PARAMETER/GROUP steps through dozens of parameters. Button names as printed and
as listed by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp). Nothing was watched
on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | EXIT | back to Play mode | none | documented |
| C2 | PATCH, TIMBRE | patch select, timbre select | program change on the control channel or a part's channel selects one | documented |
| C3 | EDIT | edit the patch, timbre, tone or rhythm setup in view | none | documented |
| C4 | PART | part settings | none | documented |
| C5 | SYSTEM | system settings | none | documented |
| C6 | WRITE/COPY | store, copy; from Play mode, Data Transfer | none | documented |
| C7 | ENTER | carry out; in an edit page, send the value as SysEx | none | documented |
| C8 | PART ◄ ► (Part −, Part +) | choose a part or partial | none | documented |
| C9 | PARAMETER/GROUP ▼ ▲ (Group −, +) | step through parameters, or tone groups | none | documented |
| C10 | PARAMETER/BANK ▼ ▲ (Bank −, +) | coarse value, or bank | none | documented |
| C11 | VALUE/NUMBER ▼ ▲ (Number −, +) | value, or number | SysEx DT1 sets any value directly | documented |
| C12 | VOLUME | output level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> test: power-on Enter+Number−
    off --> version: power-on Enter+Part−+Bank−
    version --> play
    play --> patch: PATCH
    play --> timbre: TIMBRE
    play --> part: PART
    play --> system: SYSTEM
    play --> transfer: WRITE/COPY
    patch --> patch_edit: EDIT
    timbre --> timbre_edit: EDIT
    timbre_edit --> tone_edit: EDIT
    part --> rhythm_setup: EDIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the patch number and name, the parts' timbres | (home) | | documented |
| S2 | `patch` | Patch Select | PATCH | patch number | documented |
| S3 | `patch-edit` | patch parameters: reverb type, time, level, name, part settings | PATCH, EDIT | | documented |
| S4 | `timbre` | Timbre Select for the chosen part | TIMBRE | timbre number | documented |
| S5 | `timbre-edit` | timbre parameters: tone, key shift, fine tune, bender, assign, output, level, pan, key range | TIMBRE, EDIT | | documented |
| S6 | `tone-edit` | Tone Edit, starting at the tone name | TIMBRE, EDIT, EDIT | common and partial parameters | documented |
| S7 | `part` | part settings: receive channel, output level, pan, partial reserve | PART | | documented |
| S8 | `rhythm-setup` | rhythm setup for a key number: tone, level, pan, output | PART, EDIT | with the rhythm part chosen | documented |
| S9 | `system.master-tune` | master tuning | SYSTEM | | documented |
| S10 | `system.protect` | Memory Protect | SYSTEM, Group + | on at every power-up | documented |
| S11 | `system.control-channel` | control channel | SYSTEM, Group + x2 | | documented |
| S12 | `system.unit-number` | Exclusive Unit Number | SYSTEM, Group + x3 | | documented |
| S13 | `system.overflow` | Overflow Assign | SYSTEM, Group + x4 | | documented; order inferred |
| S14 | `transfer.save-card` | Save to Card | WRITE/COPY | Sound, Rhythm Setup or All | documented |
| S15 | `transfer.load-card` | Load from Card | WRITE/COPY, Group + | | documented |
| S16 | `transfer.dump-oneway` | Dump One Way | WRITE/COPY, Group + x2 | | documented |
| S17 | `transfer.dump-handshake` | Dump Handshake | WRITE/COPY, Group + x3 | | documented |
| S18 | `transfer.sure` | Sure? | WRITE/COPY, ENTER | | documented |
| S19 | `version` | the version number and date | power-on: Enter+Part −+Bank − | | documented (service notes) |
| S20 | `test.switches` | the test sign-on: press every key | power-on: Enter+Number − | | documented (service notes) |
| S21 | `test.multi-out` | Multi out: sine waves on all eight jacks | power-on: Enter+Number −, WRITE/COPY | | documented (service notes) |
| S22 | `test.da-adjust` | D/A Msb Adjust | power-on: Enter+Number −, ENTER+WRITE/COPY | | documented (service notes) |
| S23 | `test.midi` | MIDI OUT/IN OK, or ERR | power-on: Enter+Number −, EXIT | | documented (service notes) |
| S24 | `test.ram-card` | ram card test: insert M-256D | power-on: Enter+Number −, EXIT, EXIT | | documented (service notes) |
| S25 | `test.ram` | RAM test: data will clear | power-on: Enter+Number −, EXIT, EXIT, EXIT | | documented (service notes) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | documented |
| M2 | `off` | power-on: Enter+Part −+Bank − | `version` | | none | documented (service notes) |
| M3 | `version` | wait | `play` | after a moment | none | documented (service notes) |
| M4 | `off` | power-on: Enter+Number − | `test.switches` | | none | documented (service notes); keys reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| M5 | `off` | power-on: Write/Copy | `play` | then ENTER: factory data restored | none | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/roland-d-110-initializing-restoring-factory-settings/)) |
| M6 | `play` | PATCH | `patch` | | none | documented |
| M7 | `patch` | EDIT | `patch-edit` | | none | documented |
| M8 | `play` | TIMBRE | `timbre` | | none | documented |
| M9 | `timbre` | EDIT | `timbre-edit` | | none | documented |
| M10 | `timbre-edit` | EDIT | `tone-edit` | | none | documented |
| M11 | `play` | PART | `part` | | none | documented |
| M12 | `part` | EDIT | `rhythm-setup` | rhythm part chosen | none | documented |
| M13 | `play` | SYSTEM | `system.master-tune` | | none | documented |
| M14 | `system.*` | Group + | next | | none | documented |
| M15 | `system.*` | Group − | prev | | none | documented |
| M16 | `play` | WRITE/COPY | `transfer.save-card` | from Play mode only; from an edit or select mode it writes instead | none | documented |
| M17 | `transfer.*` | Group + | next | | none | documented |
| M18 | `transfer.*` | Group − | prev | | none | documented |
| M19 | `transfer.save-card`, `transfer.load-card`, `transfer.dump-oneway`, `transfer.dump-handshake` | ENTER | `transfer.sure` | | none | documented |
| M20 | `transfer.sure` | WRITE/COPY | `play` | carries out the transfer, then returns | none | documented |
| M21 | `patch`, `patch-edit`, `timbre`, `timbre-edit`, `tone-edit`, `part`, `rhythm-setup`, `system.*`, `transfer.*` | EXIT | `play` | | none | documented |
| M22 | `test.switches` | WRITE/COPY | `test.multi-out` | after the key, tone and reverb checks | none | documented (service notes) |
| M23 | `test.switches`, `test.multi-out` | ENTER+WRITE/COPY | `test.da-adjust` | | none | documented (service notes) |
| M24 | `test.switches`, `test.multi-out`, `test.da-adjust` | EXIT | `test.midi` | | none | documented (service notes) |
| M25 | `test.midi` | EXIT | `test.ram-card` | | none | documented (service notes) |
| M26 | `test.ram-card` | EXIT | `test.ram` | skips the card test | none | documented (service notes) |
| M27 | `test.ram-card` | ENTER | `test.ram` | tests the card and erases it | none | documented (service notes) |
| M28 | `test.ram` | ENTER | `play` | tests the internal RAM and erases it | none | documented (service notes) |
| M29 | `test.ram` | EXIT | `play` | skips the RAM test | none | documented (service notes) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything over MIDI | `transfer.dump-oneway` | Bank to All, ENTER, WRITE/COPY | documented |
| T2 | Let SysEx write memory | `system.protect` | OFF; it returns to ON at the next power-up | documented |
| T3 | Set the SysEx device number | `system.unit-number` | the value | documented |
| T4 | Read the program version | `version` | read it | documented (service notes) |
| T5 | Save to a RAM card | `transfer.save-card` | Bank to the block, ENTER, WRITE/COPY | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M5 | erases every user patch, timbre, tone and rhythm setup | reported |
| K2 | M27 | the RAM card test erases the card | documented (service notes) |
| K3 | M28 | the internal RAM test erases internal memory | documented (service notes) |
| K4 | `transfer.load-card` | replaces internal memory with the card's | documented |

## Remote navigation

No. MIDI selects patches and timbres, and SysEx reads and writes every memory area, but no documented or reported
message presses a key or reads the display back; the LCD text area ([A10](https://wiki.jamtronix.com/d-110/midi-undocumented/index.md#A10)) may let a script
write to the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact order of the System pages after Control Channel (S12, S13) |
| Q2 | Whether WRITE/COPY + ENTER at power-on (M5) asks before erasing |
| Q3 | The test mode's own key for the piano-tone and reverb checks, and whether a script can see its results on MIDI |
