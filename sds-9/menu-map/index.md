# Simmons SDS 9: menu map

For the software in the [user guide](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) (no version
named). Modes only: the three modes on the MODE button, bank and kit selection and the play-mode buttons; the
programming and MIDI pages are summarised from the guide's contents. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | steps play, prog, midi and back to play; an LED shows which | none | documented |
| C2 | five function buttons | their meaning is printed above each mode's LED: in play, Button Tap, Auto Trigger and others; in prog, Voice Select, Save Voice and others | none | documented |
| C3 | BANK SELECT | bank A–D (LEDs) | none | documented |
| C4 | KIT SELECT, and the footswitch | kit 1–5 in the bank, wrapping; the footswitch is wired to the same button | none | documented |
| C5 | Programme Variable knobs 1–7 | the selected voice's parameters; in Auto Trigger, knob 5 is the trigger level and 6 the speed | none | documented |
| C6 | Sensitivity knobs | one per channel, two for the snare (head and rim) | none | documented |
| C7 | Display | one 7-segment digit, bank and mode LEDs | none | documented |
| C8 | Output level knobs | MIX and one per voice (bass, snare/rim, high, medium and low tom) | none | documented |
| C9 | Channel lights | two under each sensitivity knob; the 8255's port A drives one programme light per channel, the other is not on the computer sheet | none | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics), [Reverb listing photo](https://reverb.com/item/84797250-simmons-sds9-6-channel-drum-synthesizer-1985-black)) |
| C10 | Rim PROM light | lit for rim sound B, dark for A | none | reported ([Reverb listing photo](https://reverb.com/item/84797250-simmons-sds9-6-channel-drum-synthesizer-1985-black), the printed legend) |
| C11 | Headphones socket, power switch | on the top panel, top right | none | reported ([Reverb listing photo](https://reverb.com/item/84797250-simmons-sds9-6-channel-drum-synthesizer-1985-black)) |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> prog: MODE
    prog --> midi: MODE
    midi --> play: MODE
    play --> autotrig: Auto Trigger
    autotrig --> play: Auto Trigger
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the kit number, its bank, the play LED | (home) | kit | documented |
| S2 | `autotrig` | voices triggered in turn | Auto Trigger | speed, level (knobs 6, 5); kits can still be changed | documented |
| S3 | `prog` | the prog LED: voice select, save and the other programming functions | MODE | the voices' parameters | documented |
| S4 | `midi` | the MIDI LED: enable, initialise, notes, modes, dumps | MODE x2 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | always factory kit A1 | none | documented |
| M2 | `play` | MODE | `prog` | | none | documented |
| M3 | `prog` | MODE | `midi` | | none | documented |
| M4 | `midi` | MODE | `play` | | none | documented |
| M5 | `play` | BANK SELECT | same | next bank | none | documented |
| M6 | `play`, `autotrig` | KIT SELECT | same | next kit in the bank, 5 back to 1; also the footswitch | none | documented |
| M7 | `play` | Auto Trigger | `autotrig` | | none | documented |
| M8 | `autotrig` | Auto Trigger | `play` | | none | inferred |
| M9 | `play` | Button Tap | same | the buttons play the drums | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Hear every factory kit | `play` | BANK SELECT and KIT SELECT, or Auto Trigger | documented |
| T2 | Turn MIDI on | `midi` | the enable function | documented (the chapter); its keys not read |
| T3 | Save kits | `midi` or tape | the dump functions | documented (the chapters); their keys not read |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `prog` | initialising the user kits replaces them (the guide's contents name the function) | inferred |
| K2 | `midi` | initialising the MIDI data resets every MIDI setting | documented (the chapter); what it erases inferred |

## Remote navigation

No. Nothing documented presses a button or reads the display over MIDI; kits follow program changes if voice changes
are assigned.

## Open questions

| ID | Question |
|---|---|
| Q1 | The five buttons' labels in each mode, and the programming pages |
| Q2 | How user kits are chosen beside factory kits |
| Q3 | The key sequence for each dump and initialise function |
