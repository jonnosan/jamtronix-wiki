# MOTU 828mk3: menu map

**Not mapped.** The unit has a front-panel display and controls, but no manual was read for this write-up, so its
menus are not listed here. Only the two states that need no manual are given. Nothing was tried on a unit. The
format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | POWER | on and off | none | inferred |
| P2 | the front-panel display and its controls | not mapped | not known | documented (exists, user guide) |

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
| S2 | `loader` | the USB boot loader: the display untouched, the board's USB header shows `828mk3 Bootloader` | POWER, power-on with PAGE held | nothing; the loader takes the flash protocol ([boot](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#usb-boot-loader-and-its-flash-protocol)) | measured 28 Dec 2026; code |
| S3 | `debug` | a 28-page debug menu, until power-off; some pages erase the saved settings | hold PAGE and release VALUE on Factory Defaults in SETUP | see [the hidden debug menu](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md#hidden-debug-menu) | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `running` | | none | inferred |
| M3 | `off` | power-on with PAGE held | `loader` | also when the application's sum is wrong | none | measured 28 Dec 2026; code |
| M4 | `running` | hold PAGE and release VALUE on Factory Defaults in SETUP | `debug` | | none | code |
| M2 | `running` | POWER | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | update the firmware | `running` | run MOTU's updater on a computer connected by FireWire | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | during a firmware update | an update interrupted part way may leave the unit unable to start; not described by MOTU | inferred |

## Remote navigation

**Not known.** Over FireWire the computer sets the clock, the optical modes and the mixer (see
[hardware.md](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md)), but nothing published reads the display or presses a key. Over MIDI nothing is known.

## Open questions

| ID | Question |
|---|---|
| Q1 | The front-panel menu tree (from the user guide) |
| Q2 | Power-on key combinations: a factory reset, a version display, a test mode |
