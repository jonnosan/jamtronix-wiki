# Alesis MidiVerb 4: menu map

For the software described in the [MidiVerb 4 reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf)
(version 1.03 era), with the power-on test menu read from the 1.04 code ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)). Complete at the level of
modes and pages: Program mode, up to four Edit pages per configuration, the six Utility pages, Store, Compare, the
momentary displays and the test menu. The rows are from the manual unless tagged code; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | VALUE knob | programs in Program mode; the flashing value elsewhere | program change | documented |
| C2 | PROG | Program mode; again toggles Preset and User bank | CC 0 then program change picks the bank | documented |
| C3 | EDIT/PAGE | Edit mode from Program mode; the next page in Edit or Utility, round to the first | none | documented |
| C4 | UTIL | Utility mode, on its last page; on page 6 it sends the dump | SysEx requests send the same data | documented |
| C5 | A/NAME, B/ESC, C/<, D/> | pick parameter A–D on a page (held over a second: its help text); in Store, name editing | none | documented |
| C6 | STORE | first press: choose the slot and name; second press: store | SysEx opcode `05` stores the edit buffer | documented |
| C7 | INPUT, OUTPUT | input and output levels; both together: automatic input level | system info dump carries the levels | documented |
| C8 | PROG+UTIL | bypass on or off | none | documented |
| C9 | POWER | power | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> edit: EDIT/PAGE
    edit --> program: PROG
    program --> util: UTIL
    util --> program: PROG
    program --> store: STORE
    store --> program: STORE
    edit --> compare: EDIT/PAGE+A
    compare --> edit: any button
    program --> version: PROG+EDIT
    program --> autoinput: INPUT+OUTPUT
    off --> test: power-on, two buttons
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number, PRESET or USER, the name, the configuration's routing, the meters | (home) | the program | documented |
| S2 | `edit.page1` | the parameter names of page 1, PAGE 1 boxed | EDIT/PAGE | up to four parameters, A–D | documented |
| S3 | `edit.page2` | page 2 | EDIT/PAGE, EDIT/PAGE to page | | documented |
| S4 | `edit.page3` | page 3, where the configuration has one | EDIT/PAGE, EDIT/PAGE to page | | documented |
| S5 | `edit.page4` | page 4, where the configuration has one | EDIT/PAGE, EDIT/PAGE to page | | documented |
| S6 | `util.footswitch` | `Foostwitch Dry Defeat`, page 1 | UTIL, EDIT/PAGE to page | footswitch mode (Adv, bYP, ctL); dry defeat | documented |
| S7 | `util.cascade` | `Dual Programs: Cascade`, page 2 | UTIL, EDIT/PAGE to page | cascade on or off | documented |
| S8 | `util.midi` | `MIDI: Chan Thru PChg`, page 3 | UTIL, EDIT/PAGE to page | channel 01–16 or 00 omni; thru; program change Off, On, tbL | documented |
| S9 | `util.modulators` | `Mod#X AmpX Mod#Y AmpY`, page 4 | UTIL, EDIT/PAGE to page | modulator sources and amounts | documented |
| S10 | `util.program-table` | `Program Tbl: MIDI User` (or `Pset`), page 5 | UTIL, EDIT/PAGE to page | each incoming program number's target | documented |
| S11 | `util.sysex` | `Send MIDI Sysex: All`, page 6; UTIL flashes | UTIL, EDIT/PAGE to page | All, Buffer or Table | documented |
| S12 | `store` | the target slot and name; STORE flashes | STORE | slot, name | documented |
| S13 | `compare` | `COMPARING EDITS` flashing | EDIT/PAGE, EDIT/PAGE+A | — | documented |
| S14 | `version` | the software version, briefly | PROG+EDIT | — | documented |
| S15 | `autoinput` | the automatic input level, for about five seconds | INPUT+OUTPUT | — | documented |
| S16 | `receiving` | `RECEIVING MIDI DATA...` | unknown | — | documented |
| S17 | `test.menu` | the TEST MENU: seven tests, one at a time | unknown | the test to run, with the encoder | code |
| S18 | `test.auto` | the automatic test suite running | unknown | — | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `program` | | none | documented |
| M2 | `off` | power-on: PROG+D | `program` | reinitialised: user programs erased | none | documented |
| M3 | `program` | EDIT/PAGE | `edit.page1` | | none | documented; first page inferred |
| M4 | `edit.*` | EDIT/PAGE | next, wraps | | none | documented |
| M5 | `edit.*`, `util.*` | PROG | `program` | | none | documented |
| M6 | `program`, `edit.*` | UTIL | `util.footswitch` | page 1 shown here; in fact it opens on the last Utility page used, so step with EDIT/PAGE | none | documented; page 1 after a reinitialise inferred |
| M7 | `util.*` | EDIT/PAGE | next, wraps | | none | documented |
| M8 | `util.sysex` | UTIL | same | sends the selected dump | the SysEx requests | documented |
| M9 | `program`, `edit.*` | STORE | `store` | | none | documented |
| M10 | `store` | STORE | `program` | stores to the slot shown | opcode `05` does the same | documented |
| M11 | `store` | B/ESC | same | from the name back to the slot number | none | documented |
| M12 | `store` | PROG | `program` | any button but STORE cancels | none | documented |
| M13 | `edit.*` | EDIT/PAGE+A | `compare` | only after an edit | none | documented |
| M14 | `compare` | PROG | back | any button leaves | none | documented |
| M15 | `program` | PROG+EDIT | `version` | | none | documented |
| M16 | `version` | wait | `program` | | none | documented; the return inferred |
| M17 | `program` | INPUT+OUTPUT | `autoinput` | | none | documented |
| M18 | `autoinput` | wait | `program` | after about five seconds; a held footswitch keeps it listening | none | documented; the return inferred |
| M19 | any | a MidiVerb 4 SysEx dump at MIDI IN | `receiving` | always | the dump | documented |
| M20 | `receiving` | wait | `program` | when the dump ends | none | inferred |
| M21 | `program`, `edit.*`, `util.*` | PROG+UTIL | same | bypass on or off | none | documented |
| M22 | `off` | power-on: two buttons, not pinned | `test.menu` | | none | code |
| M23 | `off` | power-on: two buttons, not pinned | `test.auto` | the other choice of the two | none | code |
| M24 | `test.*` | power off | `off` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the version | `version` | read it | documented |
| T2 | Back up the user bank | `util.sysex` | All, UTIL, record MIDI OUT | documented |
| T3 | Restore | `program` | send the dump | documented |
| T4 | Change the MIDI channel | `util.midi` | B, VALUE | documented |
| T5 | Follow MIDI clock | `edit.page1` | in a BPM mono delay program, tempo down to EcL | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | erases the 128 user programs and resets the Utility settings | documented |
| K2 | M19 | a received all-programs dump replaces the user bank with no question asked | documented |
| K3 | M10 | storing overwrites the user slot shown | documented |
| K4 | `test.menu` | the DSP RAM test writes the effects chip's whole memory; the MIDI test needs an Out-to-In cable | code |

## Remote navigation

No. MIDI selects programs (directly or through the table), modulates two parameters, sets the BPM delay by clock and
reads or writes every stored record by SysEx, but no documented message presses a button, changes the page or reads
the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which Edit page opens first after Utility or Store, and whether Edit remembers its page |
| Q2 | How long the version and auto-input displays stay, and where they return |
| Q3 | Which two buttons open the test menu, which choice gives the automatic suite, and how each is left |
