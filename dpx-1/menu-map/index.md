# Oberheim DPX-1: menu map

Software 2.2, from the owner's manual and the 2.1/2.2 addendum; nothing watched on a unit. Complete: the panel has
six functions, chosen with the Function key, each with a few two-letter pages stepped with the arrow keys.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Function | steps through the six functions, an LED lighting for each | none | documented |
| C2 | `<`, `>` | step pages or values; held, they scroll | none | documented |
| C3 | ENTER | open a page's value; confirm; on some pages run the action | none | documented |
| C4 | LOAD DISK | load from the drive with a disk in it | the CDS3 drive starts its own loads | documented |
| C5 | VOLUME slider | output level | MIDI CC 7 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> patch: power
    patch --> channel: Function
    channel --> tune: Function
    tune --> dump: Function
    dump --> ctrl: Function
    ctrl --> ext: Function
    ext --> patch: Function
    patch --> loading: LOAD DISK
    loading --> patch: done
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `patch` | the patch number | (home) | the preset | documented |
| S2 | `channel` | the MIDI channel, or `on` for omni | Function | channel, omni | documented |
| S3 | `tune.pitch` | `Pi` | Function, Function | fine tune 00–99, 50 centre | documented |
| S4 | `tune.filter` | `Fi` | Function, Function, > | filter brightness 00–99 | documented |
| S5 | `tune.note` | `tn` | Function, Function, >, > | MIDI note transpose | documented |
| S6 | `tune.range` | `tr` | Function, Function, >, >, > | key map transpose | documented |
| S7 | `tune.sample` | `ts` | Function, Function, >, >, >, > | playback rate transpose | documented |
| S8 | `dump.disk` | `dd` | Function x3 | write memory to a 3.5" disk | documented |
| S9 | `dump.params` | `SP` | Function x3, > | save the panel settings to that disk | documented |
| S10 | `dump.sample` | `Sd` | Function x3, >, > | send a recording, or `AL` for all, by sample dump | documented |
| S11 | `ctrl.enable` | `CE` | Function x4 | controllers on or off | documented |
| S12 | `ctrl.echo` | `EC` | Function x4, > | MIDI echo | documented |
| S13 | `ext.format` | `Fd` | Function x5 | format a 3.5" disk | documented |
| S14 | `ext.filter` | `FL` | Function x5, > | filter tracking limit | documented |
| S15 | `ext.dual` | `do` | Function x5, >, > | dual oscillator mode | documented |
| S16 | `ext.version` | the software version | Function x5, >, >, > | — | documented; its place in the list inferred |
| S17 | `loading` | the format code (`E2`, `P2`, `En`, `Cd`, `UF`, `dP`) | LOAD DISK | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `patch` | the drives are tried first | none | documented |
| M2 | `patch` | Function | `channel` | | none | documented |
| M3 | `channel` | Function | `tune.pitch` | | none | documented |
| M4 | `tune.*` | > | next | | none | documented |
| M5 | `tune.*` | < | prev | | none | documented |
| M6 | `tune.*` | Function | `dump.disk` | | none | documented |
| M7 | `dump.*` | > | next | | none | documented |
| M8 | `dump.*` | < | prev | | none | documented |
| M9 | `dump.*` | Function | `ctrl.enable` | | none | documented |
| M10 | `ctrl.*` | > | next | | none | documented |
| M11 | `ctrl.*` | < | prev | | none | documented |
| M12 | `ctrl.*` | Function | `ext.format` | | none | documented |
| M13 | `ext.*` | > | next | | none | documented |
| M14 | `ext.*` | < | prev | | none | documented |
| M15 | `ext.*` | Function | `patch` | | none | documented |
| M16 | `patch` | LOAD DISK | `loading` | a disk in a drive | none | documented |
| M17 | `loading` | done | `patch` | | none | documented |
| M18 | `patch` | Function x3 | `dump.disk` | | none | documented |
| M19 | `patch` | Function x4 | `ctrl.enable` | | none | documented |
| M20 | `patch` | Function x5 | `ext.format` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Make a backup disk | `ext.format` | ENTER with a blank 3.5" disk; then `dump.disk`, ENTER | documented |
| T2 | Keep the panel settings with it | `dump.params` | ENTER | documented |
| T3 | Send all sounds by sample dump | `dump.sample` | step to `AL`, ENTER | documented |
| T4 | Use a Mirage disk with two oscillators | `ext.dual` | on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `ext.format` | a disk that is not blank shows `nb`; a second ENTER erases it | documented |
| K2 | `dump.disk`, `dump.params` | a second ENTER on an `nb` disk overwrites it | documented |
| K3 | an incoming sample dump | clears memory when it starts | documented |
| K4 | `off` | switching off loses memory | documented |

## Remote navigation

No. MIDI selects presets and moves samples by the sample dump standard; no message presses a key or reads the
display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Where Software Version sits among the extended functions in 2.2 |
