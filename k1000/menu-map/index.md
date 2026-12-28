# Kurzweil 1000 series: menu map

For the GX's PRO PGM V2.2, from others' reading of its code
([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)): the
eight-button panel, the power-on states and the Test Supervisor's menus. The play and edit pages are not mapped, and the
23-button panels of the GX and AX only listed. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY/EDIT | between playing and editing | none known | reported |
| C2 | MODE/LAYER | mode; layer while editing | none known | reported |
| C3 | CHAN/MENU up, down | MIDI channel; menu while editing; menu steps in the Test Supervisor | none known | reported |
| C4 | PGM/PARAM up, down | program; parameter while editing | program change | reported |
| C5 | DEC/NO, INC/YES | values; answers; in the Test Supervisor too | none known | reported |
| C6 | 23-button panel (GX, AX): sound buttons, BANK A/B/C, STORE, ENTER | direct program choice | none known | reported |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> testsup: power-on, both PGM buttons
    off --> play: power-on, YES+NO (hard reset)
    off --> svmm: power-on, OS and SETUP differ
    play --> edit: PLAY/EDIT
    edit --> play: PLAY/EDIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the channel and its program | (home) | program, channel | reported |
| S2 | `edit` | parameters of the program's layers | PLAY/EDIT | parameters | reported |
| S3 | `svmm` | SVMM: the program and SETUP chips don't match | unknown | | reported |
| S4 | `testsup.run-all` | RUN ALL TESTS, the first Test Supervisor item | power-on: PGM/PARAM UP+PGM/PARAM DOWN | | reported |
| S5 | `testsup.run-self` | RUN SELF TESTS | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP | | reported |
| S6 | `testsup.lcd` | RUN LCD TEST | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x2 | | reported |
| S7 | `testsup.button` | RUN BUTTON TEST | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x3 | | reported |
| S8 | `testsup.midi` | RUN MIDI TEST | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x4 | | reported |
| S9 | `testsup.sine` | RUN SINE WAVE | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x5 | | reported |
| S10 | `testsup.battery` | RUN BATTERY TST | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x6 | | reported |
| S11 | `testsup.select` | TEST SEL MENU: LCD, button, program ROM, SETUP ROM, RAM, battery, timer, UART, Arnold 1, Arnold 0, sound ROM, one sample, MIDI loop, sine, seven samples, LCD scope | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x7 | one test | reported |
| S12 | `testsup.configure` | CONFIGURE MENU: signature analysis, loop on error, error text or data, bad bits, scope loop, message speed | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x8 | the test options | reported |
| S13 | `testsup.errors` | ERROR STATS | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x9 | | reported |
| S14 | `testsup.exit` | EXIT SUPERVISOR | power-on: PGM/PARAM UP+PGM/PARAM DOWN, CHAN/MENU UP x10 | | reported |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `play` | no key held | none | reported |
| M2 | `off` | power-on: PGM/PARAM UP+PGM/PARAM DOWN | `testsup.run-all` | from the code, untried | none | reported |
| M3 | `off` | power-on: DEC/NO+INC/YES | `play` | clears user RAM first | none | reported |
| M4 | `off` | power-on | `svmm` | OS and SETUP versions disagree | none | reported |
| M5 | `play` | PLAY/EDIT | `edit` | | none | reported |
| M6 | `edit` | PLAY/EDIT | `play` | | none | reported |
| M7 | `testsup.*` | CHAN/MENU UP | `next` | the code reads two menu keys, taken here as CHAN/MENU up and down | none | reported; the key inferred |
| M8 | `testsup.*` | CHAN/MENU DOWN | `prev` | | none | reported; the key inferred |
| M9 | `testsup.*` | INC/YES | same | runs or opens the item | none | reported; the key inferred |
| M10 | `testsup.exit` | INC/YES | `play` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Check the ROMs after an upgrade | `testsup.select` | the program ROM, SETUP ROM and sound ROM tests | reported |
| T2 | Check the battery | `testsup.battery` | INC/YES | reported |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | user programs and settings are erased | reported |
| K2 | `testsup.select` | the RAM test writes patterns over user RAM (inferred from its range) | inferred |

## Remote navigation

No known way. A librarian reportedly shows the panel on screen ([U1](https://wiki.jamtronix.com/k1000/midi-undocumented/index.md#U1)), but its messages are
not described.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which physical keys the Test Supervisor's menu codes (`0x04`/`0x08`, `0x40`/`0x80`) are |
| Q2 | The play and edit pages of the version 5 OS |
