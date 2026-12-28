# Akai XE8: menu map

For the software in Akai's [operator's manual](https://www.manualslib.com/manual/999905/Akai-Xe8.html) (no version
named). Complete at the level the panel has: the 11 positions of the PLAY/EDIT SELECT switch, each with three
parameters chosen by P-SEL. Every row is from the manual. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY/EDIT SELECT | an 11-position rotary switch: UTILITY, NOTE, TUN-MOD, TUNE, PROGRAM, PLAY, OUTPUT, VCA-MOD, VCA-ENV, SW-RANGE, SW-TIME | none | documented |
| C2 | P-SEL | steps PARAMETER 1, 2, 3 of the position (LEDs show which) | none | documented |
| C3 | S-SEL | sample source for the sound: INT, EXT1 (front card), EXT2 (rear card) | none | documented |
| C4 | DATA (inner) / SOUND NO (outer) | the value; the sound 1–16 being edited | none | documented |
| C5 | VOLUME (inner) / VELOCITY (outer) | mix and headphone level; the SHOT key's velocity | none | documented |
| C6 | SHOT/COPY | plays the selected sound; on PROGRAM it runs the copy | none | documented |
| C7 | Displays | DATA and SOUND NO, two digits each; 100–127 shown with a dot | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> sel_play: power-on
    sel_play --> sel_program: PROGRAM
    sel_play --> sel_utility: UTILITY
    sel_play --> sel_note: NOTE
    sel_play --> sel_tune: TUNE
    sel_play --> sel_output: OUTPUT
    sel_play --> sel_vca_env: VCA-ENV
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `sel.play` | PLAY: P1 assign mode (1 free, 2 fixed); P2 the sound's individual output 1–8; P3 MIDI monitor (incoming note, and the sound it plays) | (home) | | documented |
| S2 | `sel.program` | PROGRAM: P1 the program number 1–32; P2 the copy destination; P3 a factory program to restore from | PLAY/EDIT SELECT=PROGRAM | | documented; P3's number garbled in the copy read, inferred |
| S3 | `sel.utility` | UTILITY: P1 memory protect (on, off); P2 MIDI channel (0 omni, 1–16); P3 MIDI exclusive: send the programs | PLAY/EDIT SELECT=UTILITY | | documented |
| S4 | `sel.note` | NOTE: the sound's sample (with S-SEL) and its key range; P3 the top key | PLAY/EDIT SELECT=NOTE | | documented |
| S5 | `sel.tune` | TUNE: P1 coarse tune −8 to +7; P2 fine tune | PLAY/EDIT SELECT=TUNE | | documented |
| S6 | `sel.tun-mod` | TUN-MOD: P1 key or velocity; P2 its depth on pitch (15 = one semitone a key); P3 sweep direction, down or up | PLAY/EDIT SELECT=TUN-MOD | | documented |
| S7 | `sel.sw-range` | SW-RANGE: P1 sweep depth; P2 key or velocity; P3 its depth | PLAY/EDIT SELECT=SW-RANGE | | documented |
| S8 | `sel.sw-time` | SW-TIME: P1 sweep time; P2 key or velocity; P3 its depth | PLAY/EDIT SELECT=SW-TIME | | documented |
| S9 | `sel.output` | OUTPUT: P1 the sound's level (0 silent, 127 full); P2 forward or reverse | PLAY/EDIT SELECT=OUTPUT | | documented |
| S10 | `sel.vca-mod` | VCA-MOD: P1 key or velocity; P2 its depth on level; P3 hold time, 4 ms steps | PLAY/EDIT SELECT=VCA-MOD | | documented |
| S11 | `sel.vca-env` | VCA-ENV: P1 decay; P2 key or velocity; P3 its depth | PLAY/EDIT SELECT=VCA-ENV | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `sel.play` | with the switch at PLAY; otherwise the switch's position | none | documented |
| M2 | any | PLAY/EDIT SELECT=PLAY | `sel.play` | | none | documented |
| M3 | any | PLAY/EDIT SELECT=PROGRAM | `sel.program` | | none | documented |
| M4 | any | PLAY/EDIT SELECT=UTILITY | `sel.utility` | | none | documented |
| M5 | any | PLAY/EDIT SELECT=NOTE | `sel.note` | | none | documented |
| M6 | any | PLAY/EDIT SELECT=TUNE | `sel.tune` | | none | documented |
| M7 | any | PLAY/EDIT SELECT=TUN-MOD | `sel.tun-mod` | | none | documented |
| M8 | any | PLAY/EDIT SELECT=SW-RANGE | `sel.sw-range` | | none | documented |
| M9 | any | PLAY/EDIT SELECT=SW-TIME | `sel.sw-time` | | none | documented |
| M10 | any | PLAY/EDIT SELECT=OUTPUT | `sel.output` | | none | documented |
| M11 | any | PLAY/EDIT SELECT=VCA-MOD | `sel.vca-mod` | | none | documented |
| M12 | any | PLAY/EDIT SELECT=VCA-ENV | `sel.vca-env` | | none | documented |
| M13 | any | P-SEL | same | the next parameter, 1 to 3 | none | documented |
| M14 | `sel.program` | SHOT/COPY | same | copies the P1 program over the P2 program (or the factory program in P3 over P1) | none | documented |
| M15 | `sel.utility` | DATA | same | on P3, sends the programs as SysEx | none | documented |
| M16 | `sel.play` | program change | same | selects a program | program change 1–32 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Allow editing | `sel.utility` | P1, DATA to off | documented |
| T2 | Set the MIDI channel | `sel.utility` | P2, DATA | documented |
| T3 | Back up the programs | `sel.utility` | P3, send while recording SysEx | documented |
| T4 | Copy a program | `sel.program` | P1 source, P2 destination, SHOT/COPY | documented |
| T5 | Restore a factory program | `sel.program` | P1 the program, P3 the factory one, SHOT/COPY | documented |
| T6 | Fix a sound to an output | `sel.play` | P1 to 2, then P2 per sound | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M14 | the destination program is overwritten at once, without a prompt | documented |

## Remote navigation

No. Nothing on MIDI presses a control or reads a display; the switch is a physical rotary. Program change is the only
remote selection, and the SysEx is a dump started from the panel.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact parameters of NOTE P1 and P2 (sample number and bottom key, from the manual's chart, are likely) |
| Q2 | Whether OUTPUT and TUNE have a third parameter |
| Q3 | What UTILITY P3 shows while sending, and whether it can also receive |
