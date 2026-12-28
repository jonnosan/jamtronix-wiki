# Roland JP-8080: menu map

For the JP-8080 as Roland's [owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf) describes it (MIDI implementation version 1.00). Complete at the level of the select screens and the
eight EDIT groups, each a list of pages turned by pressing its BANK button again (the pages are not listed one by one); the sound parameters on the
sliders and knobs are not listed. The JP-8000 has the same select screens and fewer groups. The power-on self-test and the factory test (`selftest`, `test`) are from a read of the JP-8000 1.05 and JP-8080 1.04 code: their entries and pages are known, the buttons that open the factory test and how its pages are left are not. Every other row is from the manual; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PERFORM/PATCH SELECT | switches between the performance and patch select screens | program change | documented |
| C2 | GROUP DOWN/UP, BANK 1–8, NUMBER 1–8 | choose group, bank and number; with EDIT lit, BANK 1–8 open the edit groups | program change, bank select | documented |
| C3 | EDIT | lights, and the BANK buttons blink: they now pick an edit group | none | documented |
| C4 | DEC, INC | change the value; one held and the other pressed for fast steps | DT1 to the parameter | documented |
| C5 | WRITE, EXIT, SHIFT | store or execute; cancel; second functions (SHIFT + EXIT plays the demos) | none | documented |
| C6 | PANEL SELECT (UPPER, LOWER), KEY MODE | which part the panel edits; single, dual, split | DT1 | documented |
| C7 | Sliders and knobs | sound parameters | CC or DT1 per Tx/Rx Edit mode | documented |
| C8 | PREVIEW, MOTION CONTROL 1/2, ARPEGGIATOR/RPS | play from the panel; motion playback and recording; arpeggio and patterns | REMOTE KBD IN notes for arpeggio and RPS | documented |
| C9 | Power switch | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> perform: power-on
    perform --> patch: PERFORM/PATCH SELECT
    patch --> perform: PERFORM/PATCH SELECT
    perform --> edit: EDIT, BANK n
    edit --> perform: EXIT
    perform --> demo: SHIFT+EXIT
    edit --> write: WRITE
    off --> test: power-on, matrix keys
    off --> selftest: power-on, self-test fault
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `perform` | the performance select screen | (home) | group, bank, number | documented |
| S2 | `patch` | the patch select screen for the part PANEL SELECT picks | PERFORM/PATCH SELECT | | documented |
| S3 | `edit.pfm-common` | [PFM COMMON]: performance name, key mode, arpeggio and other common settings | EDIT, BANK 1 | | documented |
| S4 | `edit.voice-mod` | [VOICE MOD]: the voice modulator | EDIT, BANK 2 | | documented |
| S5 | `edit.part` | [PART]: per-part settings such as part MIDI channel and detune | EDIT, BANK 3 | | documented |
| S6 | `edit.patch` | [PATCH]: patch name, multi-effects type and the rest of the patch | EDIT, BANK 4 | | documented |
| S7 | `edit.midi` | [MIDI]: MIDI sync, Rx exclusive, Tx/Rx edit, program change, remote keyboard channel, device ID | EDIT, BANK 5 | | documented |
| S8 | `edit.setup` | [SETUP]: power-up mode, master tune, metronomes and other system settings | EDIT, BANK 6 | | documented |
| S9 | `edit.init-util` | [INIT/UTIL]: initialise, factory reset, bulk dump, card functions | EDIT, BANK 7 | | documented |
| S10 | `edit.scope` | [SCOPE]: which data an edit or operation applies to | EDIT, BANK 8 | | documented |
| S11 | `write` | the confirmation of a store or an operation | unknown | | documented |
| S12 | `demo` | DEMO, the demo songs playing in turn | SHIFT+EXIT | | documented |
| S13 | `selftest` | the power-on self-test's results: CPU, DSP, SRAM and BAT, each OK or NG, or a flash ROM error, a call-service message or a low-battery warning | power-on: self-test fault | | code |
| S14 | `test` | the factory test menu: MIDI, Sw&LED, Bend, Ribbon, A-D (NG per converter channel), Hold, LCD, Sound Test; the JP-8080 adds Card and Input Test; and Factory Preset/Reset, run with WRITE (the order and screens not characterised); entered by [K1](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#K1) or [K2](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#K2) | power-on: matrix keys row 0 bit 0 + row 0 bit 2 | | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `perform` | Power Up Mode: performance U-11 or the last used | none | documented |
| M2 | `perform` | PERFORM/PATCH SELECT | `patch` | | none | documented |
| M3 | `patch` | PERFORM/PATCH SELECT | `perform` | | none | documented |
| M4 | `perform`, `patch` | EDIT | same | EDIT lights; BANK buttons blink | none | documented |
| M5 | `perform`, `patch`, `edit.*` | BANK 1 | `edit.pfm-common` | with EDIT lit | none | documented |
| M6 | `perform`, `patch`, `edit.*` | BANK 2 | `edit.voice-mod` | with EDIT lit | none | documented |
| M7 | `perform`, `patch`, `edit.*` | BANK 3 | `edit.part` | with EDIT lit | none | documented |
| M8 | `perform`, `patch`, `edit.*` | BANK 4 | `edit.patch` | with EDIT lit | none | documented |
| M9 | `perform`, `patch`, `edit.*` | BANK 5 | `edit.midi` | with EDIT lit | none | documented |
| M10 | `perform`, `patch`, `edit.*` | BANK 6 | `edit.setup` | with EDIT lit | none | documented |
| M11 | `perform`, `patch`, `edit.*` | BANK 7 | `edit.init-util` | with EDIT lit; again for the next page | none | documented |
| M12 | `perform`, `patch`, `edit.*` | BANK 8 | `edit.scope` | with EDIT lit | none | documented |
| M13 | `edit.*` | EXIT | back | | none | documented |
| M14 | `edit.init-util` | REC | `write` | on the Factory Reset page: asks to confirm | none | documented |
| M15 | `write` | WRITE | `perform` | runs it; Completed, then the previous screen | none | documented |
| M16 | `write` | EXIT | back | cancels | none | documented |
| M17 | `perform`, `patch` | SHIFT+EXIT | `demo` | | none | documented |
| M18 | `demo` | EXIT | `perform` | | none | inferred |
| M19 | `off` | power-on: matrix keys row 0 bit 0 + row 2 bit 4 + row 3 bit 4 | `test` | the buttons at those positions are not resolved off line | none | code |
| M20 | `off` | power-on: matrix keys row 0 bit 0 + row 0 bit 2 | `test` | a second entry; buttons not resolved | none | code |
| M21 | `off` | power-on: self-test fault | `selftest` | when the self-test finds a fault; otherwise the unit goes on to `perform` | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up everything | `edit.init-util` | the Bulk Dump page, ALL, WRITE, with a recorder on MIDI OUT | documented |
| T2 | Factory reset | `edit.init-util` | the Factory Reset page, ALL (or one data type), REC, WRITE | documented |
| T3 | Set the device ID or the remote keyboard channel | `edit.midi` | press BANK 5 until the page shows; DEC/INC | documented |
| T4 | Load JP-8000 data | `edit.init-util` | factory reset to the matching JP-8000 type, then send the JP-8000's bulk dump | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M15 after M14 | a factory reset returns the user area (or the chosen data type) to factory settings | documented |
| K2 | `edit.init-util` | card formatting erases the card | documented |
| K3 | any received bulk dump | replaces what it addresses, with Rx Exclusive on | documented |
| K4 | `test` | the Factory Preset/Reset page rewrites the user area, run with WRITE; whether the whole area or a chosen range was not read; that it restores the factory user data, as its name says, is inferred | code; the factory data inferred |
| K5 | `test` | how the factory test is left was not found | code (entry); the rest not read |

## Remote navigation

No. Roland's DT1 messages reach every parameter and setting, and RQ1 reads them back, but nothing presses a button or reads the LCD: in the code the LCD data port is write-only, there is no display-dump message, and no SysEx reaches the key scan (code). REMOTE KBD is note and controller playing, not a panel. [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib) adds panel messages for its own emulation only.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `test` | a factory test with a destructive Factory Preset/Reset page | no: only by keys at power-on | unknown; a power cycle (inferred) | code (entry); the way out inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The page order inside each EDIT group |
| Q2 | The JP-8000's edit groups and how they differ |
| Q3 | Which buttons are the factory test's key-matrix positions, the test pages in order, and how each is left |
