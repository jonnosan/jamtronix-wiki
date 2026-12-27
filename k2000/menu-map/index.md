# Kurzweil K2000R, K2500R and K2600R: menu map

The eight mode buttons, the program editor, the scanner diagnostics, the boot loader and the hidden page behind a blank soft button in Master's utilities, from the K2600 Reference Guide, the K2000-series (K2vx) Musician's Guide and Kurzweil's support pages; no unit was watched and no OS version is fixed. Pages only: each mode's soft-button pages are not listed.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Program, Setup, Quick Access, Effects, MIDI, Master, Song, Disk | mode buttons | PANEL codes `40`, `41`, `42`, `47`, `44`, `43`, `46`, `45` | documented |
| C2 | Edit, Exit | open the editor for the selected item; go back | PANEL `20`, `21` | documented |
| C3 | Soft buttons A–F (pairs AB, CD, EF) | the labelled functions along the bottom of the screen | PANEL `22`–`2A` | documented |
| C4 | Cursor keys, Chan/Bank inc and dec, Plus, Minus | move; change channel or bank; step a value | PANEL `10`–`1E` | documented |
| C5 | Alphanumeric pad 0–9, +/-, Cancel, Clear, Enter | numbers and names | PANEL `00`–`0D` | documented |
| C6 | Alpha wheel | change a value | PANEL `0D`, clicks as the third byte − 64 | documented |
| C7 | Yes, No | answer a dialog (soft buttons E and F) | PANEL `26`, `27` | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> mode_program: power
    off --> boot_menu: EXIT during Please wait
    off --> boot_k2000: 1+2+3 held (K2000)
    boot_menu --> mode_program: Run System
    mode_program --> mode: a mode button
    mode --> mode_program: Program
    mode_program --> edit_program: Edit
    edit_program --> mode_program: Exit
    mode_program --> diagnostics_scanner: 4+5+6
    diagnostics_scanner --> mode_program: Exit+Enter
    mode --> master_util: Master, then Util
    master_util --> hidden_page: blank soft button
    hidden_page --> hidden_pong: Setup
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `mode.program` | Program mode: the current program and its MIDI channel | (home) | the program for each channel | documented |
| S2 | `mode.setup` | Setup mode | Setup | the current setup (three zones on the K2000) | documented |
| S3 | `mode.quick-access` | Quick Access banks | Quick Access | the entry played | documented |
| S4 | `mode.effects` | effects settings | Effects | effect mode and presets | documented |
| S5 | `mode.midi` | MIDI mode: Transmit, Receive, Channels pages | MIDI | channels, SysEx ID, transmit Buttons on or off, Bend Smooth | documented |
| S6 | `mode.master` | Master mode | Master | tuning, Reset (deletes all RAM objects), utilities | documented |
| S7 | `mode.song` | Song mode | Song | the sequencer | documented |
| S8 | `mode.disk` | Disk mode | Disk | load, save, import, format | documented |
| S9 | `edit.program` | the program editor, V.A.S.T. pages | Edit | layers, keymaps, algorithms, DSP functions | documented |
| S10 | `diagnostics.scanner` | SCANNER DIAGNOSTICS and its version; battery voltage, wheel centre, the last button | 4+5+6 | nothing | documented |
| S11 | `boot.menu` | the boot loader and its version: Install System, Install Objects, Run System, Hard Reset, Run Diags, Fixed Diags | power-on: EXIT | which action | documented (K2vx guide; [Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| S12 | `boot.k2000` | Hard Reset (selected) and Diagnostics | power-on: 1+2+3 | which action | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| S13 | `master.util` | Master mode's utilities page | Master, Util | | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| S14 | `hidden.page` | the page behind the blank soft button: the random DSP generator is live here | Master, Util, blank soft button | the random DSP seed | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| S15 | `hidden.pong` | Welcome to the K2000 game!, then a Pong game played with the data wheel; it plays notes on MIDI channel 16 as the game goes on | Master, Util, blank soft button, Setup | nothing | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `mode.program` | | none | documented |
| M2 | `off` | power-on: EXIT | `boot.menu` | press and release EXIT while Please wait shows (K2500, K2600, K2vx) | none | documented |
| M3 | `off` | power-on: 1+2+3 | `boot.k2000` | K2000 | none | documented |
| M4 | `mode.*`, `edit.program` | Program | `mode.program` | | `F0 07 dd 78 14 09 40 00 08 40 00 F7` | documented |
| M5 | `mode.*` | Setup | `mode.setup` | | PANEL `09 41 00 08 41 00` | documented |
| M6 | `mode.*` | Quick Access | `mode.quick-access` | | PANEL `09 42 00 08 42 00` | documented |
| M7 | `mode.*` | Effects | `mode.effects` | | PANEL `09 47 00 08 47 00` | documented |
| M8 | `mode.*` | MIDI | `mode.midi` | | PANEL `09 44 00 08 44 00` | documented |
| M9 | `mode.*` | Master | `mode.master` | | PANEL `09 43 00 08 43 00` | documented |
| M10 | `mode.*` | Song | `mode.song` | | PANEL `09 46 00 08 46 00` | documented |
| M11 | `mode.*` | Disk | `mode.disk` | | PANEL `09 45 00 08 45 00` | documented |
| M12 | `mode.program` | Edit | `edit.program` | | PANEL `09 20 00 08 20 00` | documented |
| M13 | `edit.program` | Exit | `mode.program` | | PANEL `09 21 00 08 21 00` | documented |
| M14 | `mode.program` | 4+5+6 | `diagnostics.scanner` | the three together | PANEL: three button-downs (untried) | documented |
| M15 | `diagnostics.scanner` | Exit+Enter | `mode.program` | | PANEL: both down (untried) | documented |
| M16 | `boot.menu` | Run System then OK | `mode.program` | the OS and objects check out | none | documented |
| M17 | `boot.menu` | Hard Reset then OK, then up and down cursors together | same | erases user RAM | none | documented |
| M18 | `boot.menu` | Install System then OK | same | writes a new OS into flash | none | documented |
| M19 | `boot.menu` | Install Objects then OK | same | writes ROM objects into flash | none | documented |
| M20 | `boot.k2000` | Enter | same | Hard Reset: erases user RAM; switch off and on after | none | documented |
| M21 | `mode.master` | Reset then Yes twice | same | erases user RAM | PANEL presses | documented |
| M22 | `mode.master` | Util | `master.util` | | PANEL: the soft button under Util (which one is not known) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| M23 | `master.util` | blank soft button | `hidden.page` | the soft button with no label | PANEL: that soft button (untried) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| M24 | `hidden.page` | Setup | `hidden.pong` | | PANEL `09 41 00 08 41 00` (untried) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| M25 | `hidden.page` | Effects | same | each press replaces the ALLPASS DSP function's code with random instructions, from the current seed | PANEL `09 47 00 08 47 00` (untried) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| M26 | `hidden.page` | Quick Access | same | shows the current 4-digit seed; after OK, takes a new one (OK twice cancels) | PANEL `09 42 00 08 42 00` (untried) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| M27 | `hidden.pong` | Exit, several times | `mode.*` | leaves the game | PANEL `09 21 00 08 21 00`, repeated (untried) | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)); where it lands inferred |

The third byte of a button event is the alpha wheel's click count; the manuals don't say what it should be for buttons, so `00` is written here (inferred).

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the screen from a computer | any | send ALLTEXT (`F0 07 dd 78 15 F7`), and GETGRAPHICS (`18`) for the pixels | documented |
| T2 | Make the unit report its own button presses | `mode.midi` | Transmit page, Buttons on | documented |
| T3 | Check the batteries | `diagnostics.scanner` | the third line | documented |
| T4 | Update a K2500 or K2600 | `boot.menu` | Install System, then Install Objects | documented |
| T5 | Play Pong | `hidden.pong` | turn the data wheel to move the paddle; give channel 16 a program to hear its notes. A Search String for game or pong finds it too | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |
| T6 | Make random DSP sounds | `hidden.page` | first a one-layer program on algorithm 8 with ALLPASS, Kurzweil's FAQ gives a template; press Effects until one is worth keeping, then Quick Access to note its seed | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M17, M20, M21 | all user RAM is erased | documented |
| K2 | M18, M19 | flash is rewritten and the job can't be stopped | documented |
| K3 | `boot.menu` Run Diags and Fixed Diags | some tests erase user RAM; they warn first | documented |
| K4 | SysEx DEL, DELBANK, MOVEBANK, CHANGE, WRITE | delete or overwrite objects without asking | documented |
| K5 | M25 | every program that uses ALLPASS sounds wrong until the seed is 0 again (at power-on or a soft reset); the results are often loud distortion; Kurzweil says to save RAM first and keep the volume low | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |

## Remote navigation

Yes, on stock firmware and by Kurzweil's own document: PANEL presses any button and turns the wheel, ALLTEXT returns the 8 × 40 text screen (resend if fewer than 320 characters come back) and GETGRAPHICS the pixels, so a script can see where it is. To recover, press Exit a few times, then a mode button. The boot loader and the K2000's power-on menu are out of reach of MIDI.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `boot.menu` | the OS is not running, so nothing answers SysEx (inferred) | no | Run System, by hand | inferred |
| R2 | `diagnostics.scanner` | the diagnostic program may not run the SysEx handler | maybe, with three button-downs | Exit+Enter by PANEL if it is heard; else by hand | inferred |
| R3 | `hidden.pong` | whether SysEx is still handled while the game runs is not known | yes, by PANEL presses (untried) | Exit several times by PANEL if it is heard; else by hand | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The soft-button pages of every mode |
| Q2 | Whether PANEL works while the scanner diagnostics run |
| Q3 | What the third byte of a PANEL button event should be |
| Q4 | What a Search String for Hello shows: Kurzweil's FAQ suggests trying it without saying |
| Q5 | Which soft buttons are Util and the blank one on each model |
