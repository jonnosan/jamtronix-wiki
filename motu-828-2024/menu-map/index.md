# MOTU 828 (2024, USB-C): menu map

**Not mapped.** The unit has a colour LCD and front-panel controls, but no manual was read for this write-up, so its
menus are not listed here. Only the two states that need no manual are given. Nothing was tried on a unit. The format
is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER | on and off | none | inferred |
| P2 | the colour LCD and its controls | not mapped | not known | inferred (a panel exists; the firmware has a brightness/contrast/saturation menu) |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> running
    running --> off
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `running` | the colour LCD | (home) | not mapped | inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | inferred |
| M2 | `running` | POWER | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | control the mixer and routing | `running` | use MOTU's host software or the Wi-Fi/web app | documented |
| T2 | update the firmware | `running` | through MOTU's host software over USB | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | during a firmware update | an update interrupted part way may leave the unit unable to start; a recovery mode is named in the firmware but is not documented for owners | code (the mode exists); inferred (the risk) |
| TC2 | the firmware's factory / diagnostic shell | the strings show a factory/diagnostic shell with destructive items (among them a factory reset that erases all settings); how it is reached was not determined, and nothing was tried | code |

## Remote navigation

**Not known.** The firmware carries a host SysEx "property" control surface and a factory/debug shell, but the command
set was not decoded; whether a key can be pressed or the colour LCD read remotely was not studied, and nothing was
tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The front-panel menu tree on the colour LCD |
| Q2 | How the factory, test and recovery modes are entered |
| Q3 | Whether the display can be read or a key pressed over USB/MIDI |
