# Roland U-220 and U-110: menu map

For the U-220 1.02, from its emulator's authors' notes
([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)), with the test modes
as [llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html) gives them and the
U-110's test mode noted. The top menus are mapped; their parameter pages are not. Nothing was watched on a unit here.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | EDIT, DATA, EXIT, ENTER | the two menus; back; confirm | none | reported |
| C2 | PART/INST ◀◀, ▶▶ | part, instrument | none | reported |
| C3 | MARK, JUMP | shortcuts; held with other keys for ROM Play and test mode | none | reported |
| C4 | CURSOR ◀, ▶ | field; on the main page the five second-row views (RX, OUT, EFT, PAN, RSV) | none | reported |
| C5 | VALUE ▼, ▲ | value; patch on the main page | program change on the control channel | reported |
| C6 | VOLUME, PHONES, MIDI lamp, two card slots | the lamp follows MIDI In directly | none | reported |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    main --> edit: EDIT
    main --> data: DATA
    edit --> main: EXIT
    data --> main: EXIT
    main --> romplay: JUMP+VALUE up
    romplay --> test: MARK+JUMP+ENTER
    test --> main: MARK+JUMP+EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `main` | the patch, P-nn and its name; a second row of five views | (home) | patch; parts | reported |
| S2 | `edit.setup` | Setup: master tune, effects, LCD, MIDI, map | EDIT | | reported |
| S3 | `edit.patch` | Patch | EDIT, CURSOR ▶ | | reported |
| S4 | `edit.timbre` | Timbre | EDIT, CURSOR ▶ x2 | | reported |
| S5 | `edit.rhythm` | Rhythm | EDIT, CURSOR ▶ x3 | | reported |
| S6 | `data.write` | Write | DATA | | reported |
| S7 | `data.bulk` | Bulk: All, Setup, Temp, Memory | DATA, CURSOR ▶ | sends a dump | reported |
| S8 | `data.init` | Init: All, Setup, Temp, Memory | DATA, CURSOR ▶ x2 | | reported |
| S9 | `data.util` | Util: ROM Play, MIDI Monitor | DATA, CURSOR ▶ x3 | | reported |
| S10 | `romplay` | ROM Play demo songs | JUMP+VALUE ▲ | | reported |
| S11 | `test` | test mode, the ROM version first | JUMP+VALUE ▲, MARK+JUMP+ENTER | | reported |
| S12 | `test.battery` | BATTERY CHECK, 2.8 to 3.5 V is good | JUMP+VALUE ▲, MARK+JUMP+ENTER, JUMP+DATA | | reported |
| S13 | `test.memory-init` | 11. Memory Initialize | JUMP+VALUE ▲, MARK+JUMP+ENTER, MARK+PART/INST ◀◀ | | reported |
| S14 | `u110.test` | U-110 test mode: the ROM version, then the tests in turn | power-on: DEC+INC | | reported |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main` | | none | reported |
| M2 | `main` | EDIT | `edit.setup` | the first time; the menu remembers its last choice | none | reported; the first item inferred |
| M3 | `main` | DATA | `data.write` | as M2 | none | reported; the first item inferred |
| M4 | `edit.*`, `data.*` | CURSOR ▶ | `next` | stops at the menu's end | none | reported |
| M5 | `edit.*`, `data.*` | CURSOR ◀ | `prev` | | none | reported |
| M6 | `edit.*`, `data.*` | EXIT | `main` | | none | reported |
| M7 | `main` | JUMP+VALUE ▲ | `romplay` | | none | reported |
| M8 | `data.util` | ENTER | `romplay` | ROM Play chosen | none | reported; the choice step inferred |
| M9 | `romplay` | MARK+JUMP+ENTER | `test` | soft reset | none | reported |
| M10 | `test` | JUMP+DATA | `test.battery` | | none | reported |
| M11 | `test` | MARK+PART/INST ◀◀ | `test.memory-init` | | none | reported |
| M12 | `test.memory-init` | ENTER, VALUE ▲ | same | clears memory; Function Complete | none | reported |
| M13 | `test.*`, `test` | MARK+JUMP+EXIT | `main` | | none | reported |
| M14 | `romplay` | EXIT | `main` | the current patch is reloaded; unsaved edits lost | none | reported; the key inferred |
| M15 | `off` | power-on: DEC+INC | `u110.test` | U-110 only | none | reported |
| M16 | `u110.test` | DEC+INC | same | the next test | none | reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `data.bulk` | All, ENTER | reported |
| T2 | Check the battery | `test.battery` | read it | reported |
| T3 | Read the firmware version | `test` | read it | reported |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M9 | entering test mode does a soft reset: back up first | reported ([llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html)) |
| K2 | M12 | memory is cleared; the factory patches come back only by SysEx | reported |
| K3 | `data.init` | initialises memory | reported |
| K4 | M14 | unsaved temporary edits are lost | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |

## Remote navigation

No. MIDI selects patches and writes any parameter by DT1, and an RQ1 reads it back, but nothing presses a key or reads
the display. The emulators show the display, which a script on them can read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The parameter pages under each Edit item |
| Q2 | The U-110's menus, and the U-110 test mode's items after the battery check |
