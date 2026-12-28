# Eventide H3000 family: menu map

The H3000's front panel for OS 2.x as Eventide's manual describes it
([Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Manual.pdf)), with the power-on prompts from the
service manual. Complete for the mode keys, the five FUNCTION menus and the MIDI expert pages; each algorithm's
parameter pages differ and are not mapped. **Nothing was watched on a unit and no firmware was read.** A softkey is
written by the label the display shows above it, in brackets: `(Load)`.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM | load a program; pressed again, save or remove | program change | documented |
| C2 | FUNCTION | soft functions, display contrast, modulation, MIDI, sequencing and dumps, one menu per press | none | documented |
| C3 | PARAMETER | edit the loaded program's parameters, one menu per press | NRPN per parameter | documented |
| C4 | LEVELS | input levels; pressed again, output levels | NRPN | documented |
| C5 | BYPASS | relay bypass on and off | NRPN | documented |
| C6 | four softkeys | the functions named on the display's bottom line | none | documented |
| C7 | knob, up and down keys | change the selected value; scroll programs | none | documented |
| C8 | keypad 0–9, point, minus, ENT, CXL | type a number; CXL undoes a keystroke or steps back a menu | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program_load: power
    off --> power_on: power-on FUNCTION
    program_load --> program_save: PROGRAM
    program_load --> parameter: PARAMETER
    program_load --> function: FUNCTION
    program_load --> levels: LEVELS
    function --> midi_expert: (Expert)
    midi_expert --> midi_monitor: (MIDI-mon)
    power_on --> program_load: answers
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program.load` | the program number and name; (Load), (Origin) | (home) | choose and load a program | documented; home inferred |
| S2 | `program.save` | (Save), (Remove), (Info) and the like | PROGRAM | save the edit, remove a program, show free memory | documented |
| S3 | `program.name` | the name with a cursor; (Save It) | PROGRAM, (Save) | number and name of the new program | documented |
| S4 | `parameter.basic` | the loaded algorithm's parameter pages | PARAMETER | its parameters; PARAMETER for the next page, CXL for the last | documented |
| S5 | `parameter.expert` | the algorithm's expert pages | PARAMETER, (expert) | extra parameters; (return) leaves | documented |
| S6 | `function.soft` | the program's soft functions; the knob sets contrast when nothing else is selected | FUNCTION | four user-defined controls | documented |
| S7 | `function.modulation` | Modulation of Parameters: (Patch), (SoftFunc), (FuncGen), (Control) | FUNCTION x2 | patch controllers to parameters; the function generator | documented |
| S8 | `function.midi` | (Rcv=On), (Base=…), (Omni=…), (Expert) | FUNCTION x3 | MIDI receive, channel, omni | documented |
| S9 | `function.program-load` | the MIDI program load keys: (Pgm=…) and the map | FUNCTION x4 | program change off, ID or map; edit the map | documented |
| S10 | `function.compute` | MIDI Compute: (Seq=…), (Dumps) | FUNCTION x5 | sequencing mode | documented |
| S11 | `function.dumps` | (Dump Pre), (DumpEdit), (Dump Map) | FUNCTION x5, (Dumps) | send a dump | documented |
| S12 | `midi-expert.sysex` | Expert MIDI: (Dev = …), (SysX=…) | FUNCTION x3, (Expert) | device number, SysEx enable | documented |
| S13 | `midi-expert.monitor` | Expert MIDI Functions: (MIDI-mon), (Err= …) | FUNCTION x3, (Expert), (more) | lost-byte flag | documented |
| S14 | `midi-expert.fixes` | (Off=…), (Bank=…) | FUNCTION x3, (Expert), (more), (more) | note-off form, bank select form | documented |
| S15 | `midi-monitor` | MIDI Input in Hex, the last 13 bytes, a clock count T= | FUNCTION x3, (Expert), (more), (MIDI-mon) | nothing | documented |
| S16 | `levels.input` | input levels | LEVELS | both inputs by the knob, each by a softkey | documented |
| S17 | `levels.output` | output levels | LEVELS, LEVELS | both outputs, or each | documented |
| S18 | `power-on.remove` | Remove all presets ? (Yes) (No) | power-on: FUNCTION | | documented |
| S19 | `power-on.reset-os` | Reset the Operating System ? (Yes) (No) | power-on: FUNCTION, (No) | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `program.load` | | none | documented; the landing state inferred |
| M2 | `off` | power-on: FUNCTION | `power-on.remove` | | none | documented |
| M3 | `power-on.remove` | (No) | `power-on.reset-os` | the third softkey | none | documented |
| M4 | `power-on.remove` | (Yes) | `power-on.reset-os` | every user preset is removed | none | documented |
| M5 | `power-on.reset-os` | (Yes) | `parameter.basic` | settings to factory; program 100 loaded | none | documented |
| M6 | `power-on.reset-os` | (No) | `program.load` | | none | inferred |
| M7 | any | PROGRAM | `program.load` | from any other mode | program change | documented |
| M8 | `program.load` | PROGRAM | `program.save` | | none | documented |
| M9 | `program.save` | (Save) | `program.name` | | none | documented |
| M10 | `program.name` | (Save It) | same | writes the program to user memory | none | documented |
| M11 | `program.load` | (Load) | `parameter.basic` | loads the program shown | program change | documented |
| M12 | any | PARAMETER | `parameter.basic` | | none | documented |
| M13 | `parameter.basic` | (expert) | `parameter.expert` | | none | documented |
| M14 | `parameter.expert` | (return) | `parameter.basic` | | none | documented |
| M15 | any | FUNCTION | `function.soft` | from outside the FUNCTION menus | none | documented |
| M16 | `function.*` | FUNCTION | next | | none | documented |
| M17 | `function.compute` | (Dumps) | `function.dumps` | | none | documented |
| M18 | `function.dumps` | (Dump Pre), (DumpEdit), (Dump Map) | same | sends the dump | the dump requests | documented |
| M19 | `function.midi` | (Expert) | `midi-expert.sysex` | | none | documented |
| M20 | `midi-expert.*` | (more) | next | | none | documented |
| M21 | `midi-expert.monitor` | (MIDI-mon) | `midi-monitor` | | none | documented |
| M22 | `midi-monitor` | BYPASS x2 | `midi-expert.monitor` | | none | documented |
| M23 | any | LEVELS | `levels.input` | | none | documented |
| M24 | `levels.input` | LEVELS | `levels.output` | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every user program | `function.dumps` | (Dump Pre), with a computer recording | documented |
| T2 | Watch what MIDI arrives | `midi-monitor` | read the bytes; BYPASS twice to leave | documented |
| T3 | Set the SysEx device number | `midi-expert.sysex` | (Dev = …) and the knob | documented |
| T4 | Stop the unit taking dumps | `midi-expert.sysex` | (SysX=Off) | documented |
| T5 | See which algorithm a preset uses | `program.load` | hold (Origin) | documented |
| T6 | Clear a corrupted memory | `power-on.remove` | (Yes), then (Yes) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M4 | every user preset is removed | documented |
| K2 | M5 | every setting returns to the factory state; on S models user memory is cleared too | documented |
| K3 | M10 | overwrites the program number chosen | documented |
| K4 | `function.dumps` | a dump received in return replaces the user programs, map or edit | documented |

## Remote navigation

No. No message presses a key or reads the display: the panel can be followed only by the parameter NRPNs and program
changes the unit sends as it is used ([midi-documented.md](https://wiki.jamtronix.com/h3000/midi-documented/index.md#controllers-and-parameters)). The Eventide
SysEx call that the dump requests appear to be ([U1](https://wiki.jamtronix.com/h3000/midi-undocumented/index.md#U1), inferred, untried) could in principle run
the OS's own key and display routines.

## Open questions

| ID | Question |
|---|---|
| Q1 | The screen text of each FUNCTION and PROGRAM menu; nothing here was seen on a unit |
| Q2 | Whether FUNCTION wraps from MIDI Compute back to the soft functions |
| Q3 | The menus the B, SE, D/SX and H3500 models add |
