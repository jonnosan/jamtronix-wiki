# Kawai XD-5: menu map

For the software in Kawai's [owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN) (chart version 1.0,
August 1990). Pages: the two play modes, the three edit modes at the level of their parameter groups, and the SYSTEM
and WRITE pages. Every row is from the manual. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | KIT, SINGLE | play mode; pressed again, switches internal and card memory | program change 64–95, 0–63; SysEx `30` for internal or card | documented |
| C2 | A, B, C, D | single banks; in KIT EDIT, parameter groups | program change | documented |
| C3 | 1–16 | patch numbers; in SINGLE EDIT, parameter groups, source select and source mute | program change | documented |
| C4 | EDIT | enter edit mode for the current patch | none | documented |
| C5 | OUTPUT | edit output patches | none | documented |
| C6 | SYSTEM | the TRS, RCV and SYS groups | none | documented |
| C7 | WRITE | write, data dump, protects, save and load, card format, pressed repeatedly | none | documented |
| C8 | PREV | back to the previous parameter (pressing a group key only moves forward) | none | documented |
| C9 | COMPARE | the value before editing, and its sound | none | documented |
| C10 | +YES, −NO | step a value; confirm or cancel | none | documented |
| C11 | PLAY | sounds C3 (single) or the edited key (kit) | none | documented |
| C12 | VALUE, VOLUME sliders | large value changes; output level | CC 7 for volume | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> kit: power-on
    kit --> single: SINGLE
    single --> kit: KIT
    kit --> kitedit: EDIT
    single --> singleedit: EDIT
    kit --> output: OUTPUT
    kit --> system: SYSTEM
    kit --> write: WRITE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `kit` | kit number (I or E) and name | (home) | kit 1–16 | documented |
| S2 | `single` | bank, number (I or E) and name | SINGLE | single A-1 to D-16 | documented |
| S3 | `kitedit.edit` | EDIT group: volume, output patch, name | EDIT | | documented |
| S4 | `kitedit.key` | EDIT KEY, copy | EDIT, B | the key A-1 to C7 (or play it) | documented; group key letters inferred from the order |
| S5 | `kitedit.single` | the single for the key | EDIT, C | | documented; key inferred |
| S6 | `kitedit.pitch` | pitch, tune | EDIT, D | | documented; key inferred |
| S7 | `kitedit.level` | level, submix | EDIT, D, D | | inferred |
| S8 | `singleedit.edit` | volume, output patch, submix, name | SINGLE, EDIT | | documented |
| S9 | `singleedit.groups` | COMMON, AUTO BEND, S-COMMON, DCO, DCA, DCA MOD, DCF, DCF MOD: nine screens over four sources | SINGLE, EDIT, 1–16 | | documented; grouped here |
| S10 | `output` | submix, pan or individual output | OUTPUT | | documented |
| S11 | `system.trs` | TRS CH, TRS PGM | SYSTEM | | documented |
| S12 | `system.rcv` | RCV CH, OMNI, RCV PGM, RCV VOL, RCV VEL, RCV EXCL | SYSTEM, +YES | | documented |
| S13 | `system.sys` | TUNE, GATE MODE, GATE TIME | SYSTEM, +YES, +YES | | documented |
| S14 | `write.write` | WRITE the edited patch | WRITE | | documented |
| S15 | `write.dump` | MIDI DATA DUMP: select, then execute | WRITE, WRITE | | documented |
| S16 | `write.int-protect` | INTERNAL PROTECT | WRITE x3 | on, off | documented; the order inferred |
| S17 | `write.card-protect` | CARD PROTECT | WRITE x4 | on, off | documented; the order inferred |
| S18 | `write.save` | SAVE to card | WRITE x5 | | documented; the order inferred |
| S19 | `write.load` | LOAD from card | WRITE x6 | | documented; the order inferred |
| S20 | `write.format` | CARD FORMAT | WRITE x7 | | documented; the order inferred |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `kit` | after a start screen | none | documented |
| M2 | `off` | power-on: SYSTEM+PREV | `kit` | reset | none | documented ([Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); the state after it inferred |
| M3 | `kit`, `single` | SINGLE | `single` | pressed again: internal or card | program change 0–63 | documented |
| M4 | `kit`, `single` | KIT | `kit` | pressed again: internal or card | program change 64–95 | documented |
| M5 | `kit` | EDIT | `kitedit.edit` | | none | documented |
| M6 | `kitedit.*` | B | `kitedit.key` | | none | inferred |
| M7 | `kitedit.*` | C | `kitedit.single` | | none | inferred |
| M8 | `kitedit.*` | D | `kitedit.pitch` | | none | inferred |
| M9 | `kitedit.pitch` | D | `kitedit.level` | | none | inferred |
| M10 | `single` | EDIT | `singleedit.edit` | | none | documented |
| M11 | `singleedit.edit` | 1–16 | `singleedit.groups` | each key a group, pressed again for its next screen | none | documented; grouped |
| M12 | `kit`, `single` | OUTPUT | `output` | | none | documented |
| M13 | `kit`, `single` | SYSTEM | `system.trs` | | none | documented |
| M14 | `system.*` | +YES | next | or the VALUE slider | none | documented |
| M15 | `kit`, `single`, `kitedit.*`, `singleedit.*`, `output` | WRITE | `write.write` | | none | documented |
| M16 | `write.*` | WRITE | next | | none | documented; the order inferred |
| M17 | `write.write`, `write.save`, `write.load`, `write.format`, `write.dump` | +YES, +YES | same | asks SURE?, then runs | none | documented |
| M18 | `kitedit.*`, `singleedit.*`, `output`, `system.*`, `write.*` | KIT | `kit` | edits not written are kept only until another patch is chosen | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `write.dump` | select everything, +YES, +YES | documented |
| T2 | Save to a card | `write.save` | +YES, +YES; set CARD PROTECT on | documented |
| T3 | Allow writes | `write.int-protect` | −NO to turn it off | documented |
| T4 | Turn off SysEx reception | `system.rcv` | RCV EXCL off | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `write.load` | LOAD replaces every internal patch with the card's | documented |
| K2 | `write.format` | FORMAT erases the card, whatever its protect setting | documented |
| K3 | `write.save` | SAVE replaces everything on the card | documented |
| K4 | M2 | SYSTEM+PREV at power-on resets the unit; what is erased is not stated | documented |

## Remote navigation

No. MIDI selects patches (program change, with SysEx `30` choosing internal or card) and moves data by dump; nothing
documented presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | The real order of the WRITE pages and the KIT EDIT group keys |
| Q2 | Whether a received dump obeys INTERNAL PROTECT |
