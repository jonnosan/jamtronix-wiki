# DigiTech TSR-24 and TSR-24S: menu map

For OS V2.00 as described in the [TSR-24S owner's manual](https://www.tube-tester.com/sites/tsr24/man/TSR-24S-engl.pdf).
Pages only: the Utility and MIDI menus page by page, the program and algorithm editors as one state each. Every row is
from the manual except the hard reset, which a repairer reports ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)). Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | on and off | none | documented |
| C2 | Access 1–4 | soft keys: jump to a program's main parameters, or pick the option shown above them in menus | `54 11`–`54 14` (S-DISC SysEx key codes) | documented |
| C3 | Program +, Program − | step through programs | program change; `54 01`, `54 02` | documented |
| C4 | STORE, COMPARE | store a program; compare an edit with the stored one | `54 04`, `54 03` | documented |
| C5 | Parameter NEXT, PREV | step through a program's parameters, or a menu's pages | `54 08`, `54 07` (inferred which is which) | documented |
| C6 | Parameter +, Parameter − | change the value | a linked controller; `54 05`, `54 06`; `63` sets the value | documented |
| C7 | REVERB, DELAY, CHORUS, PITCH, SAMPLE, EQ, FLANGE, MOD, MORE, MIX, `<`, `>` | the FX library: jump to a module, or insert one into an algorithm | `54 21`–`54 29`, `54 33`; `<` `>` are `54 15`, `54 16` (inferred) | documented |
| C8 | ADD, DELETE, ENTER, TEST, LINK, SAVE | the algorithm editor | `54 41`, `54 42`, `54 43`, `54 45`, `54 46`, `54 48` | documented |
| C9 | NAME, UTILITY, MIDI, BYPASS | global functions | `54 51`, `54 52`, `54 53`, `54 54` | documented |
| C10 | Data wheel | values and programs | none | documented |
| C11 | Input and output level knobs | analogue levels | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> perform: power-on
    off --> hardreset: power-on Access 1
    hardreset --> perform: Program +
    perform --> edit: NEXT
    perform --> algorithm: ADD
    perform --> name: NAME
    perform --> utility: UTILITY
    perform --> midi: MIDI
    perform --> bypass: BYPASS
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `perform` | Performance mode: program number and name | (home) | program | documented |
| S2 | `edit` | a program's parameters, one per page | NEXT | values | documented |
| S3 | `algorithm` | the algorithm editor, Edit LED lit; Link LED in link mode | ADD | modules and routing | documented |
| S4 | `name` | the name editor | NAME | characters | documented |
| S5 | `bypass` | Bypass LED lit; effects off | BYPASS | | documented |
| S6 | `utility.main` | the Utility menu's first page (LCD contrast, restore) | UTILITY | contrast | documented |
| S7 | `utility.banner` | the sales-banner page | UTILITY, NEXT | on or off | documented |
| S8 | `utility.restore` | Restore Factory Programs? | UTILITY, Access 1 | | documented |
| S9 | `midi.channel` | MIDI Channel and Send Prg | MIDI | channel, send program change | documented |
| S10 | `midi.maps` | Prg Send Map and Prg Rcv Map | MIDI, NEXT | maps | documented |
| S11 | `midi.cc` | CC Assignments and Display CC's | MIDI, NEXT x2 | controller links | documented; its position inferred |
| S12 | `midi.dump` | Bulk Dump and Program Dump | MIDI, NEXT x3 | | documented |
| S13 | `midi.merge` | MIDI Merge | MIDI, NEXT x4 | on or off | documented |
| S14 | `hardreset` | an asterisk beside the DigiTech logo | power-on: Access 1 | | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| S15 | `tuner` | the chromatic tuner, reference A = 427–453 Hz and three flat tunings | unknown | reference | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `perform` | the last program comes back | none | documented |
| M2 | `off` | power-on: Access 1 | `hardreset` | | none | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| M3 | `hardreset` | Program + | `perform` | memory cleared | `F0 00 00 10 00 40 54 01 F7` | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| M4 | `perform` | NEXT | `edit` |  | `F0 00 00 10 00 40 54 08 F7` | documented |
| M5 | `edit` | NEXT | same | next parameter; wraps to the title page | `F0 00 00 10 00 40 54 08 F7` | documented |
| M6 | `perform` | ADD | `algorithm` |  | `F0 00 00 10 00 40 54 41 F7` | documented |
| M7 | `perform` | NAME | `name` |  | `F0 00 00 10 00 40 54 51 F7` | documented |
| M8 | `perform` | BYPASS | `bypass` |  | `F0 00 00 10 00 40 54 54 F7` | documented |
| M9 | `bypass` | BYPASS | `perform` |  | `F0 00 00 10 00 40 54 54 F7` | documented |
| M10 | `perform` | UTILITY | `utility.main` |  | `F0 00 00 10 00 40 54 53 F7` | documented |
| M11 | `utility.*` | NEXT | next |  | `F0 00 00 10 00 40 54 08 F7` | documented |
| M12 | `utility.main` | Access 1 | `utility.restore` |  | `F0 00 00 10 00 40 54 11 F7` | documented |
| M13 | `utility.restore` | Access 1 | same | asks twice; Access 2 then resets, Access 4 aborts | `F0 00 00 10 00 40 54 11 F7` | documented |
| M14 | `utility.*` | UTILITY | `perform` |  | `F0 00 00 10 00 40 54 53 F7` | documented |
| M15 | `perform` | MIDI | `midi.channel` |  | `F0 00 00 10 00 40 54 52 F7` | documented |
| M16 | `midi.*` | NEXT | next |  | `F0 00 00 10 00 40 54 08 F7` | documented |
| M17 | `midi.*` | MIDI | `perform` |  | `F0 00 00 10 00 40 54 52 F7` | documented |
| M18 | `midi.dump` | Access 1 | same | sends the bulk dump | `F0 00 00 10 00 40 54 11 F7` | documented |
| M19 | `perform` | Program + | same | next program | `F0 00 00 10 00 40 54 01 F7` or program change | documented |
| M20 | `edit`, `algorithm`, `name` | STORE | `perform` | stores; the Store LED goes out | `F0 00 00 10 00 40 54 04 F7` | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `midi.dump` | Access 1 | documented |
| T2 | Send one program, perhaps to another slot | `midi.dump` | Access 2, choose, Access 3 | documented |
| T3 | Link a controller to a parameter | `edit` | at the parameter press MIDI, then choose the controller and range | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| T4 | Restore the factory programs | `utility.restore` | Access 1, Access 2 | documented |
| T5 | Read the version and clock | `off` | switch on and read the first screen | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | erases all user programs and algorithms | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| K2 | M13, `utility.restore` | replaces the user programs with the factory set, and optionally the global links | documented |

## Remote navigation

Partly, by DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) (documented; untried): `54` presses and `55` holds any front-panel key (codes in [midi-documented.md](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#key-scan-codes-tsr-24-column)), `56` confirms the key, `58` returns the screen kind and the parameter on screen with its name and value, and `60` returns to the program screen. So a script can walk every move in this map and see where it is on parameter and program screens; menu pages other than parameters show only as screen kind `03`, and the raw display cannot be read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The Utility menu's full page order, and where the tuner, footswitch setup and seamless program change sit |
| Q2 | Whether the MIDI menu's controller page is the third, as assumed |
| Q3 | How the algorithm editor's keys move between its pages |
