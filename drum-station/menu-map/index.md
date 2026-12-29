# Novation Drum Station: menu map

The front panel's modes and utility pages. The rows come from the owner's manual (version 1.1); **few
moves were watched on a unit, and the map was not checked against the firmware.** The map is complete at the level of modes and pages. The panel has a
2-digit LED display, five mode LEDs (PROGRAM, MIDI RX CH, MIDI TX CH, UTILITY, SAVE), a WRITE lamp and an EDIT light; a utility page shows its two-letter code and its
value in turn. The knobs and Select switches edit sounds, not pages, so they are listed under Panel only.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route drum-station STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (the adaptor) | power | none | documented |
| C2 | MODE | steps through the five modes: Program, MIDI RX Ch, MIDI TX Ch, Utility, Save, then back to Program | none | documented |
| C3 | 0–9 | two digits enter a number (program, channel); in Utility mode, buttons 1–9 open the nine utility pages | none | documented |
| C4 | − / COMPARE / SAVE TYPE, + / WRITE / SAVE | step a value down or up; while editing with WRITE enabled, compare and write; in Save mode, choose the save type and send | none | documented |
| C5 | AUDITION | plays the sound last touched; with 0, starts or stops the auto trigger; with − or +, its tempo; held at power-on, the version | none | documented |
| C6 | DRUM KIT 808, 909 | which kit the knobs and Utility mode edit | none | documented |
| C7 | WRITE switch | Protect or Enable; must be on Enable to store a program or take in a SysEx dump | none | documented |
| C8 | Knobs and Select switches | edit the sounds; each knob also sends its CC | each knob's CC ([midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md)) | documented |
| C9 | VOLUME | master and headphone level | CC 7 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power
    off --> version: AUDITION held
    version --> program
    program --> midi_rx: MODE
    midi_rx --> midi_tx: MODE
    midi_tx --> utility: MODE
    utility --> save: MODE
    save --> program: MODE
    program --> program_compare: COMPARE
    program_compare --> program: COMPARE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number, PROGRAM LED; EDIT flashes once a knob has moved | (home) | the program (digits or −/+); sounds by knob; with WRITE on Enable, a number then WRITE stores to 25–39 | documented |
| S2 | `program-compare` | EDIT flashing faster | WRITE=ENABLE, COMPARE | nothing: the stored program plays for comparison | documented |
| S3 | `version` | the OS version | power-on: AUDITION | nothing | documented; on one 1.3 unit, one try, not shown [measured 20 Dec 2026] |
| S4 | `midi-rx` | the channel, MIDI RX CH LED | MODE | receive channel 01–16 | documented |
| S5 | `midi-tx` | the channel, MIDI TX CH LED | MODE x2 | transmit channel 01–16 | documented |
| S6 | `utility.drum-select` | the drum's code (`bd`, `Sd`, `t1`…) with a kit LED | MODE x3, 1 | the drum the other utility pages edit; starts on the drum last touched | documented |
| S7 | `utility.front-cut` | `FC` and the value | MODE x3, 2 | 00–99 ms off the start of the drum | documented |
| S8 | `utility.velocity` | `tu`, `to`, `At`, `dE`, `Sn` or `UL` and `OF`/`On` | MODE x3, 3 | per knob, CC or velocity; `UL` = fixed level 100 or velocity; button 3 again steps to the next knob | documented |
| S9 | `utility.note-off` | `nO` and `rE`/`IG` | MODE x3, 4 | note off recognised or ignored | documented |
| S10 | `utility.gm-kit` | `Gn` and `80`/`90` | MODE x3, 5 | which kit sits on the General MIDI notes | documented |
| S11 | `utility.output` | the drum's code and `01`–`06` or `L4`–`R4`, `Ct` | MODE x3, 6 | an individual output or a stereo position | documented |
| S12 | `utility.assign-bank` | `AA`, `Ab`, `AC` or `Ad` and a drum code | MODE x3, 7 | the drum each assign bank plays; button 7 again steps to the next bank | documented |
| S13 | `utility.distortion` | `dS` and `0F`–`15` | MODE x3, 8 | distortion for the drum | documented |
| S14 | `utility.demo` | `dE` and the program the demo is playing | MODE x3, 9 | nothing: the demo loops until 9 again | documented |
| S15 | `save.single` | `SS`, SAVE LED | MODE x4 | + sends the selected program | documented |
| S16 | `save.all` | `SA`, SAVE LED | MODE x4, − | + sends every program and the channels | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `program` | | none | documented |
| M2 | `off` | power-on: AUDITION | `version` | | none | documented |
| M3 | `version` | AUDITION released | `program` | | none | inferred |
| M4 | `program` | MODE | `midi-rx` | | none | documented; measured 26 Dec 2026 |
| M5 | `midi-rx` | MODE | `midi-tx` | | none | documented; measured 26 Dec 2026 |
| M6 | `midi-tx` | MODE | `utility.drum-select` | | none | documented; measured 26 Dec 2026 |
| M7 | `utility.*` | MODE | `save.single` | | none | documented; measured 26 Dec 2026 |
| M8 | `save.*` | MODE | `program` | | none | documented; measured 26 Dec 2026 |
| M9 | `utility.*` | 1 | `utility.drum-select` | | none | documented; measured 26 Dec 2026 |
| M10 | `utility.*` | 2 | `utility.front-cut` | | none | documented; measured 26 Dec 2026 |
| M11 | `utility.*` | 3 | `utility.velocity` | | none | documented; measured 26 Dec 2026 |
| M12 | `utility.*` | 4 | `utility.note-off` | | none | documented; measured 26 Dec 2026 |
| M13 | `utility.*` | 5 | `utility.gm-kit` | | none | documented; measured 26 Dec 2026 |
| M14 | `utility.*` | 6 | `utility.output` | | none | documented; measured 26 Dec 2026 |
| M15 | `utility.*` | 7 | `utility.assign-bank` | | none | documented; measured 26 Dec 2026 |
| M16 | `utility.*` | 8 | `utility.distortion` | | none | documented; measured 26 Dec 2026 |
| M17 | `utility.*` | 9 | `utility.demo` | refused while the auto trigger runs | none | documented |
| M18 | `save.single` | − | `save.all` | | none | documented; measured 26 Dec 2026 |
| M19 | `save.all` | − | `save.single` | | none | measured 26 Dec 2026 |
| M20 | `program` | COMPARE | `program-compare` | after an edit, with WRITE on Enable | none | documented |
| M24 | `program` | WRITE=ENABLE | same | the WRITE LED flashes while enabled | none | documented |
| M21 | `program-compare` | COMPARE | `program` | the edit plays again | none | documented |
| M22 | `program` | AUDITION+0 | same | starts or stops the auto trigger | none | documented |
| M23 | `program` | a program number | same | selects it; an unsaved edit is lost | program change 0–39 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the OS version | `version` | | documented |
| T2 | Set the receive channel | `midi-rx` | two digits | documented |
| T3 | Back up every program | `save.all` | + | documented |
| T4 | Store an edited program | `program` | WRITE=ENABLE, two digits 25–39, WRITE, then WRITE=PROTECT | documented |
| T5 | Put a drum on its own output | `utility.drum-select` | choose the drum, 6, −/+ to `01`–`06` | documented |
| T6 | Load a SysEx program | `program` | WRITE=ENABLE, select the target 25–39, send the dump | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `program`, WRITE on Enable | a received all-programs dump replaces every program | documented |
| K2 | `program`, WRITE on Enable | a received single program replaces the selected one | documented |
| K3 | M23 | selecting another program drops an unsaved edit | documented |

## Remote navigation

No. MIDI selects programs and sets sound parameters, but no message is documented that changes mode, opens a page or
reads the display, and nothing about the panel state is sent back. Pressing MODE until the PROGRAM LED lights always
returns to `program`, but only by hand. With our unofficial [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md) every key can be pressed and
the display and lamps read over SysEx (O1 and O6 there).

## Open questions

| ID | Question |
|---|---|
| Q2 | How the version display ends (on release of AUDITION, or after a time) |
| Q3 | Whether any hidden page or test mode exists: none was found in the part of the v1.3 program read ([boot and firmware](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md)) |
