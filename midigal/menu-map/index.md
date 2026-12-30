# MidiSizer MidiGAL: menu map

The front panel with the stock MIDIpal firmware (v1.4 era): the app list and the way every app is edited, from the
[MIDIpal manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual). Each app's own
parameter pages are not listed: they are one scrolling list per app, all handled the same way. MidiSizer's own
firmwares share the encoder-and-brackets editing, add the switch, and have their own lists (see their pages, linked
from [sources.md](https://wiki.jamtronix.com/midigal/sources/index.md)); only their power-on keys are mapped here. **Nothing was watched on a unit and no
firmware was read.**

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route midigal STATE` prints
a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power: 9 V DC jack, and a slide switch printed "Power on/off" on the board's back edge | on and off | none | documented (the switch: [MidiSizer's build photo](https://midisizer.com/midigal/building-midigal/) of the v1.0a board) |
| C2 | encoder (turn) | scroll the current list; in brackets, change the value | none | documented |
| C3 | encoder (click) | put brackets round a value to edit it, click again to keep it (stored at once); in the app list, launch the app shown | none | documented |
| C4 | encoder (held about 2 s) | open the app list | none | documented |
| C5 | switch | MidiSizer firmwares only: functions per firmware; held at power-on, settings back to defaults | none | documented |
| C6 | MIDI IN / OUT LEDs | show traffic; blink in turn in the boot loader | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> run: power on
    off --> boot: encoder held
    boot --> run: last update packet
    run --> menu: encoder held
    menu --> run: click an app
```

## States

### Running an app

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `run.params` | the current app's parameter list, one parameter and its value (for example `bpm 123`) | (home) | nothing until a value is bracketed | documented |
| S2 | `run.edit` | the value in brackets (`bpm[123]`) | encoder click | the value; kept in EEPROM as soon as the brackets close | documented |

### App list

The list holds the apps the firmware build contains (some builds leave apps out), then the special entries.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S3 | `menu.apps` | the name of an app (for example `sequencr`); turning moves through `monitor`, `bpm cntr`, `chnfiltr`, `splitter`, `dispatch`, `chnmergr`, `divider`, `syncltch`, `clock`, `cc knob`, `contrllr`, `drums`, `randomiz`, `chordmem`, `arpeggio`, `delay`, `scale`, `sequencr`, `polyseq`, `lfo`, `tanpura`, `user prg` | encoder held | which app to launch | documented |
| S4 | `menu.notenuke` | `notenuke` | encoder held, turn encoder right to page | nothing | documented |
| S5 | `menu.sysxdump` | `sysxdump` | encoder held, turn encoder right to page | nothing | documented |
| S6 | `menu.reset` | `!reset!` | encoder held, turn encoder right to page | nothing | documented |
| S7 | `menu.version` | the firmware version (v1.2 and later) | encoder held, turn encoder right to page | nothing | documented; inferred (that it follows `!reset!`) |

### Power-on

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S8 | `boot` | MIDI IN and OUT LEDs blink in turn, then MIDI IN stays lit; it blinks per packet received | power-on: encoder | nothing: waits for a firmware update on MIDI IN | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power on | `run.params` | the last app runs | none | documented |
| M2 | `off` | power-on: encoder | `boot` | | none | documented |
| M3 | `off` | power-on: switch | `run.params` | MidiSizer firmwares: settings back to defaults | none | documented |
| M4 | `boot` | the last update packet arrives | `run.params` | boots the new firmware | a firmware update file, packets 250 ms or more apart | documented |
| M5 | `run.params` | turn encoder | same | next or previous parameter | none | documented |
| M6 | `run.params` | encoder click | `run.edit` | | none | documented |
| M7 | `run.edit` | turn encoder | same | changes the value | the MIDIpal SysEx block write (command `01`) sets a stored value directly | documented |
| M8 | `run.edit` | encoder click | `run.params` | the value is stored | none | documented |
| M9 | `run.*` | encoder held | `menu.apps` | about 2 s | none | documented |
| M10 | `menu.*` | turn encoder right | next | | none | documented |
| M11 | `menu.*` | turn encoder left | prev | | none | documented |
| M12 | `menu.apps` | encoder click | `run.params` | launches the app shown | MIDIpal SysEx app select (command `02`, argument = app number): the unit reboots into the app | documented |
| M13 | `menu.notenuke` | encoder click | same | sends Note Off for every note on every channel | none | documented |
| M14 | `menu.sysxdump` | encoder click | same | sends a SysEx backup of all settings | the SysEx block request (command `11`, argument 0) does the same | documented |
| M15 | `menu.reset` | encoder click | `run.params` | every setting back to factory | none | documented; inferred (where it ends) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Change app | `menu.apps` | turn to the app, click | documented |
| T2 | Back up the settings | `menu.sysxdump` | click; record the SysEx | documented |
| T3 | Find the firmware version | `menu.version` | read it | documented |
| T4 | Update or change firmware | `boot` | send the update file | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `menu.reset`, M15 | every setting lost, back to factory | documented |
| K2 | M3 | MidiSizer firmwares: settings back to defaults | documented |
| K3 | `boot` | an update replaces the firmware; a unit with a MidiSizer boot loader may refuse stock MIDIpal files | documented |

## Remote navigation

Partly, on the MIDIpal firmware: the documented SysEx selects the running app (M12), and reads and writes every
stored setting (M7, M14), so a script can set up an app without touching the panel. It cannot press the encoder,
read the display or learn which page is shown. On MidiSizer's own firmwares, whether the same SysEx works is not
known.

## Open questions

| ID | Question |
|---|---|
| Q1 | Where the version entry sits relative to `!reset!` |
| Q2 | Do MidiSizer's firmwares keep the MIDIpal app-select and settings SysEx? |
| Q3 | The menu structure of each MidiSizer firmware (MidiArp, MidiSeq, MidiDisp, ...) and what the switch does in each |
