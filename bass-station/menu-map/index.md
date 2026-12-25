# Novation Bass Station Rack: menu map

The front panel's modes and utility pages, for the **Rack** only. The rows come from its manual; the Save rows were also
run on v1.5 in an emulator, and nothing was watched on a unit. The map is complete at the level of modes and pages. The
panel has a 2-digit display, five mode LEDs and EDIT and WRITE LEDs; a utility page shows its letters and its value in
turn. The knobs and switches of the sound edit the program, not pages, so they are listed under Panel only.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER (the adaptor) | power | none | documented |
| C2 | MODE | steps through Program, MIDI RX, MIDI TX, Utility, Save and back to Program | none | documented |
| C3 | 0–9 | two digits enter a number; in Utility mode each opens a page | none | documented |
| C4 | − / COMPARE / SAVE TYPE, + / WRITE / SAVE | step a value; while editing with WRITE on Enable, compare and write; in Save mode, choose the type and send | none | documented |
| C5 | AUDITION | plays a note; with + or −, a third of an octave up or down; in Utility mode, starts and stops the demo | none | documented |
| C6 | WRITE switch | Protect or Enable; Enable to store a program | none | documented |
| C7 | Filter and envelope knobs | edit the sound and send their CC | CC 105–112, 114–118 ([midi-documented.md](https://wiki.jamtronix.com/bass-station/midi-documented/index.md)) | documented |
| C8 | The other knobs and switches | edit the sound | none, but a single SysEx dump sets everything ([midi-undocumented.md](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md)) | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power
    program --> midi_rx: MODE
    midi_rx --> midi_tx: MODE
    midi_tx --> utility: MODE
    utility --> save: MODE
    save --> program: MODE
    program --> program_compare: COMPARE
    program_compare --> program: COMPARE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number, PROGRAM LED; EDIT flashes after a change | (home) | the program; sounds by knob | documented |
| S2 | `program-compare` | EDIT flashing faster | WRITE=ENABLE, COMPARE | nothing: the stored program plays | documented |
| S3 | `midi-rx` | the channel, MIDI RX CH LED | MODE | receive channel 01–16 | documented |
| S4 | `midi-tx` | the channel, MIDI TX CH LED | MODE x2 | transmit channel 01–16 | documented |
| S5 | `utility.home` | UTILITY LED | MODE x3 | nothing until a digit is pressed; AUDITION plays the demo | documented |
| S6 | `utility.bend` | `Pb` and the value | MODE x3, 1 | pitch bend range 00–12 | documented |
| S7 | `utility.mod-pitch` | `Pd` and the value | MODE x3, 2 | mod wheel to pitch 00–15 | documented |
| S8 | `utility.mod-filter` | `Fd` and the value | MODE x3, 3 | mod wheel to filter 00–15 | documented |
| S9 | `utility.touch-pitch` | `AP` or `bP` and the value | MODE x3, 4 | aftertouch or breath to pitch, −7 to 7 | documented |
| S10 | `utility.touch-filter` | `AF` or `bF` and the value | MODE x3, 5 | aftertouch or breath to filter, −7 to 7 | documented |
| S11 | `utility.touch-envelope` | `AE` or `bE` and the value | MODE x3, 6 | aftertouch or breath to envelope level, 00–15 | documented |
| S12 | `utility.clock-rate` | `LF` and the value | MODE x3, 7 | MIDI clock rate of the LFO, 00–96 | documented |
| S13 | `utility.cv-gate` | `CH` or `Ct` and the value | MODE x3, 8 | CV/Gate channel 01–16, or type 00–05 | documented |
| S14 | `utility.tuning` | `Tn` and the value | MODE x3, 9 | master tuning −9 to 9; not kept | documented |
| S15 | `utility.poly` | `PL` and the value | MODE x3, 0 | poly mode `OF` or `On` | documented |
| S16 | `save.rack-single` | `Sr`, SAVE LED | MODE x4 | + sends the program, Rack format | documented; code (run in an emulator) |
| S17 | `save.keyboard-single` | `Sb`, SAVE LED | MODE x4, − | + sends the program, keyboard format | documented; code (run in an emulator) |
| S18 | `save.all` | `Ar`, SAVE LED | MODE x4, − x2 | + sends all user programs and settings | documented; code (run in an emulator) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `program` | | none | documented |
| M2 | `program` | MODE | `midi-rx` | | none | documented |
| M3 | `midi-rx` | MODE | `midi-tx` | | none | documented |
| M4 | `midi-tx` | MODE | `utility.home` | | none | documented |
| M5 | `utility.*` | MODE | `save.rack-single` | | none | documented |
| M6 | `save.*` | MODE | `program` | | none | documented |
| M7 | `utility.*` | 1 | `utility.bend` |  | none | documented |
| M8 | `utility.*` | 2 | `utility.mod-pitch` |  | none | documented |
| M9 | `utility.*` | 3 | `utility.mod-filter` |  | none | documented |
| M10 | `utility.*` | 4 | `utility.touch-pitch` | again steps between aftertouch and breath | none | documented |
| M11 | `utility.*` | 5 | `utility.touch-filter` | again steps between aftertouch and breath | none | documented |
| M12 | `utility.*` | 6 | `utility.touch-envelope` | again steps between aftertouch and breath | none | documented |
| M13 | `utility.*` | 7 | `utility.clock-rate` |  | none | documented |
| M14 | `utility.*` | 8 | `utility.cv-gate` | again steps between channel and type | none | documented |
| M15 | `utility.*` | 9 | `utility.tuning` |  | none | documented |
| M16 | `utility.*` | 0 | `utility.poly` |  | none | documented |
| M17 | `save.rack-single` | − | `save.keyboard-single` | | none | documented; code (run in an emulator) |
| M18 | `save.keyboard-single` | − | `save.all` | | none | documented; code (run in an emulator) |
| M19 | `save.all` | − | `save.rack-single` | | none | documented; code (run in an emulator) |
| M20 | `program` | WRITE=ENABLE | same | the WRITE LED flashes while enabled | none | documented |
| M21 | `program` | COMPARE | `program-compare` | after an edit, with WRITE on Enable | none | documented |
| M22 | `program-compare` | COMPARE | `program` | the edit plays again | none | documented |
| M23 | `program` | a program number | same | selects it; an unsaved edit is lost | program change 0–99 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the receive channel | `midi-rx` | two digits | documented |
| T2 | Back up every user program | `save.all` | + | documented |
| T3 | Store an edited program | `program` | WRITE=ENABLE, two digits 40–99, WRITE, then WRITE=PROTECT | documented |
| T4 | Try a SysEx program without storing it | `program` | leave WRITE on Protect and send it | documented; code |
| T5 | Hear the demo | `utility.home` | AUDITION; again to stop | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `program`, an "all" dump received | every user program is replaced. The manual says even with WRITE on Protect; v1.5 refuses it there | documented; code (v1.5 run in an emulator) |
| K2 | `program`, WRITE on Enable | a received single program replaces the one chosen, if it is 40–99 | documented; code |
| K3 | M23 | choosing another program drops an unsaved edit | documented |
| K4 | any state | turning all 17 knobs within seconds can hang v1.5 until power-off | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |

## Remote navigation

No. MIDI selects programs and sets the sound, but nothing found in the code presses a key, changes the mode or reads the
display. Pressing MODE until the PROGRAM LED lights always returns to `program`, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the display shows in Utility mode before a digit is pressed |
| Q2 | The Super's and the keyboard's panels are not mapped |
