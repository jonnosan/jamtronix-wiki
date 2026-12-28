# Access Virus TI: menu map

For OS 5.1.7.00. Not mapped: the panel is run by the control MCU, whose code is not in the update package read, and no
Access manual for the TI was used. The only states here are the ones the package itself implies. Nothing was watched
on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Panel controls | not mapped | parameter messages reach the sound ([W3](https://wiki.jamtronix.com/virus-ti/midi-documented/index.md#W3)); nothing presses a key ([H2](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#H2)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> updating: unknown
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the unit after start-up; what the display shows was not mapped | (home) | | inferred |
| S2 | `updating` | the unit taking an update package from Access's Control Center over USB; the package carries 43 splash images for the display | unknown | | code (the package); the rest inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Update the OS | Access's Control Center on a computer, the unit on USB | send the update package; the procedure was not examined | code (the package) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| X1 | `updating` | rewrites the unit's firmware; whether a failed update can be redone was not examined ([U1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#U1)) | inferred |

## Remote navigation

No. The stock protocol has neither half of a remote panel: no message returns the display, and the editor drives the
synth by parameter messages, not key presses ([H2](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#H2)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The whole panel: modes, menus and power-on keys, from a TI manual or the control MCU's code |
