# Oberheim Matrix-1000: menu map

For the software of the second-edition owner's manual (July 1988; its examples name 1.10), all six modes and every
Extended Function, from the [owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf).
Key names as printed. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Select | steps through the six modes; the mode LEDs show which | none | documented |
| C2 | Bank Lock | in Patch, Bank Lock on and off; held with a digit, changes bank; in any other mode, back to Patch; also mutes at once | bank by `F0 10 06 0A bb F7`, unlock by `0C` | documented |
| C3 | ENTER | stores (Patch Copy), toggles a function, starts dumps, tests and calibration | none | documented |
| C4 | +, − | value up and down, repeating when held; on and off in Extended Functions | none | documented |
| C5 | 0–9 | type values; in Extended Functions they pick the function | none | documented |
| C6 | Volume | output level | CC 7 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> patch: power-on
    patch --> channel: Select
    channel --> finetune: Select
    finetune --> units: Select
    units --> dump: Select
    dump --> ext: Select
    ext --> patch: Select
    ext --> test: 7, ENTER
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `patch` | the patch number 000–999; a dot after the first digit with Bank Lock on | (home) | patch, bank | documented |
| S2 | `channel` | 1–16, `on` (omni) or G1–G9 (mono) | Select | basic channel and mode | documented |
| S3 | `finetune` | −31 to +31, 0 is A-440 | Select x2 | fine tune | documented |
| S4 | `units` | `off` or 2–6; a dot when group mode is on for this patch | Select x3 | group mode | documented |
| S5 | `dump` | `0db`, `1do` or `2dA` | Select x4 | which dump | documented |
| S6 | `ext.unison` | `Uon` or `Uof` | Select x5, 0 | unison | documented |
| S7 | `ext.transpose` | `tm`, ENTER shows the semitones | Select x5, 1 | transpose ±24 | documented |
| S8 | `ext.echo` | `Eon` or `Eof` | Select x5, 2 | MIDI echo | documented |
| S9 | `ext.invert` | `ion` or `iof` | Select x5, 3 | invert MIDI volume | documented |
| S10 | `ext.pedal` | `PEd`, ENTER shows the controller | Select x5, 4 | pedal 1 controller 0–121 | documented |
| S11 | `ext.unit` | `G` and the unit number | Select x5, 5 | group unit number | documented |
| S12 | `ext.protect` | `Pon` or `Pof` | Select x5, 6 | memory protect | documented |
| S13 | `ext.test` | `tst` | Select x5, 7 | | documented |
| S14 | `ext.bend` | `bnd`, ENTER shows the range | Select x5, 8 | bend range | documented |
| S15 | `test` | the test number | Select x5, 7, ENTER | test 0–2 | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `patch` | | none | documented |
| M2 | `off` | power-on: ENTER | `patch` | globals reinitialised; patches kept | none | documented |
| M3 | `patch` | Select | `channel` | | none | documented |
| M4 | `channel` | Select | `finetune` | | none | documented |
| M5 | `finetune` | Select | `units` | | none | documented |
| M6 | `units` | Select | `dump` | | none | documented |
| M7 | `dump` | Select | `ext.*` | the function last used | none | documented; which function inferred |
| M8 | `ext.*` | Select | `patch` | the LEDs loop | none | documented |
| M9 | `ext.*` | 0 | `ext.unison` | | none | documented |
| M10 | `ext.*` | 1 | `ext.transpose` | | none | documented |
| M11 | `ext.*` | 2 | `ext.echo` | | none | documented |
| M12 | `ext.*` | 3 | `ext.invert` | | none | documented |
| M13 | `ext.*` | 4 | `ext.pedal` | | none | documented |
| M14 | `ext.*` | 5 | `ext.unit` | | none | documented |
| M15 | `ext.*` | 6 | `ext.protect` | | none | documented |
| M16 | `ext.*` | 7 | `ext.test` | | none | documented |
| M17 | `ext.*` | 8 | `ext.bend` | | none | documented |
| M18 | `ext.test` | ENTER | `test` | | none | documented |
| M19 | `test` | ENTER | `same` | runs the test shown; test 0 calibrates | none | documented |
| M20 | `channel`, `finetune`, `units`, `dump`, `ext.*` | Bank Lock | `patch` | | none | documented |
| M21 | `dump` | ENTER | `same` | sends the dump shown | none | documented |
| M22 | `patch` | ENTER, then a number | `same` | Patch Copy: stores the current patch at that number, unless protected | `F0 10 06 0E …` | documented |
| M23 | any | MIDI program change | `same` | the patch changes in every mode | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up RAM patches | `dump` | 2 (`2dA`), ENTER | documented |
| T2 | Receive patches | `ext.protect` | `Pof`; then send the dump | documented |
| T3 | Calibrate | `test` | test 0, ENTER | documented |
| T4 | Read the version | `off` | switch on and read the display | reported ([untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/)) |
| T5 | Play two units as one | `units` | the number of units on the master | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | resets every global setting | documented |
| K2 | M22 | overwrites a RAM patch | documented |
| K3 | `test` | tests 1 and 2 are service functions; test 2 expects a trimmer adjustment | documented |

## Remote navigation

No. MIDI chooses patches and banks, sets every parameter, stores the edit buffer and reads the version, but no
documented message presses a key or reads the display; with Tauntek's 1.20 the display shows received values. Every
setting a script needs is reachable without the panel, except the basic channel, which is panel-only.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which Extended Function Select lands on from `dump` (the last one, or 0) |
| Q2 | The full list of tests in test mode on each version |
