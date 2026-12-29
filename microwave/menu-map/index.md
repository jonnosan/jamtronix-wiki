# Waldorf Microwave: menu map

For the Microwave II/XT/XTk running OS 2.18, from Waldorf's [user's manual](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/), and for the
Microwave I's service mode, from Waldorf's [service documentation](https://www.polynominal.com/site/studio/gear/synth/waldorf_microwave/waldorf_microwave-service-manual.pdf); states of the Microwave I are in the `mw1` group.
The Microwave II's test states (`test`, `diag`) are from a read of OS 2.33's code: their entries are known, their pages and exits are not.
Complete at the level of the Microwave II's page groups and functions (the pages inside a group are turned with the Page dial and not listed one by one); the Microwave I's play pages are not mapped, only its service mode.
The other rows are from Waldorf's documents; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Power | Microwave II: switch on from standby; held, a ten-second countdown switches off | `F0 3E 0E dd 26 0B mm cs F7` | documented |
| C2 | Play / Shift | the play page; again, the Play Access page; held, Shift for the second labels | `… 26 05 mm …` | documented |
| C3 | Sound par 1 / Store | the first sound parameter group; with Shift, store | `… 26 06 mm …` | documented |
| C4 | Sound par 2 / Recall | the second group; with Shift, recall (undo an edit) | `… 26 07 mm …` | documented |
| C5 | Sound par 3 / Compare | the third group; with Shift, compare | `… 26 08 mm …` | documented |
| C6 | Multi par / Undo | the multi and instrument pages; with Shift, undo | `… 26 09 mm …` | documented |
| C7 | Global / Utility | the global pages (MIDI channel, program change, bend range, device ID); with Shift, the utility functions (initialise, dump) | `… 26 0A mm …` | documented |
| C8 | Value dials 1–4 | the four values on a page; with Shift, dial 3 switches sound and multi mode | `… 26 00`–`03 mm …` | documented |
| C9 | Page dial (encoder 5) | programs on the play page; pages within a group | `… 26 04 mm …` | documented |
| C10 | Microwave I: Shift, Store, Compare, Recall, Mode, OK, dial | the six keys and the dial | `F0 3E 00 dd 76 bb dd cs F7` | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    play --> access: Play
    play --> soundpar: Sound par 1-3
    play --> multipar: Multi par
    play --> global: Global
    play --> utility: Shift+Utility
    utility --> dump: Page dial
    play --> receiving: OS file at MIDI In
    off --> mw1: power-on, Mode held
    off --> test: power-on, scan code 0x14
    play --> test: SysEx 18 04
    off --> diag: power-on, scan code 0x18
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | Play Sound A001 (or Play Multi), the name, Mode and Main Vol. | (home) | program, mode, volume | documented |
| S2 | `access` | Play Access: four sound parameters of your choice | Play | | documented |
| S3 | `soundpar.1` | the first sound parameter group | Sound par 1/Store | oscillators and the rest of that group | documented |
| S4 | `soundpar.2` | the second group | Sound par 2/Recall | | documented |
| S5 | `soundpar.3` | the third group | Sound par 3/Compare | | documented |
| S6 | `multipar` | the multi and instrument pages | Multi par/Undo | | documented |
| S7 | `global` | Channel, PrgChange, BendRange, Device ID | Global/Utility | MIDI settings | documented |
| S8 | `utility` | the utility functions, Init Sound or Init Multi first | Shift+Global/Utility | | documented |
| S9 | `dump` | the dump type: all sounds, all multis, wavetables and waves, globals, everything, sound controllers, system, reorganise memory | unknown | | documented; the page's place among the utilities not given |
| S10 | `store` | the store page, flashing, with a target number | Shift+Sound par 1/Store | | documented |
| S11 | `receiving` | Receiving System Update..., then Updating System... | unknown | | documented |
| S12 | `countdown` | Switching myself off and a count from 10 | unknown | | documented |
| S13 | `mw1.warning` | Microwave I: a warning that the mode will destroy all stored data | power-on: Mode | | documented |
| S14 | `mw1.version` | Software Version, V X.XX and its date | power-on: Mode, OK | | documented |
| S15 | `mw1.runtime` | System Runtime, hours and minutes | power-on: Mode, OK, Mode | | documented |
| S16 | `mw1.memory` | Memory Init and Test, WRAM status | power-on: Mode, OK, Mode, Mode | | documented |
| S17 | `mw1.keys` | Keyboard Test | power-on: Mode, OK, Mode x3 | | documented |
| S18 | `mw1.leds` | LED Test | power-on: Mode, OK, Mode x4 | | documented |
| S19 | `mw1.midi` | Midi Test | power-on: Mode, OK, Mode x5 | | documented |
| S20 | `mw1.voices` | Voice Test, voice to output | power-on: Mode, OK, Mode x6 | | documented |
| S21 | `mw1.filter` | Filter Freq. Adj, voice | power-on: Mode, OK, Mode x7 | | documented |
| S22 | `test` | Microwave II Frontpanel Test: button, LED, keyboard, DSP RAM, main and sub output, analogue input tests (their order and screens not characterised) | power-on: scan code 0x14 | | code |
| S23 | `diag` | Microwave II second boot-time diagnostic, at 0x11758C (what it shows not read) | power-on: scan code 0x18 | | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | Microwave II, after Power | `… 26 0B 01 …` | documented |
| M2 | `play` | Play | `access` | | `… 26 05 01 …` | documented |
| M3 | `access`, `soundpar.*`, `multipar`, `global`, `utility`, `store`, `dump` | Play | `play` | | `… 26 05 01 …` | documented |
| M4 | `play`, `access`, `soundpar.*`, `multipar`, `global` | Sound par 1/Store | `soundpar.1` | | `… 26 06 01 …` | documented |
| M5 | `play`, `access`, `soundpar.*`, `multipar`, `global` | Sound par 2/Recall | `soundpar.2` | | `… 26 07 01 …` | documented |
| M6 | `play`, `access`, `soundpar.*`, `multipar`, `global` | Sound par 3/Compare | `soundpar.3` | | `… 26 08 01 …` | documented |
| M7 | `play`, `access`, `soundpar.*`, `global` | Multi par/Undo | `multipar` | | `… 26 09 01 …` | documented |
| M8 | `play`, `access`, `soundpar.*`, `multipar` | Global/Utility | `global` | | `… 26 0A 01 …` | documented |
| M9 | `play`, `soundpar.*`, `multipar`, `global` | Shift+Global/Utility | `utility` | | `… 26 05 01`, `… 26 0A 01 …` | documented |
| M10 | `play`, `soundpar.*` | Shift+Sound par 1/Store | `store` | | `… 26 05 01`, `… 26 06 01 …` | documented |
| M11 | `store` | Shift+Sound par 1/Store | `play` | stores the program | as M10 | documented |
| M12 | `utility` | Shift+Global/Utility | `play` | runs the function shown (initialise, dump) | as M9 | documented |
| M13 | any | an OS update file arrives | `receiving` | | the update file | documented |
| M14 | `receiving` | wait | `play` | a few seconds after Updating System | none | documented |
| M15 | any | Power held | `countdown` | | `… 26 0B 01 …` | documented |
| M16 | `countdown` | Power held to 0 | `off` | released early: nothing happens | `… 26 0B 01 …` | documented |
| M17 | `off` | power-on: Mode | `mw1.warning` | Microwave I; release at the welcome message | none | documented |
| M18 | `mw1.warning` | OK | `mw1.version` | | `F0 3E 00 dd 76 05 00 05 F7` | documented |
| M19 | `mw1.*` | Mode | next, wraps | | `F0 3E 00 dd 76 04 00 04 F7` | documented |
| M20 | `mw1.memory` | OK | same | each press runs the next step: RAM check, init, card test, card copy | `… 76 05 00 05 …` | documented |
| M21 | `off` | power-on: scan code 0x14 | `test` | Microwave II; the button that gives scan code 0x14 is not resolved off line | none | code |
| M22 | any | SysEx information dump, type 04 | `test` | Microwave II; the message has no checksum byte | `F0 3E 0E dd 18 04 F7` | code |
| M23 | `off` | power-on: scan code 0x18 | `diag` | Microwave II; button not resolved off line | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up a Microwave II | `dump` | choose Everything; Shift+Utility | documented |
| T2 | Update a Microwave II | `play` | play the OS file with clock off; wait | documented |
| T3 | Send the OS to another unit | `dump` | choose System | documented |
| T4 | Set the MIDI channel and device ID | `global` | value dials 1 and 4 | documented |
| T5 | Read a Microwave I's OS version | `mw1.version` | read it, then switch off without running the memory test | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `receiving` | rewrites the flash; power lost here can't be recovered | documented |
| K2 | M15 | the remote power button can switch the unit off from MIDI | documented (the element exists); the countdown over MIDI inferred |
| K3 | `mw1.memory` | re-initialises the Microwave I's sound RAM; without a card the OS crashes | documented |
| K4 | `mw1.warning` | the service mode warns that it destroys stored data | documented |
| K5 | `test` | a hardware test mode; whether any test writes to the flash, and how it is left, were not characterised | code (entry); the rest not read |

## Remote navigation

**Microwave II: yes, by Waldorf's own messages.** Every encoder and button, the power button included, can be pressed or turned with
`F0 3E 0E dd 26 uu mm cs F7`, and the display dump (`… 05 …` asked, `… 15 …` answered) returns both rows of the LCD and the LEDs, so a script can see where it is and recover by pressing Play.
[jeanette-c/mwsd](https://github.com/jeanette-c/mwsd) reads the display this way.

The Microwave II's SysEx dispatcher in OS 2.33 has handlers for both, `26` for the panel and `05` / `15` for the display, and it also opens the Frontpanel Test by message (M22), so a script can enter the test mode, press its buttons and read its screens (code; untried).

**Microwave I: keys only, by the document.** `F0 3E 00 dd 76 bb dd cs F7` presses the six keys and turns the dial, but nothing reads the display: Waldorf notes that a script can only know the page right after power-up. In OS 2.0's code the display is written only and no handler for this message was found ([DM5](https://wiki.jamtronix.com/microwave/midi-documented/index.md#DM5)), so whether 2.0 acts on it needs a unit.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `countdown` and `off` | the remote power button switches the unit off | yes, with element `0B` held | a hand on Power, or the remote power button again (untried) | documented; the way out inferred |
| R2 | `receiving` | the unit writes its flash and answers nothing | yes, by sending an update | wait | documented |
| R3 | `mw1.*` | the service mode is entered only with a hand at power-on | no | power off | documented |
| R4 | `test` | a test mode with no known exit | yes, by M22 | unknown; a power cycle (inferred) | code (entry); the way out inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The page lists inside each Microwave II group, and where the dump page sits among the utilities |
| Q2 | Whether the remote power element can switch the unit on from standby |
| Q3 | The Microwave I's play pages and what Mode steps through outside the service mode |
| Q4 | The Microwave II test pages in order, how each is left, whether any writes to the flash, and whether the display dump reads them |
| Q5 | Which panel buttons give the Microwave II's scan codes 0x14 and 0x18 at power-on |
