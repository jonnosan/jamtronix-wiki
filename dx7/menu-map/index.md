# Yamaha DX7: menu map

For Yamaha's program as the [owner's manual](https://usa.yamaha.com/files/download/other_assets/9/333979/DX7E1.pdf)
describes it (V1.8 for the test program): play, function, edit, store and memory protect, with the function pages one
by one and the edit parameters listed. The test program's entry is from
[Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html) and
[ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly). **Nothing was watched on a
unit.** The Remote column gives the key-press SysEx that V1.8 takes, as others read it ([K1](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#K1),
reported): `kk` is the key's index, sent with `7F` to press and again with `00` to release, `n` the receive channel,
SYS INFO AVAIL.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | VOLUME slider | output and headphone level | none | documented |
| C2 | DATA ENTRY slider | coarse value change over the whole range; master tune in function 1 | CC 6 | documented |
| C3 | NO (−1, OFF), YES (+1, ON) | step a value, switch off or on, move the cursor in naming, answer prompts | `F0 43 1n 08 28 7F F7`, `… 29 …` | documented; remote reported |
| C4 | STORE (W) | held, then a voice key: store the edit buffer; held in edit, then an operator key: EG copy | `F0 43 1n 08 20 7F F7` | documented; remote reported |
| C5 | MEMORY PROTECT INTERNAL (X), CARTRIDGE (Y) | show and switch memory protect, with NO and YES | `F0 43 1n 08 21 7F F7`, `… 22 …` | documented; remote reported |
| C6 | OPERATOR SELECT (Z) | choose the operator to edit, 1 to 6 in turn | `F0 43 1n 08 23 7F F7` | documented; remote reported |
| C7 | EDIT/COMPARE (CHARACTER) | edit mode; in edit, compare with the stored voice; held, then keys, writes the voice name | `F0 43 1n 08 24 7F F7` | documented; remote reported |
| C8 | MEMORY SELECT INTERNAL (−), CARTRIDGE (.) | play mode, internal or cartridge voices | `F0 43 1n 08 25 7F F7`, `… 26 …` | documented; remote reported |
| C9 | FUNCTION (SPACE) | function mode | `F0 43 1n 08 27 7F F7` | documented; remote reported |
| C10 | Keys 1–32 | in play, voices 1–32; in edit, the parameter printed above; in function, the function printed below; in naming, the character at the key's corner; 1–6 in edit turn operators off and on | `F0 43 1n 08 00 7F F7` to `… 1F …`; in play also program change `Cn 00`–`1F` | documented; remote reported |
| C11 | PITCH BEND wheel | pitch bend over the range set in function 3 | pitch bend | documented |
| C12 | MODULATION wheel | LFO depth to pitch, amplitude or EG bias as set in functions 17–20 | CC 1 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play_internal: power
    play_internal --> play_cartridge: MEMORY SELECT CARTRIDGE
    play_cartridge --> play_internal: MEMORY SELECT INTERNAL
    play_internal --> function: FUNCTION
    play_internal --> edit: EDIT/COMPARE
    function --> edit: EDIT/COMPARE
    edit --> function: FUNCTION
    edit --> compare: EDIT/COMPARE
    compare --> edit: EDIT/COMPARE
    edit --> store: STORE held
    store --> play_internal: voice key
    function --> play_internal: MEMORY SELECT INTERNAL
    edit --> play_internal: MEMORY SELECT INTERNAL
    play_internal --> protect: MEMORY PROTECT
    function --> test_entry: 16 held, 32
    test_entry --> test_run: YES
    test_entry --> function: other key
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.internal` | `INTERNAL VOICE` and the voice number and name; the voice number on the LED | (home) | voice 1–32 | documented |
| S2 | `play.cartridge` | `CARTRIDGE VOICE`, number and name | MEMORY SELECT CARTRIDGE | voice 1–32 of the half chosen by the cartridge's switch | documented |
| S3 | `protect.internal` | `MEMORY PROTECT INTERNAL` with ON or OFF | MEMORY PROTECT INTERNAL | internal protect | documented |
| S4 | `protect.cartridge` | `MEMORY PROTECT CARTRIDGE` with ON or OFF | MEMORY PROTECT CARTRIDGE | cartridge protect | documented |
| S5 | `function.tune` | `MASTER TUNE ADJ` | FUNCTION, 1 | master tune with the slider, about 150 cents | documented |
| S6 | `function.polymono` | POLY or MONO | FUNCTION, 2 | poly or mono | documented |
| S7 | `function.bend` | pitch bend RANGE or STEP | FUNCTION, 3 | range 0–12 (key 3), step 0–12 (key 4) | documented |
| S8 | `function.porta` | portamento mode, glissando or time | FUNCTION, 5 | mode (key 5), glissando (6), time 0–99 (7) | documented |
| S9 | `function.midich` | `MIDI CH=` | FUNCTION, 8 | receive channel 1–16 | documented |
| S10 | `function.sysinfo` | `SYS INFO AVAIL` or `UNAVAIL` | FUNCTION, 8, 8 | SysEx on or off | documented |
| S11 | `function.transmit` | `MIDI TRANSMIT ?` | FUNCTION, 8, 8, 8 | YES sends the 32 internal voices | documented |
| S12 | `function.recall` | `EDIT RECALL ?` then `ARE YOU SURE ?` | FUNCTION, 9 | YES, YES brings back the last edit | documented |
| S13 | `function.init` | `VOICE INIT ?` then `ARE YOU SURE ?` | FUNCTION, 10 | YES, YES: an initial voice, then edit | documented |
| S14 | `function.format` | `CARTRIDGE FORM ?` then `ARE YOU SURE ?` | FUNCTION, 11 | YES, YES formats a RAM cartridge | documented |
| S15 | `function.battery` | the battery voltage | FUNCTION, 14 | | documented |
| S16 | `function.save` | `SAVE MEMORY ALL OF MEMORY ?`, `ARE YOU SURE ?`, `UNDER WRITING !` | FUNCTION, 15 | YES, YES: internal voices to the RAM cartridge | documented |
| S17 | `function.load` | `LOAD MEMORY ALL OF MEMORY ?`, `ARE YOU SURE ?` | FUNCTION, 16 | YES, YES: the cartridge into internal memory | documented |
| S18 | `function.controllers` | a controller's range, pitch, amplitude or EG bias | FUNCTION, 17 | modulation wheel (17–20), foot (21–24), breath (25–28), aftertouch (29–32) | documented |
| S19 | `edit` | `ALG n` with the six operator flags and the operator, then the parameter and value | EDIT/COMPARE | the parameter of the key pressed (7–32), the operator (OPERATOR SELECT), operators on or off (1–6) | documented |
| S20 | `compare` | the stored voice, its number flashing | EDIT/COMPARE, EDIT/COMPARE | | documented |
| S21 | `name` | the voice name with a cursor | EDIT/COMPARE, 32 | characters: EDIT/COMPARE (CHARACTER) held with a key | documented |
| S22 | `store` | `MEMORY STORE` and the target | EDIT/COMPARE, STORE+voice key | the voice number to store into | documented |
| S23 | `egcopy` | `EG COPY from OPn to OP?` | EDIT/COMPARE, STORE+1–6 | the operator to copy to | documented |
| S24 | `test.entry` | the version and date, `Test Entry ?` | FUNCTION, 16+32 | | reported ([Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html), [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| S25 | `test.run` | ` TEST ` and the stage name (`1 LEVEL` … `8 CRT RW`) | FUNCTION, 16+32, YES | the stage | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play.internal` | the mode in use at power-off returns; mapped here as play | none | documented |
| M2 | `any` | MEMORY SELECT INTERNAL | `play.internal` | | `F0 43 1n 08 25 7F F7` | documented; remote reported |
| M3 | `any` | MEMORY SELECT CARTRIDGE | `play.cartridge` | a cartridge inserted | `F0 43 1n 08 26 7F F7` | documented; remote reported |
| M4 | `play.*` | 1–32 | `same` | another voice | program change | documented |
| M5 | `any` | MEMORY PROTECT INTERNAL | `protect.internal` | | `F0 43 1n 08 21 7F F7` | documented; remote reported |
| M6 | `any` | MEMORY PROTECT CARTRIDGE | `protect.cartridge` | | `F0 43 1n 08 22 7F F7` | documented; remote reported |
| M7 | `play.*`, `edit` | FUNCTION | `function.tune` | the last function page in use is shown; mapped here as master tune | `F0 43 1n 08 27 7F F7` | documented; remote reported |
| M8 | `function.*` | 1 | `function.tune` | | `F0 43 1n 08 00 7F F7` | documented; remote reported |
| M9 | `function.*` | 2 | `function.polymono` | | `F0 43 1n 08 01 7F F7` | documented; remote reported |
| M10 | `function.*` | 3 | `function.bend` | | `F0 43 1n 08 02 7F F7` | documented; remote reported |
| M11 | `function.*` | 5 | `function.porta` | | `F0 43 1n 08 04 7F F7` | documented; remote reported |
| M12 | `function.*` | 8 | `function.midich` | from another page | `F0 43 1n 08 07 7F F7` | documented; remote reported |
| M13 | `function.midich` | 8 | `function.sysinfo` | | `F0 43 1n 08 07 7F F7` | documented; remote reported |
| M14 | `function.sysinfo` | 8 | `function.transmit` | SYS INFO AVAIL | `F0 43 1n 08 07 7F F7` | documented; remote reported |
| M15 | `function.*` | 9 | `function.recall` | | `F0 43 1n 08 08 7F F7` | documented; remote reported |
| M16 | `function.*` | 10 | `function.init` | | `F0 43 1n 08 09 7F F7` | documented; remote reported |
| M17 | `function.*` | 11 | `function.format` | | `F0 43 1n 08 0A 7F F7` | documented; remote reported |
| M18 | `function.*` | 14 | `function.battery` | | `F0 43 1n 08 0D 7F F7` | documented; remote reported |
| M19 | `function.*` | 15 | `function.save` | | `F0 43 1n 08 0E 7F F7` | documented; remote reported |
| M20 | `function.*` | 16 | `function.load` | | `F0 43 1n 08 0F 7F F7` | documented; remote reported |
| M21 | `function.*` | 17 | `function.controllers` | | `F0 43 1n 08 10 7F F7` | documented; remote reported |
| M22 | `function.init` | YES x2 | `edit` | an initial voice in the edit buffer | `F0 43 1n 08 29 7F F7` twice | documented; remote reported |
| M23 | `play.*`, `function.*` | EDIT/COMPARE | `edit` | | `F0 43 1n 08 24 7F F7` | documented; remote reported |
| M24 | `edit` | EDIT/COMPARE | `compare` | the voice was changed | `F0 43 1n 08 24 7F F7` | documented; remote reported |
| M25 | `compare` | EDIT/COMPARE | `edit` | | `F0 43 1n 08 24 7F F7` | documented; remote reported |
| M26 | `edit` | 32 | `name` | | `F0 43 1n 08 1F 7F F7` | documented; remote reported |
| M27 | `name` | EDIT/COMPARE+1–32 | `same` | writes the key's character and moves the cursor | the EDIT/COMPARE press, the key, then both releases | documented; remote inferred |
| M28 | `edit` | STORE+voice key | `store` | memory protect off; STORE held | the STORE press, then the key | documented; remote inferred |
| M29 | `store` | release STORE | `play.internal` | the voice is written | `F0 43 1n 08 20 00 F7` | documented; remote reported |
| M30 | `edit` | STORE+1–6 | `egcopy` | copies the selected operator's EG to the key's operator | the STORE press, then the key | documented; remote inferred |
| M31 | `egcopy` | release STORE | `edit` | | `F0 43 1n 08 20 00 F7` | inferred |
| M32 | `function.*` | 16+32 | `test.entry` | key 16 held | `F0 43 1n 08 0F 7F F7`, then `… 1F 7F F7` | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| M33 | `test.entry` | YES | `test.run` | | `F0 43 1n 08 29 7F F7` | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| M34 | `test.entry` | NO | `function.tune` | any key but YES leaves; the function page in use returns | `F0 43 1n 08 28 7F F7` | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| M35 | `test.run` | YES to stage 8, then YES | `play.internal` | past stage 8 the program restarts | none | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| M36 | `protect.*` | NO, YES | `same` | protect off, on | `F0 43 1n 08 28 7F F7`, `… 29 …` | documented; remote reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the 32 internal voices to a computer | `function.transmit` | YES | documented |
| T2 | Receive a 32-voice bank | `protect.internal` | NO (protect off), then SYS INFO AVAIL in `function.sysinfo`, then send it | documented |
| T3 | Set the receive channel | `function.midich` | the slider or NO and YES | documented |
| T4 | Save the voices to a RAM cartridge | `function.save` | cartridge protect off first; YES, YES | documented |
| T5 | Load a cartridge into internal memory | `function.load` | internal protect off first; YES, YES | documented |
| T6 | Check the battery | `function.battery` | read the voltage: below 2.2 V it needs a dealer's replacement | documented |
| T7 | Run the test program | `test.entry` | YES; YES steps through the stages | reported ([Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html)) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `function.load` | replaces all 32 internal voices | documented |
| K2 | `function.save` | replaces the RAM cartridge's contents | documented |
| K3 | `function.format` | clears the RAM cartridge to initial voices | documented |
| K4 | M29 | overwrites the target voice | documented |
| K5 | `function.init` | replaces the edit buffer (EDIT RECALL can bring back the last edit) | documented |
| K6 | `test.run` | stages 7 and 8 write and clear the RAM cartridge; the run ends in a restart | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |

## Remote navigation

Keys can be pressed by SysEx: V1.8 takes a function parameter change with a number below 42 as a press or release of
the panel key with that index ([K1](https://wiki.jamtronix.com/dx7/midi-undocumented/index.md#K1), reported:
[ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)). Nothing reads the screen back:
a script can't tell where it is except by what the unit sends. In play mode the DX7 sends program change for a voice
key when SYS INFO is UNAVAIL; in edit and function with SYS INFO AVAIL it sends the parameter of the key pressed as a
parameter change, which tells a script which parameter it is on (documented). To recover, MEMORY SELECT INTERNAL from
any page returns to play (documented).

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `test.run` | MIDI is not serviced while the test program runs, so SysEx key presses stop working | yes, by M32 and M33 | the panel's YES through to stage 8, or a power cycle | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| R2 | a CC 0 sent | the program resets and some function settings, the SYS INFO switch among them perhaps, are cleared | yes | wait for the restart; set SYS INFO again by hand if it was cleared | reported ([VDX7](https://github.com/chiaccona/VDX7)); the SYS INFO part inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which function page FUNCTION returns to, and whether the edit page remembers the last parameter |
| Q2 | Whether the key-press SysEx works in every mode, with memory protect on, and while a key is held |
| Q3 | The screen texts for the controller pages and the battery check |
| Q4 | Everything here is from the manual and others' reading of V1.8, not watched on a unit |
