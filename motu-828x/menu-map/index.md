# MOTU 828x: menu map

**Not mapped.** The unit has a front-panel display and controls, but no manual was read for this write-up, so its
menus are not listed here. Only the two states that need no manual are given. Nothing was tried on a unit. The
format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER | on and off | none | inferred |
| P2 | the front-panel display and its controls | not mapped | not known | inferred (a panel exists, as on the mk3) |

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
| S1 | `running` | the front-panel display | (home) | not mapped | inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | inferred |
| M2 | `running` | POWER | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | update the firmware | `running` | run MOTU's updater on a computer | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | during a firmware update | an update interrupted part way may leave the unit unable to start; not described by MOTU | inferred |
| TC2 | the firmware's gated DEBUG MENU | the strings show a panel-gated debug menu with destructive items (among them a flash format); how it is reached was not traced, and nothing was tried | code |

## Remote navigation

**Not known.** Nothing published reads the display or presses a key; the control processor only sends MIDI, and
the vendor-HID debug channel was not re-parsed.

## Open questions

| ID | Question |
|---|---|
| Q1 | The front-panel menu tree |
| Q2 | Power-on key combinations: a factory reset, a version display, a test mode |
| Q3 | How the debug menu is entered (its panel gate is named in the strings; the entry was not traced) |
