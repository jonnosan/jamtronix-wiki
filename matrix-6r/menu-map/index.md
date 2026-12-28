# Oberheim Matrix-6R: menu map

For the 1.0x software of the Matrix-6 owner's manual (first edition, August 1985), with the MASTER pages that 2.13 adds
from the Revision 2.13 addendum (both on [polynominal](https://www.polynominal.com/oberheim-matrix-6/)); the 6R has the
same editing panel ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), reported).
Complete at the level of the three modes, their pages and the four column modes of each; parameters are listed by
number on the panel and summarised here. Nothing was watched on a unit. The four grey buttons under the display have no
printed names; the service manual calls them A to D, left to right.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATCHES | loops PATCH SELECT, PATCH EDIT, MATRIX MOD | none | documented |
| C2 | SPLITS | toggles SPLIT SELECT and SPLIT EDIT | none | documented |
| C3 | MASTER | MASTER EDIT | none | documented |
| C4 | A, B, C, D | the column mode of the page (see the states) | none | documented |
| C5 | 0–9 | two-digit numbers (three for some values) | none | documented |
| C6 | <, > | one up or down; held, repeats | none | documented |
| C7 | <<, >> | five down or up; also NO and YES; < with << or > with >> moves ten | none | documented |
| C8 | +/- | flips the sign of a signed value | none | documented |
| C9 | STORE | held with two digits, stores or copies a patch or split; a tap cuts sustaining notes or clears digits | none | documented |
| C10 | REMOTE connector | any panel key, from outside | 32-bit serial, see [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#B1) | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |

## Overview

```mermaid
stateDiagram-v2
    off --> patchsel: power-on
    patchsel --> patchedit: PATCHES
    patchedit --> matrix: PATCHES
    matrix --> patchsel: PATCHES
    patchsel --> splitsel: SPLITS
    splitsel --> splitedit: SPLITS
    splitedit --> splitsel: SPLITS
    patchsel --> master: MASTER
    master --> patchsel: PATCHES
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `patchsel.number` | the patch number 00–99 and name | (home) | patch | documented; home inferred |
| S2 | `patchsel.name` | the name, one character flashing; B again moves on | B | name, 8 characters | documented |
| S3 | `patchsel.compare` | the stored version of an edited patch | C | | documented |
| S4 | `patchsel.protect` | the LED of D: per-patch protect | D | protect on or off | documented |
| S5 | `patchedit.parameter` | parameter 00–98 and its value | PATCHES, A | which parameter | documented |
| S6 | `patchedit.quick` | the keypad sets values, the arrows choose parameters | PATCHES, B | | documented |
| S7 | `patchedit.value` | the value | PATCHES, C | value | documented |
| S8 | `patchedit.compare` | the stored value, the number flashing | PATCHES, D | | documented; column inferred |
| S9 | `matrix.number` | modulation bus 0–9 | PATCHES x2, A | which bus | documented |
| S10 | `matrix.source` | the bus's source | PATCHES x2, B | source | documented |
| S11 | `matrix.amount` | the bus's amount | PATCHES x2, C | amount | documented |
| S12 | `matrix.destination` | the bus's destination | PATCHES x2, D | destination | documented |
| S13 | `splitsel.number` | split 00–49 with its two patch numbers | SPLITS, A | split | documented |
| S14 | `splitsel.name` | the split's name, 6 characters | SPLITS, B | name | documented |
| S15 | `splitsel.lower` | the lower patch number | SPLITS, C | lower patch | documented |
| S16 | `splitsel.upper` | the upper patch number | SPLITS, D | upper patch | documented |
| S17 | `splitedit.parameter` | split parameter 0–7 | SPLITS x2, A | which parameter | documented |
| S18 | `splitedit.quick` | as in PATCH EDIT | SPLITS x2, B | | documented |
| S19 | `splitedit.compare` | the stored split value | SPLITS x2, C | | documented |
| S20 | `splitedit.value` | the value | SPLITS x2, D | value | documented |
| S21 | `master.parameter` | master parameter 00–56: MIDI 00–11, cassette 20–23, vibrato 30–36, keyboard 40–44, misc 50–57 | MASTER, A | which parameter | documented |
| S22 | `master.tune` | `TUNING...` for two to three seconds | MASTER, B | | documented |
| S23 | `master.value` | the value, or `READY?` for an action | MASTER, C | value | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `patchsel.number` | | none | inferred |
| M2 | `off` | power-on: STORE | `patchsel.number` | reset and initialise; patch 00 shown | none | documented |
| M3 | `patchsel.*` | PATCHES | `patchedit.*` | | none | documented |
| M4 | `patchedit.*` | PATCHES | `matrix.*` | | none | documented |
| M5 | `matrix.*`, `splitsel.*`, `splitedit.*`, `master.*` | PATCHES | `patchsel.*` | from SPLITS or MASTER, landing page inferred | none | documented; inferred |
| M6 | `patchsel.*`, `patchedit.*`, `matrix.*`, `splitedit.*`, `master.*` | SPLITS | `splitsel.*` | | none | documented; landing page inferred |
| M7 | `splitsel.*` | SPLITS | `splitedit.*` | | none | documented |
| M8 | any | MASTER | `master.*` | | none | documented |
| M9 | `patchsel.*` | A | `patchsel.number` | | none | documented |
| M10 | `patchsel.*` | B | `patchsel.name` | again: next character | none | documented |
| M11 | `patchsel.*` | C | `patchsel.compare` | again: the edit back | none | documented |
| M12 | `patchsel.*` | D | `patchsel.protect` | toggles protect | none | documented |
| M13 | `patchedit.*` | A | `patchedit.parameter` | | none | documented |
| M14 | `patchedit.*` | B | `patchedit.quick` | | none | documented |
| M15 | `patchedit.*` | C | `patchedit.value` | | none | documented |
| M16 | `patchedit.*` | D | `patchedit.compare` | | none | documented; column inferred |
| M17 | `matrix.*` | A | `matrix.number` | | none | documented |
| M18 | `matrix.*` | B | `matrix.source` | | none | documented |
| M19 | `matrix.*` | C | `matrix.amount` | | none | documented |
| M20 | `matrix.*` | D | `matrix.destination` | | none | documented |
| M21 | `splitsel.*` | A | `splitsel.number` | | none | documented |
| M22 | `splitsel.*` | B | `splitsel.name` | | none | documented |
| M23 | `splitsel.*` | C | `splitsel.lower` | | none | documented |
| M24 | `splitsel.*` | D | `splitsel.upper` | | none | documented |
| M25 | `splitedit.*` | A | `splitedit.parameter` | | none | documented |
| M26 | `splitedit.*` | B | `splitedit.quick` | | none | documented |
| M27 | `splitedit.*` | C | `splitedit.compare` | | none | documented |
| M28 | `splitedit.*` | D | `splitedit.value` | | none | documented |
| M29 | `master.*` | A | `master.parameter` | | none | documented |
| M30 | `master.*` | B | `master.tune` | AutoTune runs, then back | none | documented |
| M31 | `master.*` | C | `master.value` | | none | documented |
| M32 | `master.value` | >> | `same` | YES: runs a READY? action (send, store to tape, load, initialise, calibrate) | none | documented |
| M33 | `patchsel.number` | STORE+0–9 x2 | `same` | stores or copies to that number | none | documented |
| M34 | any | `F0 10 06 05 F7` | `patchedit.quick` | 2.13; taken once per one-shot flag (code) | the same SysEx | reported ([CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)); code (gate) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up by SysEx | `master.parameter` | 11, C, >> | documented |
| T2 | Calibrate | `master.parameter` | 52, C, >> | documented |
| T3 | Read the version | `master.parameter` | 54 | documented |
| T4 | Start a patch from scratch | `master.parameter` | 51, C, >> | documented |
| T5 | Let a computer edit | `patchedit.quick` | or send opcode 05 | reported ([CMU](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | resets and initialises | documented |
| K2 | M32 | master 22 LOAD ALL replaces all memory; 51 replaces the edit buffer | documented |
| K3 | M33 | overwrites the patch at that number | documented |
| K4 | `master.parameter` | parameter 52 with D, C, B held enters DAC calibration; C, B the HFO calibration; both expect a technician, MASTER leaves | documented |

## Remote navigation

Over MIDI, opcode 05 changes the panel's state (into PATCH EDIT QUICK), and the undocumented `F0 10 02 0D 01` or
`02` steps the operating-mode state machine one way or the other, to a panel state not known ([U3](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U3)); Tune Request (F6)
runs the autotune. By the 2.13 code, no message reads the display or presses a key (code). The REMOTE connector can
press any key, but no display data comes back; a script driving it must keep track of the state itself
([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm), reported).

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `master.value` on 22 LOAD ALL | waits for a tape signal that never comes | through REMOTE, yes | MASTER, or a power cycle | inferred |
| R2 | any state, SysEx opcode 07 | the program jumps into the middle of the voice-update routine ([U4](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U4)) | yes, by one message | not known | code (landing); inferred (effect) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which page each mode button returns to, the first or the last used |
| Q2 | Whether PATCH EDIT's fourth column is COMPARE or another mode |
| Q3 | What 2.13 changed on the panel besides the MIDI pages and SQUICK |
| Q4 | Which state `F0 10 02 0D 01` and `02` leave the panel in |
| Q5 | Which panel state the power-on diagnostic path ([K3](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#K3)) shows |
