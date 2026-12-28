# Boss GT-Pro: menu map

For the system described in the [GT-PRO owner's manual](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf)
(2005; no other version was issued). At the level of modes and screen groups: the Play screen, the effect edit
screens, NAME/FX CHAIN, MASTER, the SYSTEM groups, the tuner, writing and the factory reset. The order of the SYSTEM
and MASTER screens is not given in full, and the parameters inside each screen are not listed (they are all in the
address map, [midi-documented.md](https://wiki.jamtronix.com/gt-pro/midi-documented/index.md#address-map)). Every row is from the manual; nothing was watched on
a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATCH/VALUE dial | patches on the Play screen; values elsewhere | program change through the program change maps | documented |
| C2 | PARAMETER (left, right) | the previous or next parameter; one held while the other is pressed jumps to the main ones | none | documented |
| C3 | Effect buttons: COMP, OD/DS, WAH, EQ, DELAY, CHORUS, REVERB, FX-1, FX-2, PRE LOOP, LOOP 1/2, ASSIGN | open that block's settings | DT1 to the patch's address | documented |
| C4 | PREAMP/SPEAKER On/Off, TYPE VARIATION, CHANNEL, SOLO, SPEAKER, and the TYPE, GAIN, BASS, MIDDLE, TREBLE, PRESENCE, LEVEL knobs | the preamp directly | DT1 | documented |
| C5 | AMP CTL 1, AMP CTL 2 | switch the amp control jacks | DT1 | documented |
| C6 | OUTPUT SELECT | the output type for the connected amplifier or line | DT1 `01 00 00 00` | documented |
| C7 | SYSTEM | the system screens; pressed again, the next group | DT1 to `01 02` and `01 04` | documented |
| C8 | EXIT | back, or cancel | none | documented |
| C9 | WRITE | store the patch | none | documented |
| C10 | SHIFT | the dial in steps of ten; other functions on some buttons | none | documented |
| C11 | TUNER/BYPASS | tuner | none | documented |
| C12 | NAME/FX CHAIN | patch name, or the effect order | DT1 | documented |
| C13 | MASTER | patch level, master BPM and other patch-wide settings | DT1 | documented |
| C14 | INPUT LEVEL, MAIN, SUB, PATCH LEVEL knobs; POWER | levels; power | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> reset: PREAMP/SPEAKER+TYPE VARIATION
    play --> effect: effect button
    effect --> play: EXIT
    play --> system: SYSTEM
    system --> play: EXIT
    play --> master: MASTER
    play --> name: NAME/FX CHAIN
    play --> tuner: TUNER/BYPASS
    play --> output: OUTPUT SELECT
    play --> write: WRITE
    reset --> play: confirm or EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the patch number and name; bank in the seven-segment display | (home) | patch | documented |
| S2 | `effect` | the chosen block's parameters, stepped with PARAMETER | an effect button | that block | documented |
| S3 | `preamp` | the preamp's parameters | PREAMP/SPEAKER On/Off | preamp A and B, speaker | documented |
| S4 | `name` | the patch name | NAME/FX CHAIN | 16 characters | documented |
| S5 | `fx-chain` | the effect order | NAME/FX CHAIN, NAME/FX CHAIN | 14 positions | documented; the second press inferred |
| S6 | `master` | patch level, master BPM and the like, one screen per press | MASTER | | documented |
| S7 | `output` | the output types (JC-120, small, combo, stack, returns, line/phones) | OUTPUT SELECT | output select | documented |
| S8 | `system.sys` | system settings: contrast, input select, levels, patch change mode, preamp mode, patch extent, assign hold, knob mode, pedal and CTL functions, USB settings | SYSTEM | | documented; that it is first inferred |
| S9 | `system.midi` | MIDI settings: channels, omni, device ID, sync clock, PC out, CC outs, map select, the program change map, bulk dump and bulk load | SYSTEM, SYSTEM to page | | documented |
| S10 | `system.fc-200` | FC-200 settings | SYSTEM, SYSTEM to page | | documented |
| S11 | `system.meter` | the level meter | SYSTEM, SYSTEM to page | meter point | documented |
| S12 | `bulk-load` | waiting for a bulk load | SYSTEM, SYSTEM to page, WRITE | | documented (the screen); the key inferred |
| S13 | `tuner` | the tuner | TUNER/BYPASS | tuner pitch and out | documented |
| S14 | `write` | the destination patch | WRITE | | documented |
| S15 | `reset` | the Factory Reset range screen | power-on: PREAMP/SPEAKER+TYPE VARIATION | system, Quick settings, user patches | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | documented |
| M2 | `off` | power-on: PREAMP/SPEAKER+TYPE VARIATION | `reset` | | none | documented |
| M3 | `reset` | EXIT | `play` | cancels | none | documented |
| M4 | `reset` | confirm | `play` | resets the chosen range | none | documented |
| M5 | `play` | an effect button | `effect` | | none | documented |
| M6 | `play` | PREAMP/SPEAKER On/Off | `preamp` | | none | documented |
| M7 | `play` | NAME/FX CHAIN | `name` | | none | documented |
| M8 | `name` | NAME/FX CHAIN | `fx-chain` | | none | inferred |
| M9 | `play` | MASTER | `master` | | none | documented |
| M10 | `play` | OUTPUT SELECT | `output` | | none | documented |
| M11 | `play` | SYSTEM | `system.sys` | | none | documented; first group inferred |
| M12 | `system.*` | SYSTEM | next | the order of the groups after the first is inferred | none | documented (several presses); order inferred |
| M13 | `system.midi` | WRITE | `bulk-load` | on the Bulk Load screen | none | inferred |
| M14 | `play` | TUNER/BYPASS | `tuner` | | none | documented |
| M15 | `play`, `effect`, `preamp` | WRITE | `write` | | none | documented |
| M16 | `write` | WRITE | `play` | stores to the patch shown | none | documented |
| M17 | `effect`, `preamp`, `name`, `fx-chain`, `master`, `output`, `system.*`, `tuner`, `write`, `bulk-load` | EXIT | `play` | | none | documented |
| M18 | any | DT1 to an address | same | sets that value; the screen is unchanged | DT1 | documented (the message); inferred (the screen) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up | `system.midi` | the Bulk Dump screen; or RQ1 for each block | documented |
| T2 | Restore | `bulk-load` | send the dump | documented |
| T3 | Set the MIDI channel and device ID | `system.midi` | PARAMETER to the field, dial | documented |
| T4 | Use the editor | `system.sys` | the USB settings; connect the computer | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `reset` | returns the chosen range to the factory settings, user patches included if chosen | documented |
| K2 | `bulk-load` | the received data replaces the system settings and patches it carries | documented |
| K3 | M16 | overwrites the user patch shown | documented |

## Remote navigation

Partly. No message presses a key or reads the screen, so a script cannot move between screens; but RQ1 and DT1
read and set every parameter in the address map at any time, which does everything the screens do except write a
patch from the panel and the factory reset.

## Open questions

| ID | Question |
|---|---|
| Q1 | The order and full list of SYSTEM groups and MASTER screens |
| Q2 | Whether a second NAME/FX CHAIN press opens the chain (M8) and which key starts the bulk load (M13) |
| Q3 | Whether TUNER/BYPASS held gives bypass, and whether SHIFT combinations reach hidden screens |
