# Lexicon LXP-15 and LXP-15 II: menu map

For the software described in the [LXP-15 II manual](http://www.midimanuals.com/manuals/lexicon/lxp-15ii/owners_manual_english/lxp-15-ii_owners_original.pdf)
(the LXP-15's pages are the same, without the MIDI map). Pages: the 16 positions of the PAGE knob and the diagnostics;
inside a page the five soft buttons pick which parameter ADJUST changes, and VIEW shows a second screen on the
parameter pages. Every row is from the manuals. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PAGE | 16 positions: Reverb, Pitch/EQ, Dly, Setup, Store, Name, Global, MIDI, Level, Mod, Alg, Patch 1–4, Sys | none | documented |
| C2 | Soft buttons 1–5 | assign the parameter shown above to ADJUST; in Setup, Load | none | documented |
| C3 | ADJUST | change the value, or pick a preset or register | small or big parameter adjust (SysEx types 2 and 5) | documented |
| C4 | VIEW | a page's other screen; held at power-on, diagnostics | none | documented |
| C5 | INPUT, OUTPUT | analogue levels | none | documented |
| C6 | POWER | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> page: power-on
    off --> diag: power-on VIEW
    diag --> page: Go To System
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `page.reverb` | reverb parameters of the loaded setup | PAGE=Reverb | values with soft buttons and ADJUST | documented |
| S2 | `page.pitch-eq` | pitch and EQ parameters | PAGE=Pitch/EQ | values with soft buttons and ADJUST | documented |
| S3 | `page.dly` | delay parameters | PAGE=Dly | values with soft buttons and ADJUST | documented |
| S4 | `page.setup` | Preset # or Register #, with Load in the scan modes | (home) | preset or register; scan modes | documented |
| S5 | `page.store` | the register to store to | PAGE=Store |  | documented |
| S6 | `page.name` | the setup's name | PAGE=Name | values with soft buttons and ADJUST | documented |
| S7 | `page.global` | global patches | PAGE=Global |  | documented |
| S8 | `page.midi` | SysEx Param, Transmit Registr and dump choices | PAGE=MIDI | dumps | documented |
| S9 | `page.level` | levels | PAGE=Level | values with soft buttons and ADJUST | documented |
| S10 | `page.mod` | modulation parameters | PAGE=Mod | values with soft buttons and ADJUST | documented |
| S11 | `page.alg` | the algorithm | PAGE=Alg | algorithm | documented |
| S12 | `page.patch1` | general-purpose patch 1 | PAGE=Patch 1 | values with soft buttons and ADJUST | documented |
| S13 | `page.patch2` | patch 2 | PAGE=Patch 2 | values with soft buttons and ADJUST | documented |
| S14 | `page.patch3` | patch 3 | PAGE=Patch 3 | values with soft buttons and ADJUST | documented |
| S15 | `page.patch4` | patch 4 | PAGE=Patch 4 | values with soft buttons and ADJUST | documented |
| S16 | `page.sys` | system parameters: MIDI channel, program map (II) and the rest | PAGE=Sys | channel, program change, map | documented |
| S17 | `diag.menu` | LXP-15 II Diagnostics, turn ADJUST to select a test | power-on: VIEW | | documented |
| S18 | `diag.clear` | Clear ALL RAM, (inits registers), press VIEW to start | power-on: VIEW, ADJUST to Clear All RAM | | documented |
| S19 | `diag.confirm` | Are you sure?, with arrows over the outer soft buttons | power-on: VIEW, ADJUST to Clear All RAM, VIEW | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `page.setup` | the last setup returns; the page follows the PAGE knob, here at Setup | none | documented |
| M2 | `page.*` | PAGE=Reverb | `page.reverb` | | none | documented |
| M3 | `page.*` | PAGE=Pitch/EQ | `page.pitch-eq` | | none | documented |
| M4 | `page.*` | PAGE=Dly | `page.dly` | | none | documented |
| M5 | `page.*` | PAGE=Setup | `page.setup` | | none | documented |
| M6 | `page.*` | PAGE=Store | `page.store` | | none | documented |
| M7 | `page.*` | PAGE=Name | `page.name` | | none | documented |
| M8 | `page.*` | PAGE=Global | `page.global` | | none | documented |
| M9 | `page.*` | PAGE=MIDI | `page.midi` | | none | documented |
| M10 | `page.*` | PAGE=Level | `page.level` | | none | documented |
| M11 | `page.*` | PAGE=Mod | `page.mod` | | none | documented |
| M12 | `page.*` | PAGE=Alg | `page.alg` | | none | documented |
| M13 | `page.*` | PAGE=Patch 1 | `page.patch1` | | none | documented |
| M14 | `page.*` | PAGE=Patch 2 | `page.patch2` | | none | documented |
| M15 | `page.*` | PAGE=Patch 3 | `page.patch3` | | none | documented |
| M16 | `page.*` | PAGE=Patch 4 | `page.patch4` | | none | documented |
| M17 | `page.*` | PAGE=Sys | `page.sys` | | none | documented |
| M18 | `off` | power-on: VIEW | `diag.menu` | | none | documented |
| M19 | `diag.menu` | ADJUST to Clear All RAM | `diag.clear` | | none | documented |
| M20 | `diag.clear` | VIEW | `diag.confirm` | | none | documented |
| M21 | `diag.confirm` | soft button 1+soft button 5 | `diag.clear` | about 5 s; passed or Failed | none | documented |
| M22 | `diag.menu` | ADJUST to Go To System then VIEW | `page.setup` | leaves diagnostics; the page follows the knob | none | documented (the item); inferred (where it lands) |
| M23 | `page.store` | soft button under Store | same | stores the edit buffer to the chosen register | event request 70 | documented |
| M24 | `page.setup` | ADJUST | same | picks a preset or register; loads at once, or with Load in the scan modes | program change; event request 71 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every register | `page.midi` | choose the all-registers dump and Send; or send data request 64 | documented |
| T2 | Restore the factory registers | `diag.confirm` | the outer soft buttons together, then power off and on | documented |
| T3 | Set the MIDI channel | `page.sys` | the channel parameter | documented |
| T4 | Patch a pedal to a parameter | `page.patch1` | source, destination, scale, offset | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M21 | replaces every user register with the factory copy | documented |
| K2 | `diag.menu` | the other tests are for Lexicon service; some (ADC test) are factory only | documented |

## Remote navigation

Partly. SysEx can set any parameter by number, store and recall registers, and read the active setup back, so a
script can do most of what the panel does without moving between pages. It cannot turn PAGE, press a soft button or
read the display; slaving a second unit relays edits and loads. The diagnostics are reached only at power-on.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `diag.menu` | entered only with VIEW held at power-on | no | power off and on, or Go To System | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the PAGE knob's position at power-on decides the first page, as assumed |
| Q2 | The Sys page's full parameter list on each model |
