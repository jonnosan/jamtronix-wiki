# Roland MKS-70: menu map

For Roland's software of the [owner's manual](https://cdn.roland.com/assets/media/pdf/MKS-70_OM.pdf) (MIDI
implementation version 1.00, September 1986): play mode and its shifted functions, master tune, the three edit modes
and the write prompts. Parameters are chosen by number, so each edit mode is one state here. From the manual (read by
OCR of the scan) and the button names in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp);
nothing was watched on a unit. Vecoven's firmware adds menus that are not mapped.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATCH, TONE, MIDI (edit buttons) | enter that edit mode; the same button again returns to play | none | documented |
| C2 | PARAM, VALUE | in edit, the alpha dial chooses the parameter or changes its value; in play, PARAM steps the display (channels, tone names, key mode) | none | documented |
| C3 | Alpha dial | values | IPR | documented |
| C4 | Patch memory/number buttons A–H, 1–8 (also 0–9) | patches A1–H8; parameter numbers in edit; tone numbers with SHIFT | program change | documented |
| C5 | <, > (Back, Forward) | choose tone A or B | none | documented |
| C6 | SHIFT | patch buttons A–F choose the key mode, or 0–9 a tone number | none | documented |
| C7 | CHASE | chase play on or off | none | documented |
| C8 | TUNE (M. Tune) | master tune, A = 437–446 Hz | none | documented |
| C9 | WRITE, ENTER | write prompts; ENTER confirms | none | documented |
| C10 | Cartridge button | internal or cartridge | none | documented |
| C11 | Protect switch | memory protect | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> keymode: SHIFT
    play --> tune: TUNE
    play --> edit: PATCH, TONE or MIDI
    edit --> play: the same button
    play --> write: WRITE
    edit --> write: WRITE
    write --> play: ENTER
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | memory area, patch number and name, tone A and B numbers | (home) | patch | documented |
| S2 | `keymode` | the SHIFT light; then the key mode chosen | SHIFT | key mode, a tone number | documented |
| S3 | `tune` | MASTER TUNE and the pitch | TUNE | master tune | documented |
| S4 | `edit.patch` | a patch factor's number, name and value | PATCH | factors 1–54 | documented |
| S5 | `edit.tone` | a tone parameter's number, name and value | TONE | tone parameters | documented |
| S6 | `edit.midi` | a MIDI function's number, name and value | MIDI | MIDI functions | documented |
| S7 | `write.patch` | WRITE PATCH TO … OK? | PATCH, WRITE | destination | documented |
| S8 | `write.tone` | WRITE TONE … | TONE, WRITE | tone number 1–50 | documented |
| S9 | `write.midi` | WRITE MIDI; the dial reaches MIDI BULK DUMP | MIDI, WRITE | | documented |
| S10 | `write.tune` | WRITE TUNE | TUNE, WRITE | | documented |
| S11 | `bootloader` | BOOTLOADER READY (Vecoven flash module only) | power-on: B | | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | after a muted start message | none | documented |
| M2 | `off` | power-on: B | `bootloader` | Vecoven flash module | none | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| M3 | `bootloader` | A | `play` | if the application is valid | none | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |
| M4 | `play` | SHIFT | `keymode` | | none | documented |
| M5 | `keymode` | SHIFT | `play` | | none | documented |
| M6 | `play` | TUNE | `tune` | | none | documented |
| M7 | `tune` | WRITE | `write.tune` | | none | documented |
| M8 | `play` | PATCH | `edit.patch` | | none | documented |
| M9 | `play` | TONE | `edit.tone` | | none | documented |
| M10 | `play` | MIDI | `edit.midi` | | none | documented |
| M11 | `edit.patch` | PATCH | `play` | | none | documented |
| M12 | `edit.tone` | TONE | `play` | | none | documented |
| M13 | `edit.midi` | MIDI | `play` | | none | documented |
| M14 | `edit.patch` | WRITE | `write.patch` | | none | documented |
| M15 | `edit.tone` | WRITE | `write.tone` | | none | documented |
| M16 | `edit.midi` | WRITE | `write.midi` | | none | documented |
| M17 | `write.*` | ENTER | `play` | writes, shows WRITTEN, returns | none | documented |
| M18 | `tune` | TUNE | `play` | | none | inferred |
| M19 | `play` | CHASE | `same` | chase play on or off | none | documented |
| M20 | `play` | A–H, 1–8 | `same` | another patch | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up to a computer | `write.midi` | the dial to MIDI BULK DUMP, ENTER | documented |
| T2 | Set the MIDI channels | `edit.midi` | 21 and 31, the dial | documented |
| T3 | Enable SysEx | `edit.midi` | 14, ON | documented |
| T4 | Update Vecoven firmware | `bootloader` | send the SysEx file | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M17 | overwrites the patch, tone or settings at the destination | documented |
| K2 | `bootloader` | a sent file replaces the application | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |

## Remote navigation

No key can be pressed by MIDI and Roland's program sends no display. With the experimental
[houtson/mks-70_control](https://github.com/houtson/mks-70_control) patch of Vecoven 3.24 the screen is sent as SysEx,
but keys still can't be pressed.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether TUNE again or another key leaves master tune |
| Q2 | The Vecoven menus: arpeggiator (SHIFT then CHASE on the MKS-70), test modes, display options |
