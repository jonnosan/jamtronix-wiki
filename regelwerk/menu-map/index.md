# Doepfer Regelwerk: menu map

For software V1.2 to V1.7x, from Doepfer's manual (the October 2000 PDF and the May 1998 online edition). Complete at
the level of the sixteen menu buttons and the transport keys; the parameters inside each menu are listed under
"Set here", in the order repeated presses of its button step through them (round and round), not as states. The
manual numbers the menu buttons 1 to 16, top row left to right then bottom row. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Dec -1/<, Inc +1/> (menu buttons 1, 2) | step left or right in a page or string; lower or raise a value by one | none | documented |
| C2 | Menu buttons 3–16 | open a menu; pressing again steps through its pages | none | documented |
| C3 | Alpha dial | change the value shown; also picks a fader in fader mode | none | documented |
| C4 | 24 fader select keys (upper row, with LEDs) | pick the fader to show or edit; in the tool menus, bank and number keys for presets, patterns and snapshots; in sequencer mode, keys 9–24 are gate on/off for steps 1–16 | none | documented |
| C5 | 24 key on/off keys (lower row, with LEDs) | each key's on and off events and its fader's mute; in sequencer mode, keys 9–16 select a track and 17–24 switch tracks on | none | documented |
| C6 | 24 faders | send their events; in sequencer mode faders 9–24 set the notes or velocities of steps 1–16, and only faders 1–8 keep fader-mode duty | the fader's stored value can be set by a matching MIDI event (`UpdateFad`) | documented |
| C7 | START, STOP, CONT | run from the start, stop (first press pauses, the second stops and sends all notes off), continue; each sends its real-time message and string | `FA`, `FC`, `FB` at the chosen input, in an external MIDI sync mode | documented |
| C8 | TEMPO | shows and sets the tempo, 50–255 BPM, kept with the pattern | none | documented |
| C9 | << (REW), >> (FORW) | send their strings only | none | documented |
| C10 | SNAPSHOT | sends every fader's event and arms a store to a snapshot slot | none | documented |
| C11 | ENTER/OK | confirms; its LED blinks when a confirmation is due | none | documented |
| C12 | 2 x 16 LCD | the page, or in fader mode a monitor of the fader's event | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> fader: power
    off --> init: power-on START
    init --> fader: OK
    fader --> faderedit: FADER EDIT
    fader --> faderparam: FADER PARAM.
    fader --> keyonedit: KEY ON EDIT
    fader --> keyoffedit: KEY OFF EDIT
    fader --> keyparam: KEY PARAM.
    fader --> special: SPECIAL FUNCT.
    fader --> stringedit: STRING EDIT
    fader --> edittools: EDIT TOOLS
    fader --> snaptools: SNAP TOOLS
    fader --> prestools: PRES/PATT TOOLS
    fader --> sync: SEQU. SYNC
    fader --> seqparam: SEQU. PARAM.
    fader --> seqmode: SEQU. MODE
    fader --> tempo: TEMPO
    faderedit --> fader: FADER MODE
    seqmode --> fader: FADER MODE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `fader` | fader mode: the fader's name, position and value over its event and data bytes | (home) | nothing; moving or selecting a fader sends its event | documented; that it is the start state reported ([Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| S2 | `faderedit` | Fader Edit for the selected fader | FADER EDIT | MIDI channel, event (with the meta events), first data byte, second data byte, string editor | documented |
| S3 | `faderparam` | Fader Param. | FADER PARAM. | lower value, upper value, actuation mode, threshold, MIDI input mode, master/slave, learn mode | documented |
| S4 | `keyonedit` | Key On Edit | KEY ON EDIT | channel, event, two data bytes, string | documented |
| S5 | `keyoffedit` | Key Off Edit | KEY OFF EDIT | the same for the key-off event | documented |
| S6 | `keyparam` | Key Param. | KEY PARAM. | mute value, demute value, switch mode | documented |
| S7 | `special` | Special Function | SPECIAL FUNCT. | hook mode, its threshold, overdub, MIDI lock, fader samples per second | documented |
| S8 | `stringedit` | String Edit | STRING EDIT | the fader's name; the strings for preset, START, STOP, CONT, REW, FORW | documented |
| S9 | `edittools` | Edit Tools | EDIT TOOLS | copy a fader's or key's event or string to another | documented |
| S10 | `snaptools` | Snap Tools | SNAP TOOLS | get, store and delete snapshots; memory used | documented |
| S11 | `prestools` | Preset/Pattern Tools | PRES/PATT TOOLS | get, store, send by SysEx, initialise a preset or pattern | documented |
| S12 | `sync` | `SYNC- INTERN / EXT.` | SEQU. SYNC | clock source, continue behaviour, real-time outputs | documented |
| S13 | `seqparam` | Sequencer Parameters for the selected track | SEQU. PARAM. | MIDI channel, note number, step time, gate time, end step | documented |
| S14 | `seqmode` | Sequencer Mode | SEQU. MODE | each step's note and velocity (gate keys choose the step) | documented |
| S15 | `tempo` | the tempo, over the current page | TEMPO | 50–255 BPM | documented |
| S16 | `init` | `INIT MENUE! <OK>` / `FORMAT PRESET RAM` | power-on: START | nothing | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `fader` | | none | documented; the start state reported ([Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| M2 | `off` | power-on: START | `init` | | none | documented |
| M3 | `init` | OK | `fader` | formats all user memory first | none | documented |
| M4 | any | FADER MODE | `fader` | | none | documented |
| M5 | any | FADER EDIT | `faderedit` | | none | documented |
| M6 | any | FADER PARAM. | `faderparam` | | none | documented |
| M7 | any | KEY ON EDIT | `keyonedit` | | none | documented |
| M8 | any | KEY OFF EDIT | `keyoffedit` | | none | documented |
| M9 | any | KEY PARAM. | `keyparam` | | none | documented |
| M10 | any | SPECIAL FUNCT. | `special` | | none | documented |
| M11 | any | STRING EDIT | `stringedit` | | none | documented |
| M12 | any | EDIT TOOLS | `edittools` | | none | documented |
| M13 | any | SNAP TOOLS | `snaptools` | | none | documented |
| M14 | any | PRES/PATT TOOLS | `prestools` | | none | documented |
| M15 | any | SEQU. SYNC | `sync` | | none | documented |
| M16 | any | SEQU. PARAM. | `seqparam` | | none | documented |
| M17 | any | SEQU. MODE | `seqmode` | | none | documented |
| M18 | any | TEMPO | `tempo` | | none | documented |
| M19 | `faderedit`, `faderparam`, `keyonedit`, `keyoffedit`, `keyparam`, `special`, `stringedit`, `edittools`, `snaptools`, `prestools`, `sync`, `seqparam`, `seqmode` | the same menu button again | same | the next page of the menu, round and round | none | documented |
| M20 | `prestools` | OK | same | on Store or Init: overwrites the slot or the edit buffer; on SysEx: sends the dump | none | documented |
| M21 | `edittools` | OK | same | copies; there is no undo | none | documented |
| M22 | `faderedit` | OK | `fader` | on ending a string's length, the unit leaves the menu | none | documented; where it lands inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up a preset or pattern | `prestools` | to the SysEx page, choose the slot with the bank and number keys, OK | documented |
| T2 | Make a fader send a SysEx string | `faderedit` | event `String`, set the value's position, set the length with the end mark, then enter the bytes | documented |
| T3 | Follow an external MIDI clock | `sync` | `Ext. MCL1` or `Ext. MCL2`; it resets at power-off | documented |
| T4 | Let a computer set the faders | `faderparam` | input mode `UpdateFad` on the fader | documented |
| T5 | Store a pattern | `prestools` | Store, choose a pattern slot (bank keys 5–8), OK | documented |
| T6 | Wipe the unit | `init` | OK | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | every preset, pattern, string and snapshot is erased | documented |
| K2 | M20 | Store and Init overwrite without undo | documented |
| K3 | M21 | a copy overwrites the destination fader's data without undo | documented |
| K4 | A received dump | replaces the slot named inside it, whatever is selected | documented |

## Remote navigation

No. No message presses a key or reads the display; MIDI can only start, stop and clock the sequencer, set faders'
stored values (`UpdateFad`) and load dumps (documented). A script cannot know which menu is shown.

## Open questions

| ID | Question |
|---|---|
| Q1 | The first page each menu shows when opened, and whether it is the last one used |
| Q2 | Whether a meta-event fader in `UpdateFad` mode lets MIDI change sequencer values, which would be a partial remote |
| Q3 | The pages of the German manual's longer sections, not in the English editions |
