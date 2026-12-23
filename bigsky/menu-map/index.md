# Strymon BigSky: menu map

The panel's display modes and menus, for firmware 1.44 and later (1.44 moved MIDI clock from Globals into the
preset parameters). The rows come from the user manual (Rev D) and Strymon's support pages; the Globals labels
quoted in `code font` were seen on a unit (30 Nov 2026). Complete at the level of pages. How the PARAMS and Globals
menus are left is not documented and has not been watched, so no move leaves them; the test mode exists but its
way in is unknown.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route bigsky STATE` prints a
route.

## Panel

A 6-character display, two push encoders (TYPE, VALUE), six knobs, two assignable PARAM knobs, three footswitches
(A, B, C) with LEDs. A turn is written `TYPE turn`; a push `TYPE push`; a long push `TYPE hold`.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | TYPE turn | choose the reverb machine | CC 19, 0–11 | documented |
| C2 | TYPE push | step the display between bank, name and decay time | none | documented |
| C3 | TYPE hold | save the preset (opens the save page) | none | documented |
| C4 | VALUE turn | step through presets when the bank or name shows; fine-tune decay when the time shows; in menus, choose and change | CC 20, 0–1 (what it does is not documented) | documented |
| C5 | VALUE push | open the PARAMS menu; in a menu, select or confirm; on the save page, cancel | none | documented |
| C6 | VALUE hold | open the Globals menu; held while turning PARAM 1 or 2, assign the selected parameter to that knob | none | documented |
| C7 | DECAY, PRE-DELAY, MIX, TONE, MOD | the preset's main controls (PRE-DELAY is feedback on Magneto and Nonlinear) | CC 17, 18, 15, 3, 14 | documented |
| C8 | PARAM 1, PARAM 2 | each controls one assigned parameter of the current machine | CC 9, 16 | documented |
| C9 | A, B, C | engage or bypass that preset of the current bank; held, Infinite Sustain or Freeze while held | CC 80, 82, 81; CC 97 for the hold | documented |
| C10 | A+B, B+C | previous bank, next bank | none | documented |
| C11 | EXP jack | expression pedal, tap or MultiSwitch, per the Globals EXP mode | CC 100 (pedal), CC 93 (tap) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    off --> reinit: A and C held
    reinit --> play
    play --> params: VALUE push
    play --> globals: VALUE hold
    play --> save: TYPE hold
    params --> save: TYPE hold
    save --> play: TYPE push or A, B, C
    play --> bootloader: SysEx only
    bootloader --> play: SysEx only
```

## States

### Play

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.bank` | the bank number (`BANKnn` when the Globals preset-name display is off), with the active preset's LED lit: green active, amber edited, off bypassed | (home) | every knob; the machine (TYPE turn); the preset (VALUE turn, footswitches) | documented; measured 30 Nov 2026 (`BANKnn`) |
| S2 | `play.name` | the preset's name (6 characters, or scrolled, per the Globals setting) | TYPE push | as `play.bank` | documented |
| S3 | `play.time` | the decay time | TYPE push x2 | as `play.bank`; VALUE turn fine-tunes the decay | documented |

### Preset parameters (PARAMS)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S4 | `params.list` | the name of a parameter | VALUE push | which parameter (VALUE turn): the machine's own (for example `DIFUSN` on Cloud), then Boost, Persist, Hold (`INFNTE` / `FREEZE`), Name, Expression on/off, `EP SET`, `MIDI CL` (1.44 on); the order is not documented. VALUE hold + PARAM 1/2 assigns the shown parameter to that knob | documented |
| S5 | `params.edit` | the value | VALUE push, VALUE push | the value (VALUE turn) | documented |
| S6 | `params.name` | the name, one character selected | VALUE push, VALUE push | the character (TYPE turn picks it, VALUE turn changes it); 16 characters | documented |
| S7 | `params.ep-heel` | `HEEL` | VALUE push, VALUE push | the knob positions for the pedal's heel | documented |
| S8 | `params.ep-toe` | `TOE` | VALUE push, VALUE push, VALUE turn | the knob positions for the pedal's toe | documented |

### Globals

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S9 | `globals.list` | the name of a global | VALUE hold | which global (VALUE turn): bypass mode, MIDI channel, MIDI CCs (`MIDICT`), MIDI patch change (`MIDIPA`), MIDI through, bank scroll limit, EXP mode, dry signal, spillover, preset names (`NAMES`), preset dump, and last `MIDIST` (not in the manual) | documented; measured 30 Nov 2026 (the quoted labels) |
| S10 | `globals.edit` | the value | VALUE hold, VALUE push | the value (VALUE turn): TRUE or BUFFERED bypass; CH 1–16; ON/OFF; THRU/MERGE/OFF; BNK 1–99; PEDAL/TAP/BANK/PRESET; NORMAL/KILL; OFF/ON; OFF/ON/SCROLL; preset dump EXIT, ALL or one preset 0A–99C (sends at once) | documented; inferred (that a push opens the value, as in PARAMS) |

### Saving, power-on and service

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S11 | `save` | the save page, at the current location | TYPE hold | the destination bank (VALUE turn) | documented |
| S12 | `reinit` | `REINIT` | power-on: A+C | nothing: the 300 presets are replaced by the factory set | documented |
| S13 | `bootloader` | not documented (Strymon's update instructions picture a loading message without giving its text) | remote: private reset then enable recovery | nothing: the boot loader takes SysEx only | code |
| S14 | `test-mode` | not documented | unknown | a level test (1.15 release notes); the rest unknown | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play.bank` | the last active bank | none | documented |
| M2 | `off` | power-on: A+C | `reinit` | keep holding 5 s after start-up | none | documented |
| M3 | `reinit` | wait | `play.bank` | | none | inferred |
| M4 | `off` | power-on: TYPE | `play.bank` | every global back to its default | none | documented ([Strymon FAQ](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/)) |
| M5 | `play.*` | TYPE push | next, wraps | | none | documented |
| M6 | `play.*` | VALUE turn | same | another preset (bank or name shown); finer decay (time shown) | program change; CC 0 for the MIDI bank | documented |
| M7 | `play.*` | A | same | engage or bypass preset A of the bank (B and C likewise) | CC 80 (B 82, C 81) | documented |
| M8 | `play.*` | A+B | same | previous bank (B+C: next bank) | none | documented |
| M9 | `play.*` | TYPE turn | same | another machine | CC 19 | documented |
| M10 | `play.*` | VALUE push | `params.list` | | none | documented |
| M11 | `params.list` | VALUE push | `params.edit` | a value parameter is shown | none | documented |
| M12 | `params.edit` | VALUE push | `params.list` | | none | inferred |
| M13 | `params.list` | VALUE push | `params.name` | Name is shown | none | documented |
| M14 | `params.name` | VALUE push | `params.list` | then TYPE hold to keep the name | none | documented |
| M15 | `params.list` | VALUE push | `params.ep-heel` | `EP SET` is shown | none | documented |
| M16 | `params.ep-heel` | VALUE turn | `params.ep-toe` | turned right | none | documented |
| M17 | `params.list` | VALUE+PARAM 1 | same | the shown parameter goes on PARAM 1 (PARAM 2 likewise) | none | documented |
| M18 | `play.*`, `params.*` | TYPE hold | `save` | | none | documented |
| M19 | `save` | TYPE push | `play.bank` | saved to the location shown | none | documented |
| M20 | `save` | A | `play.bank` | saved to slot A of the chosen bank (B, C likewise) | none | documented |
| M21 | `save` | VALUE push | back | cancelled | none | documented |
| M22 | `play.*` | VALUE hold | `globals.list` | | none | documented |
| M23 | `globals.list` | VALUE push | `globals.edit` | | none | inferred |
| M24 | `globals.edit` | VALUE push | `globals.list` | | none | inferred |
| M25 | `play.*` | remote: private reset then enable recovery | `bootloader` | enable recovery within ~300 ms of the reset | `F0 00 01 55 12 03 1B F7`, then `F0 00 01 55 42 11 F7` repeated | code |
| M26 | `bootloader` | remote: leave boot code | `play.bank` | | `F0 00 01 55 42 01 F7` | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Save an edited preset where it is | `save` | TYPE push | documented |
| T2 | Save to another slot | `save` | VALUE turn to the bank, then A, B or C | documented |
| T3 | Set the MIDI channel | `globals.edit` | on the MIDI channel item, VALUE turn | documented |
| T4 | Use it on an effects send (wet only) | `globals.edit` | dry signal KILL; MIX becomes the effect level | documented |
| T5 | Back up every preset over MIDI | `globals.edit` | preset dump ALL, with a SysEx recorder on MIDI OUT | documented |
| T6 | Put a parameter on a knob | `params.list` | show it, hold VALUE and turn PARAM 1 or 2 | documented |
| T7 | Set an expression pedal's sweep | `params.ep-heel` | set knobs, VALUE turn right, set knobs for the toe | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `reinit` | all user presets are replaced by the factory set | documented |
| K2 | M4 | all Globals return to their defaults (MIDI channel included) | documented |
| K3 | `save`, M19, M20 | overwrites the preset in the destination slot | documented |
| K4 | `bootloader` | a firmware update in progress; interrupted, the pedal is left to the boot loader's recovery | code; inferred (the consequence) |

## Remote navigation

Partly. No screen read and no key press are known, so a script can't move between menu pages or see where the unit
is. It doesn't need to for most things: program change and CC 0 choose any preset, CCs set every knob, machine and
machine parameter and the footswitches, and SysEx reads and writes whole presets (see
[midi-undocumented.md](https://wiki.jamtronix.com/bigsky/midi-undocumented/index.md)). Globals have no remote control except by the private commands,
whose data is not known.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `bootloader` | the application isn't running: no CC, program change or preset SysEx is answered | yes (M25) | `F0 00 01 55 42 01 F7` (M26); a power cycle presumably also restarts the active bank | code; inferred (the power cycle) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the PARAMS and Globals menus are left (a TYPE push, a timeout, VALUE hold?) |
| Q2 | The display labels of the Globals items not yet recorded, and the order of the PARAMS list |
| Q3 | How the test mode is entered, and its pages |
| Q4 | What CC 20 (VALUE encoder, 0–1) does |
| Q5 | What the display shows in the boot loader |
