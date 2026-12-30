# Roland Alpha Juno-1 and Alpha Juno-2: menu map

For Roland's program as the [HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf) describes it (the
JU-1 under another name; the JU-2 adds the cartridge group, inferred to work the same way): tone selection, tone modify,
edit, naming, writing, the tune/function and MIDI pages, key transpose, chord memory and data transfer, and the
service-note power-on modes from the [JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985).
From the documents (read by OCR); nothing was watched on a unit. Most states show a 16-character line; parameters are
chosen with the alpha dial, so each edit mode is one state here.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Alpha dial | changes the value or parameter of the current state | IPR, when editing | documented |
| C2 | OCT TRANSPOSE DOWN, NORMAL | the keyboard an octave down, or back | none | documented |
| C3 | VOLUME slider | output level; MIDI volume works within it | `Bn 07` | documented |
| C4 | PORTAMENTO | portamento on or off | `Bn 41` | documented |
| C5 | CHORD MEMORY | chord memory on or off; with WRITE records the held chord | none | documented |
| C6 | Pitch bender / modulation lever | sideways bend, forward modulation | `En`, `Bn 01` | documented |
| C7 | DATA TRANSFER | held with a NUMBER button: bulk dump, bulk load, tape save, verify, load | none | documented |
| C8 | TUNE/FUNCTION | steps the six tune/function pages | none | documented |
| C9 | KEY TRANSPOSE | held with a key: transposes the keyboard; again turns it off | none | documented |
| C10 | MIDI | steps the eleven MIDI function pages | none | documented |
| C11 | TONE MODIFY: MOD RATE, MOD DEPTH, BRILLIANCE, ENV TIME | the dial then changes that aspect of the current tone | IPR parameter 48 is sent | documented |
| C12 | PARAMETER SELECT | edit: the dial chooses a parameter | none | documented |
| C13 | VALUE | edit: the dial changes the value | IPR | documented |
| C14 | NAME | naming: steps the cursor; the dial chooses the character | none | documented |
| C15 | WRITE | held with BANK and NUMBER: writes the tone; with TUNE/FUNCTION, MIDI or CHORD MEMORY: writes those | none | documented |
| C16 | GROUP: PRESET, MEMORY (JU-2 also CARTRIDGE) | the tone group | program change 64–127 preset, 0–63 memory | documented; the CARTRIDGE button reported ([Reverb listing 99665811](https://reverb.com/item/99665811)) |
| C17 | BANK 1–8 | the tone bank | program change | documented |
| C18 | NUMBER 1–8 | the tone number; with DATA TRANSFER, 1 bulk dump, 2 bulk load, 3 tape save, 4 verify, 5 tape load | program change | documented |
| C19 | Memory protect switch (rear) | off to write or load | none | documented |
| C20 | Power switch (rear) | with keys held: the power-on modes | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> service: power-on with key pairs
    play --> modify: a TONE MODIFY button
    play --> edit: PARAMETER SELECT
    edit --> name: NAME
    play --> function: TUNE/FUNCTION
    play --> midi: MIDI
    play --> transfer: DATA TRANSFER and a NUMBER
    transfer --> play: when done
    modify --> play: a tone chosen
    edit --> play: a tone chosen
    function --> play: a tone chosen
    midi --> play: a tone chosen
    play --> write: WRITE held
    write --> play: BANK and NUMBER
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the group, bank and number (`P-11`, `M-11`) and the tone name | (home) | tone, octave, portamento, chord memory | documented |
| S2 | `modify` | the tone-modify aspect and its value | MOD RATE | the aspect of the button pressed | documented |
| S3 | `edit.param` | a parameter's number, name and value | PARAMETER SELECT | which parameter | documented |
| S4 | `edit.value` | the parameter, its old and new value | PARAMETER SELECT, VALUE | the value | documented |
| S5 | `name` | the tone name with a cursor | PARAMETER SELECT, NAME | characters | documented |
| S6 | `write` | the source tone and the flashing destination | WRITE | destination bank and number | documented |
| S7 | `function.tune` | `TUNE` and the pitch, A4 430–454 Hz, with flat and sharp marks | TUNE/FUNCTION | tuning | documented |
| S8 | `function.modsens` | modulation sensitivity 0–127 | TUNE/FUNCTION x2 | | documented |
| S9 | `function.porta` | portamento time 0–127 | TUNE/FUNCTION x3 | | documented |
| S10 | `function.bend` | `PRESET BEND`: the presets' bend range 0–12 | TUNE/FUNCTION x4 | | documented |
| S11 | `function.foot` | `FOOT CNT`: volume, aftertouch or dynamics | TUNE/FUNCTION x5 | | documented |
| S12 | `function.pedal` | `PEDAL SW`: program shift, portamento or chord memory | TUNE/FUNCTION x6 | | documented |
| S13 | `midi.channel` | `MIDI CH` 1–16 | MIDI | channel | documented |
| S14 | `midi.omni` | `MIDI OMNI` | MIDI x2 | | documented |
| S15 | `midi.local` | `MIDI LOCAL` | MIDI x3 | | documented |
| S16 | `midi.after` | MIDI aftertouch | MIDI x4 | | documented |
| S17 | `midi.bender` | MIDI bender | MIDI x5 | | documented |
| S18 | `midi.excl` | `MIDI EXCL` | MIDI x6 | SysEx on or off | documented |
| S19 | `midi.hold` | MIDI hold | MIDI x7 | | documented |
| S20 | `midi.mod` | MIDI modulation | MIDI x8 | | documented |
| S21 | `midi.progc` | `MIDI PROG C` | MIDI x9 | | documented |
| S22 | `midi.volume` | MIDI volume | MIDI x10 | | documented |
| S23 | `midi.porta` | MIDI portamento | MIDI x11 | | documented |
| S25 | `transfer.dump` | bulk dump to MIDI, then its end message | DATA TRANSFER+NUMBER 1 | | documented |
| S26 | `transfer.load` | waiting for a bulk load | DATA TRANSFER+NUMBER 2 | | documented |
| S27 | `transfer.tape` | tape save, verify or load in progress | DATA TRANSFER+NUMBER 3 | | documented |
| S28 | `service.ramcheck` | `RAM CHECK OK!!` or `RAM wr/rd ERR!!`; MIDI toggles every LCD segment | power-on: OCT TRANSPOSE DOWN+MIDI | | documented |
| S29 | `service.init` | `Initlz Funct ram` | power-on: PORTAMENTO+DATA TRANSFER | | documented |
| S30 | `service.copy` | `Copy Prest > Memry` | power-on: PORTAMENTO+KEY TRANSPOSE | | documented |
| S31 | `service.test` | `$ADJ/INS MODE!!` | power-on: OCT TRANSPOSE DOWN+TUNE/FUNCTION | the four test switches | documented |
| S32 | `service.version` | the version and a date, briefly | power-on: PORTAMENTO+MOD RATE | | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | | none | documented |
| M2 | `off` | power-on: OCT TRANSPOSE DOWN+MIDI | `service.ramcheck` | | none | documented |
| M3 | `off` | power-on: PORTAMENTO+DATA TRANSFER | `service.init` | memory protect off | none | documented |
| M4 | `off` | power-on: PORTAMENTO+KEY TRANSPOSE | `service.copy` | memory protect off | none | documented |
| M5 | `off` | power-on: OCT TRANSPOSE DOWN+TUNE/FUNCTION | `service.test` | | none | documented |
| M6 | `off` | power-on: PORTAMENTO+MOD RATE | `service.version` | | none | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| M7 | `service.version` | wait | `play` | | none | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| M8 | `play` | MOD RATE | `modify` | likewise MOD DEPTH, BRILLIANCE, ENV TIME | IPR 48 sent | documented |
| M9 | `play` | PARAMETER SELECT | `edit.param` | | none | documented |
| M10 | `edit.param` | VALUE | `edit.value` | | none | documented |
| M11 | `edit.value` | PARAMETER SELECT | `edit.param` | | none | documented |
| M12 | `edit.*` | NAME | `name` | | none | documented |
| M13 | `play` | WRITE | `write` | held | none | documented |
| M14 | `edit.*` | WRITE | `write` | held | none | documented |
| M15 | `write` | BANK | `play` | with NUMBER, WRITE held, memory protect off: writes the tone | none | documented |
| M16 | `play` | TUNE/FUNCTION | `function.tune` | | none | documented |
| M17 | `function.*` | TUNE/FUNCTION | `next, wraps` | | none | documented |
| M18 | `play` | MIDI | `midi.channel` | | none | documented |
| M19 | `midi.*` | MIDI | `next` | | none | documented |
| M20 | `function.*` | WRITE+TUNE/FUNCTION | `same` | writes the tune/function settings | none | documented |
| M21 | `midi.*` | WRITE+MIDI | `same` | writes the MIDI settings | none | documented |
| M23 | `play` | DATA TRANSFER+NUMBER 1 | `transfer.dump` | | none | documented |
| M24 | `play` | DATA TRANSFER+NUMBER 2 | `transfer.load` | memory protect off | none | documented |
| M25 | `play` | DATA TRANSFER+NUMBER 3 | `transfer.tape` | likewise NUMBER 4 verify, 5 load | none | documented |
| M26 | `transfer.*` | wait | `play` | the transfer ends | none | inferred |
| M27 | `modify` | BANK | `play` | or NUMBER or GROUP: another tone | program change | inferred |
| M28 | `edit.*` | BANK | `play` | or NUMBER or GROUP; the edit is lost unless written | program change | inferred |
| M29 | `function.*` | BANK | `play` | or NUMBER or GROUP | program change | inferred |
| M30 | `midi.*` | BANK | `play` | or NUMBER or GROUP | program change | inferred |
| M31 | `name` | BANK | `play` | or NUMBER or GROUP | program change | inferred |
| M32 | `play` | KEY TRANSPOSE+a key | `same` | transposes; KEY TRANSPOSE again clears | none | documented |
| M33 | `play` | CHORD MEMORY+WRITE | `same` | records the held chord | none | documented |
| M34 | `play` | BANK | `same` | or NUMBER or GROUP: another tone | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the memory tones to a computer | `transfer.dump` | record MIDI OUT; EXCL not needed | documented |
| T2 | Load tones from a computer | `transfer.load` | memory protect off; send the dump slowly | documented; slow sending reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#error)) |
| T3 | Enable SysEx editing | `midi.excl` | the dial to ON, then WRITE+MIDI | documented |
| T4 | Read the program version | `service.version` | read the LCD | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| T5 | Restore the factory tones to memory | `service.copy` | none: it is done at power-on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `service.copy` | the 64 memory tones are overwritten by the presets | documented |
| K2 | `service.init` | the tune/function and MIDI settings go to defaults | documented |
| K3 | M15 | overwrites the tone at the destination | documented |
| K4 | `transfer.load` | a received dump overwrites the memory tones | documented |

## Remote navigation

No: no MIDI message presses a key or returns the display, by Roland's documents; IPR and APR set every tone parameter
directly. A script can read where the unit is only from the APR it sends when the tone changes.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact display texts of the tone-modify, transfer and test-mode pages, which the scanned manual shows only as pictures |
| Q2 | Whether each move back to `play` (M27–M31) happens as inferred |
| Q3 | The JU-2's cartridge group and any cartridge save or load page |
