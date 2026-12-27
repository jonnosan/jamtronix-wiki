# MOTU 828es: menu map

**Not mapped.** The 828es has a front panel, but its real control surface is the device-hosted web app (MOTU Pro
Audio Control) over the network, plus an OSC and Web API — not a front-panel SysEx menu. No manual was read and
nothing was tried on a unit, so only the states that need no manual are given. The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER | on and off | none | inferred |
| P2 | the front-panel display and its controls | not mapped | the web app / OSC does the same over the network | documented (the web/OSC control); inferred (the panel) |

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
| S1 | `running` | the front-panel display; the web app over the network | (home) | not mapped | inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | inferred |
| M2 | `running` | POWER | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | control the mixer and routing | `running` | open the device's web app, or send OSC / the Web API | documented |
| T2 | update the firmware | `running` | through MOTU Pro Audio Control / the Discovery app | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | during a firmware update | an update interrupted part way may leave the unit unable to start; a TFTP network-recovery path exists in U-Boot but is not documented for owners | code (the path exists); inferred (the risk) |

## Remote navigation

The documented remote is the web/OSC control surface, which sets the mixer and routing over the network. Whether a
front-panel key can be pressed or the display read remotely was not studied; nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The front-panel menu tree |
| Q2 | Whether the web/OSC API or the daemon exposes a service or test mode |
