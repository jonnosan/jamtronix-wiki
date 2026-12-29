# Eventide Eclipse: menu map

For software 4.0, from Eventide's [user manual](https://s3.amazonaws.com/com.eventide.downloads/Product+Manuals/EclipseUserManual.pdf)
(release 4.0.2). The five areas and their pages, the main sub-menus, the setup store and the power-on prompts are
mapped; the soft keys on each page and the parameter pages of each algorithm are not. Nothing was watched on a unit.
Page counts are those the manual mentions; an area may have more.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM | the program area; again, its next page; held about a second, the setup store | program change, bank select | documented |
| C2 | HOT KEYS | the current program's main parameters, and any assigned there | external controllers | documented |
| C3 | LEVELS | levels, wet/dry, routing outside the DSP, meter; again, the next page | external controllers | documented |
| C4 | SETUP | system settings over three pages | none | documented |
| C5 | PARAMETER | the program's algorithms, routing and parameters, block bypass, the modulation block, over three pages | external controllers; dedicated bypass controllers | documented |
| C6 | Four soft keys | act on the bracketed item above each: a value, a ganged pair, an action or a sub-menu | none | documented |
| C7 | Keypad, ENT, +/−, increment and decrement | type a value, confirmed with ENT; step a value | none | documented |
| C8 | Knob | changes the selected value | none | documented |
| C9 | TAP | shows or taps the tempo | MIDI clock | documented |
| C10 | BYPASS | bypasses by relay or DSP, or mutes, by the setup | dedicated bypass controller | documented |
| C11 | ^_BACK soft key | up one level from a sub-menu | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> levels: LEVELS
    program --> hotkeys: HOT KEYS
    program --> parameter: PARAMETER
    program --> setup: SETUP
    setup --> sub: soft key
    sub --> setup: SETUP or BACK
    program --> setups: hold PROGRAM
    off --> prompt: power-on with PROGRAM, SETUP or 8
    off --> update: power-on with 1 or 2
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program.p1` | the program list by the chosen criteria, LOAD, CRITERIA | (home) | which program to load; sorting | inferred (home); documented (the page) |
| S2 | `program.p2` | SAVE AS, UPDATE, COMPARE, REMOVE | PROGRAM | | documented |
| S3 | `levels.p1` | input gain, wet/dry and the other level keys | LEVELS | levels | documented |
| S4 | `levels.p2` | analog, digital and master levels, I/O mode | LEVELS x2 | levels | documented |
| S5 | `hotkeys.p1` | the program's hot keys | HOT KEYS | hot-key values | documented |
| S6 | `parameter.p1` | the algorithms in each block, block bypass, EDIT FXA, EDIT FXB | PARAMETER | | documented |
| S7 | `parameter.p2` | routing LEVELS, MIXER, EDIT MOD | PARAMETER x2 | routing | documented |
| S8 | `parameter.p3` | LOAD FXA, LOAD FXB | PARAMETER x3 | an algorithm per block | documented |
| S9 | `setup.p1` | TEMPO, DIG-IN, DIG-OUT, MODES | SETUP | tempo source, digital I/O, bypass and program-change modes | documented |
| S10 | `setup.p2` | DISP, MIDI, USERGRP, PEDALS | SETUP x2 | display, MIDI, groups, pedal calibration | documented |
| S11 | `setup.p3` | MAPS, EXTERNAL, DUMP, UTILITY | SETUP x3 | | documented |
| S12 | `sub.midi` | channel, MIDIMODE, SYSEX, SERIAL | SETUP x2, MIDI | channel, device ID, Sequence Out, clock out, SysEx speed, serial settings | documented |
| S13 | `sub.maps` | map number, program change number, program; RESETMAP | SETUP x3, MAPS | the three MIDI maps | documented |
| S14 | `sub.external` | EXT#1–16 and the dedicated controllers; CAPTURE | SETUP x3, EXTERNAL | controller sources | documented |
| S15 | `sub.dump` | data type and DUMP | SETUP x3, DUMP | which dump | documented |
| S16 | `sub.utility` | FREE MEM, VERSION, COPY; page 2 CLEAR, FIX, FORMAT | SETUP x3, UTILITY | | documented |
| S17 | `setups` | the stored setups, from [000] Factory Init | hold PROGRAM | load or save a setup | documented |
| S18 | `prompt.mute` | asks whether to discard the program and load MUTE | power-on: PROGRAM | | documented |
| S19 | `prompt.defaults` | asks whether to return to factory defaults | power-on: SETUP | | documented |
| S20 | `prompt.clear` | asks whether to clear internal memory | power-on: 8 | | documented |
| S21 | `update.card` | programming from the card, then a completion message | power-on: 1 | | documented |
| S22 | `update.serial` | Eventide Software Update Utility, awaiting contact | power-on: 2 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `program.p1` | | none | inferred |
| M2 | any | PROGRAM | `program.p1` | from another area | program change loads without it | documented |
| M3 | `program.*` | PROGRAM | next, wraps | | none | documented |
| M4 | any | LEVELS | `levels.p1` | from another area | none | documented |
| M5 | `levels.*` | LEVELS | next, wraps | | none | documented |
| M6 | any | HOT KEYS | `hotkeys.p1` | | none | documented |
| M7 | any | PARAMETER | `parameter.p1` | from another area | none | documented |
| M8 | `parameter.*` | PARAMETER | next, wraps | | none | documented |
| M9 | any | SETUP | `setup.p1` | from another area | none | documented |
| M10 | `setup.*` | SETUP | next, wraps | | none | documented |
| M11 | `setup.p2` | MIDI | `sub.midi` | | none | documented |
| M12 | `setup.p3` | MAPS | `sub.maps` | | none | documented |
| M13 | `setup.p3` | EXTERNAL | `sub.external` | | none | documented |
| M14 | `setup.p3` | DUMP | `sub.dump` | | none | documented |
| M15 | `setup.p3` | UTILITY | `sub.utility` | | none | documented |
| M16 | `sub.*` | ^_BACK | `setup.*` | up one level | none | documented |
| M17 | any | hold PROGRAM | `setups` | about a second | none | documented |
| M18 | `program.p1` | LOAD | same | loads the selected program | program change | documented |
| M19 | `sub.dump` | DUMP | same | sends the chosen dump to MIDI Out and the serial port | none | documented |
| M20 | `sub.utility` | CLEAR, YES | same | removes all internal programs | none | documented |
| M21 | `sub.utility` | FORMAT, YES | same | wipes the card | none | documented |
| M22 | `off` | power-on: PROGRAM | `prompt.mute` | | none | documented |
| M23 | `off` | power-on: SETUP | `prompt.defaults` | | none | documented |
| M24 | `off` | power-on: 8 | `prompt.clear` | | none | documented |
| M25 | `off` | power-on: 1 | `update.card` | an upgrade card inserted | none | documented |
| M26 | `off` | power-on: 2 | `update.serial` | | none | documented |
| M27 | any | BYPASS | same | bypass or mute, by the setup | dedicated bypass controller | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Find the software version | `sub.utility` | VERSION: system, modules, algorithms, presets, FPGA, hardware | documented |
| T2 | Turn SysEx on, set the device ID | `sub.midi` | SYSEX | documented |
| T3 | Back up internal programs | `sub.dump` | Internal Progs, DUMP; or copy them to a card with COPY | documented |
| T4 | Load any program by MIDI | — | send bank select (CC 0, the hundreds digit) then a program change | documented |
| T5 | Update the software | `off` | power-on with 1 (card) or 2 (serial) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `prompt.clear` | answering yes erases programs 0–99 and resets SETUP and LEVELS | documented |
| K2 | `prompt.defaults` | answering yes resets all SETUP values; programs are kept | documented |
| K3 | `prompt.mute` | answering yes loses changes to the current program and the modulation block | documented |
| K4 | M20 | removes every internal program | documented |
| K5 | M21 | wipes the memory card | documented |
| K6 | `update.card`, `update.serial` | rewrite the system; from 4.01 all user programs are erased | documented |
| K7 | `sub.dump` | a received Internal Progs dump erases internal memory first; a corrupt one leaves nothing | documented |

## Remote navigation

Not by documented means. MIDI loads programs (program change, bank select), moves parameters through the 16 external
controllers, steps programs and bypasses by dedicated controllers, and dumps and loads data; nothing in the manual
presses a key or reads the display. Eventide's 3.5 notes add H8000-compatible MIDI remote functions for its E-Control
plug-in, not described for the Eclipse; whether they include key presses or a display read is an open question
([midi-undocumented.md](https://wiki.jamtronix.com/eclipse/midi-undocumented/index.md)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The soft keys on each page, and any pages past those the manual names |
| Q2 | The screen the unit starts on |
| Q3 | Whether the E-Control remote functions can press keys or read the screen |
