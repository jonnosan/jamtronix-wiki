# MidiSizer MidiGAL

A small MIDI processor box (one MIDI IN, one MIDI OUT, an 8×2 LCD, a clickable encoder and a switch) designed by
MidiSizer as a hardware superset of the Mutable Instruments MIDIpal. It runs one firmware at a time: the stock
MIDIpal firmware, or one of MidiSizer's own (MidiArp, MidiSeq, MidiDisp and others).

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MidiSizer (designer Pete Kvitek, GitHub [kvitekp](https://github.com/kvitekp)) |
| I2 | Model(s) covered | MidiGAL; the stock [MIDIpal](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual) firmware it runs |
| I3 | Firmware studied | **none read.** Everything here comes from the designer's pages and the MIDIpal manual and source |
| I4 | Units examined | none for this write-up: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the MIDIpal firmware's SysEx and clock handling, and MidiSizer's notes on its own firmwares, restated | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not yet studied; MidiSizer's own firmwares are closed and their SysEx (other than the update) is not described | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the chips and fuses, from the designer; the schematic is published | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | update over MIDI with two boot loaders; firmware files published | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | MIDIpal settings in EEPROM, readable and writable by SysEx; MidiSizer's formats not described | [file-formats.md](file-formats.md) |
| S6 | Menu map | the MIDIpal firmware's app list and in-app navigation, from its manual; MidiSizer's firmwares only in outline | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Most of the device is public**: an ATmega328P at 20 MHz, a published schematic, a published test-firmware source offered as a base for new firmware, and the unmodified MIDIpal v1.4 firmware runs on it ([MidiGAL page](https://midisizer.com/midigal/), [build page](https://midisizer.com/midigal/building-midigal/)) | documented |
| F2 | **Two boot loaders with different SysEx manufacturer IDs**: the MIDIpal one and MidiSizer's own. A unit takes the update files for its own boot loader; MidiSizer ships `_pal` variants for MIDIpal-bootloader units | documented |
| F3 | Firmware is updated over MIDI IN with the encoder held at power-on, from a SysEx file or a [Web MIDI updater](https://www.kvitek.com/midisizer/midigal); owners leave 150–250 ms between packets | documented; reported (timing) |
| F4 | The stock MIDIpal firmware has a **documented SysEx settings protocol**: read and write any EEPROM block, dump everything, and **select the running app remotely** (the unit reboots into it) | documented |
| F5 | Alternative firmware is plentiful: [pichenettes/midipal](https://github.com/pichenettes/midipal) and its forks ([MachFour/midipal](https://github.com/MachFour/midipal), [Ixox/midipal](https://github.com/Ixox/midipal), [lauterzeit/midipal](https://github.com/lauterzeit/midipal)) and the designer's own [kvitekp/midigrids](https://github.com/kvitekp/midigrids) | documented; reported (forks) |
| F6 | What stays closed: the source of MidiSizer's own apps (MidiDisp, MidiArp, MidiSeq, MidiClk, MidiSync, MidiScale, MidiLFO) and of its boot loader. They ship as SysEx update files, so they are AVR images readable off line | documented; inferred (readable) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# MidiSizer MidiGAL: documented MIDI implementation

The MidiGAL has no MIDI implementation chart of its own. What is documented comes from two places: the
[MIDIpal manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual) for the stock
firmware, and MidiSizer's pages for each of its own firmwares. Restated here in our own words.

## Sources

The MIDIpal manual (HTML, firmware v1.4 era); the [MidiGAL page](https://midisizer.com/midigal/) and its comment
thread; the per-firmware pages such as [MidiDisp](https://midisizer.com/midigal/mididisp/) and
[MidiSeq](https://midisizer.com/midigal/midiseq-sequencer/). Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | SysEx header (MIDIpal firmware) | `F0 00 21 02 00 03 <command> <argument> <payload> <checksum> F7`: Mutable Instruments' ID, product `00 03` | documented |
| C2 | Payload encoding | each byte sent as two nibbles, high first | documented |
| C3 | Checksum | the sum of the payload bytes, modulo 256, sent as two nibbles | documented |
| C4 | Channels | each app has one output channel setting; some apps also listen on it | documented |

## Messages

### SysEx (MIDIpal firmware)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | command `01`, argument = size (≤ 32) | write a block into the settings EEPROM; the payload starts with the 2-byte address | MIDIpal manual | documented |
| M2 | command `02`, argument = app number | switch to that app; the unit reboots into it | MIDIpal manual | documented |
| M3 | command `11`, argument = size | request a block; payload = 2-byte address. Argument 0 dumps the whole EEPROM; sizes over 32 come back in 32-byte chunks about 150 ms apart | MIDIpal manual | documented |
| M4 | `sysxdump` (menu item) | sends a SysEx backup of all settings | MIDIpal manual | documented |

### Clock and transport (MIDIpal firmware)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M5 | Clock, Start, Stop | each clocked app has an internal or external clock setting; on external it needs Start, clock and Stop to run | MIDIpal manual | documented |
| M6 | Continue, Song Position | not mentioned | MIDIpal manual | documented (absence) |
| M7 | pass-through | the monitor and BPM apps forward everything; the clock-source app forwards everything except clock; the generator apps' behaviour is not stated | MIDIpal manual | documented |

### MidiSizer's own firmwares (outline)

| ID | Firmware | MIDI it documents | Source | Tag |
|---|---|---|---|---|
| M8 | all | every MidiSizer firmware syncs to MIDI clock or runs on its own clock; no audio or trigger sync | MidiGAL page comments | documented |
| M9 | MidiDisp | notes on one input channel spread over up to 8 output channels (cyclic, voice-stealing, random, by velocity, or stacked), other channels passed through; 100 programs, chosen by Program Change after Bank Select MSB/LSB = 7F | [MidiDisp page](https://midisizer.com/midigal/mididisp/) | documented |
| M10 | MidiArp | an arpeggiator; auto-start on a note, on MIDI Start (then also Stop and Continue), or both; learnable CC control of its parameters; Program Change selects one of 100 memories | MidiArp page | documented |
| M11 | MidiSeq | a polyphonic step sequencer; clock `int`, `ext`, `intOut`, `extOut` (the last two also pass Start/Stop on) | [MidiSeq page](https://midisizer.com/midigal/midiseq-sequencer/) | documented |
| M12 | MidiGrids | Mutable Grids as a MIDI drum generator; CCs 14–21 for fills, map X/Y, chaos and accent | MidiGAL page comments | documented |

## Where the unit differs from the documents

Not studied: nothing has been tried on a unit for this write-up.


# MidiSizer MidiGAL: undocumented MIDI

**No firmware has been read for this device**, so nothing here comes from the code.

## Summary

- The stock MIDIpal firmware is open source ([pichenettes/midipal](https://github.com/pichenettes/midipal)), so for
  that firmware there is nothing hidden to find: its source is the full description (inferred).
- MidiSizer's own firmwares are closed. Their pages describe the musical functions and some CCs, but not whether
  they keep the MIDIpal SysEx protocol, or what else they accept (documented absence).
- Against the usual targets: **test mode**: MidiSizer publishes a test firmware (`midigal_112`) with its source,
  a separate image rather than a mode (documented); **screen read** and **key press over MIDI**: none known.

## Messages

None found: no MidiSizer firmware has been read.

## How it was found

Desk research only (20 Dec 2026): the designer's pages, the MIDIpal manual and its source repository.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do MidiSizer's firmwares answer the MIDIpal SysEx (`00 21 02 00 03`) settings and app-select commands, or a protocol of their own? |
| Q2 | MidiSizer's boot-loader manufacturer ID and packet format (the update files carry it) |
| Q3 | Does any MidiSizer firmware read the LCD or take key presses over MIDI? |
| Q4 | What the published test firmware (`midigal_112`) exercises |


# MidiSizer MidiGAL: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Microchip (Atmel) ATmega328P, 20 MHz crystal; a 16 MHz crystal is reported not to work with the published fuse values | documented; reported (16 MHz) |
| H2 | Fuses | low `FF`, high `D4`, extended `FD` | documented |
| H3 | Display and controls | 8×2 character LCD, clickable encoder, one push switch (the MIDIpal has an 8×1 LCD and no switch) | documented |
| H4 | MIDI | one IN (6N137 optocoupler), one OUT; red and green activity LEDs as on the MIDIpal | documented |
| H5 | Storage | the CPU's internal EEPROM, plus an optional external I²C EEPROM (a 24LC128 was used) | documented |
| H6 | Expansion | 4 I/O ports (the MIDIpal has 8) | documented |
| H7 | Programming header | optional 3×2 ISP header for an AVR programmer | documented |
| H8 | Power | 9 V DC, centre positive, 2.1 mm (the MIDIpal allows 5–9 V or a 9 V battery) | documented |
| H9 | USB | none | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ATmega328P | CPU, flash, RAM, EEPROM | — | documented |
| P2 | 24LC128 (optional) | external EEPROM, I²C | not stated | documented |
| P3 | 6N137 | MIDI IN opto | — | documented |

## Memory map

The ATmega328P's own map (32 KB flash including the boot-loader section, 2 KB RAM, 1 KB EEPROM) applies; how
MidiSizer divides the flash between its boot loader and the application is not published (inferred: the
datasheet; not read from an image).

## Sources

The designer's [MidiGAL page](https://midisizer.com/midigal/) and [build page](https://midisizer.com/midigal/building-midigal/),
and the published [schematic](https://midisizer.com/wp-content/uploads/2015/03/midigal_sch.pdf) (details in
[sources.md](sources.md)). Gerbers are not published.


# MidiSizer MidiGAL: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Firmware ships as SysEx update files (zips) on midisizer.com: for example [midiarp_114](https://midisizer.com/wp-content/uploads/2026/04/midiarp_114.zip), [midiseq_116](https://midisizer.com/wp-content/uploads/2025/12/midiseq_116.zip), [midiclock_121](https://midisizer.com/wp-content/uploads/2025/11/midiclock_121.zip); the [MidiGAL page](https://midisizer.com/midigal/) also lists mididsp_120, midisync_124, midiscale_110, midigrids_101, midilfo_101 and midigal_112 (a test firmware) | documented |
| B2 | Each MidiSizer firmware also comes as a `_pal` file for units whose boot loader is the MIDIpal one | documented |
| B3 | Source published: the test firmware (`midigal_src.zip`, offered as a base for new firmware) and [kvitekp/midigrids](https://github.com/kvitekp/midigrids). The other MidiSizer apps are closed. No licence is stated | documented |
| B4 | The stock MIDIpal firmware and its source: [pichenettes/midipal](https://github.com/pichenettes/midipal) (built on [pichenettes/avril](https://github.com/pichenettes/avril)); custom builds are turned into update files with that repository's `tools/hex2sysex/hex2sysex.py` | documented; reported (use for the MidiGAL) |

## Boot sequence

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | nothing | the last firmware runs its last app | documented |
| K2 | the encoder | **boot loader**: the LEDs blink in turn, then MIDI IN waits for an update | documented |
| K3 | the switch | MidiSizer firmware: settings back to their defaults | documented (MidiSizer's update notes) |

On the MIDIpal firmware the version is shown at the end of the app list, and `!reset!` there restores factory
settings (documented, MIDIpal manual).

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Enter K2, then send the SysEx update to MIDI IN (MIDIpal updates are up to 256 packets, about a minute; a broken transfer can be restarted; the unit boots the new firmware after the last packet) | documented (MIDIpal manual) |
| U2 | Leave 150–250 ms between packets | documented (MIDIpal manual: 250 ms or more); reported (MidiGAL owners) |
| U3 | A [Web MIDI updater](https://www.kvitek.com/midisizer/midigal) (Chrome, Edge, Firefox) sends the files | documented |
| U4 | **Two boot loaders** with different manufacturer IDs; some units refuse stock MIDIpal files, and need the `_pal` or MidiGAL-patched images | documented |
| U5 | The boot loader sits in the AVR boot section and is not rewritten by an update, so a failed transfer is recovered by entering K2 again; an ISP header recovers anything else | inferred (AVR boot-section design; the ISP header is documented) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The MidiSizer boot loader's manufacturer ID, packet format and size |
| Q2 | Whether that boot loader can be replaced over MIDI, or only by ISP |
| Q3 | How MidiSizer's applications and boot loader divide the flash |


# MidiSizer MidiGAL: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](boot-and-firmware.md); how a dump travels over MIDI is in the midi-* files.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| T1 | ATmega328P EEPROM | app settings; written as soon as a value is edited (no save step) | MIDIpal SysEx block read/write ([midi-documented.md](midi-documented.md)) | documented |
| T2 | external I²C EEPROM (optional) | MidiSizer firmwares' memories (for example 100 MidiArp memories, 64 MidiSeq sequences) | not described | inferred (which firmware uses it) |

## Formats

**MIDIpal firmware:** the settings are raw EEPROM blocks, addressed by the SysEx block commands; their layout is
the firmware's own source, [pichenettes/midipal](https://github.com/pichenettes/midipal) (documented; not
restated here). **MidiSizer firmwares:** not decoded.


# MidiSizer MidiGAL: menu map

The front panel with the stock MIDIpal firmware (v1.4 era): the app list and the way every app is edited, from the
[MIDIpal manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual). Each app's own
parameter pages are not listed: they are one scrolling list per app, all handled the same way. MidiSizer's own
firmwares share the encoder-and-brackets editing, add the switch, and have their own lists (see their pages, linked
from [sources.md](sources.md)); only their power-on keys are mapped here. **Nothing was watched on a unit and no
firmware was read.**

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route midigal STATE` prints
a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power (9 V DC jack) | on and off; no switch documented | none | documented |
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


# MidiSizer MidiGAL: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MidiGAL page, with the designer's answers in its comments | read 2026 | [midisizer.com/midigal](https://midisizer.com/midigal/) | hardware, firmware list, boot loaders |
| D2 | Building MidiGAL | read 2026 | [midisizer.com/midigal/building-midigal](https://midisizer.com/midigal/building-midigal/) | CPU, fuses, ISP header, update procedure |
| D3 | MidiGAL schematic | 2015 | [midigal_sch.pdf](https://midisizer.com/wp-content/uploads/2015/03/midigal_sch.pdf) | parts |
| D4 | Firmware pages: MidiDisp, MidiSeq, MidiArp | read 2026 | [MidiDisp](https://midisizer.com/midigal/mididisp/), [MidiSeq](https://midisizer.com/midigal/midiseq-sequencer/), [MidiArp](https://midisizer.com/midiarp/) | firmware functions |
| D5 | MIDIpal manual (Mutable Instruments, HTML archive) | firmware v1.4 era | [manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual), [firmware archive](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/firmware) | SysEx, clock, apps, update |

## Firmware builds read

None.

## Tools

| ID | Tool | Use |
|---|---|---|
| L1 | [Web MIDI updater](https://www.kvitek.com/midisizer/midigal) | sends MidiGAL firmware (the designer's) |
| L2 | `tools/hex2sysex/hex2sysex.py` in [pichenettes/midipal](https://github.com/pichenettes/midipal) | turns a build into an update file |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [pichenettes/midipal](https://github.com/pichenettes/midipal) | the MIDIpal firmware source the MidiGAL runs (no licence detected) |
| A2 | [pichenettes/avril](https://github.com/pichenettes/avril) | the AVR library it is built on; the designer's fork [kvitekp/avril](https://github.com/kvitekp/avril) |
| A3 | [MachFour/midipal](https://github.com/MachFour/midipal) | a MIDIpal fork with changes of its own (9 commits ahead) |
| A4 | [Ixox/midipal](https://github.com/Ixox/midipal) | a MIDIpal fork ported to a 2×16 LCD |
| A5 | [lauterzeit/midipal](https://github.com/lauterzeit/midipal) | a MIDIpal fork with Song Position changes |
| A6 | [kvitekp/midigrids](https://github.com/kvitekp/midigrids) | MidiGrids for the MidiGAL, by the designer (source only) |
| A7 | [kvitekp/midi2trigger](https://github.com/kvitekp/midi2trigger) | the designer's ATmega328 MIDI-to-trigger firmware |
| A8 | [elektronauts: "Anybody using MidiGAL?"](https://stage2.elektronauts.com/t/anybody-using-midigal/50068) | owners' notes |
