# Roland Juno-106: menu map

For Roland's program as the owner's manual and the service notes (first edition, July 1984) describe it: patch play,
manual, editing, writing and copying, the transpose and MIDI channel functions, the tape functions and the service
test mode. The Juno-106 has no menus: every sound parameter has its own slider or switch, and the two-digit display
shows the patch, the channel, the key or a tape message. Complete for the documents; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | LFO RATE, DELAY TIME (sliders) | LFO speed; time before the LFO starts | `F0 41 32 0n 00`/`01 vv F7` | documented |
| C2 | DCO RANGE 16', 8', 4' (buttons with lights) | octave of the DCO | `32`, parameter `10` bits 0–2 | documented |
| C3 | DCO LFO, PWM (sliders) and the PWM LFO/MAN switch | vibrato depth; pulse width or its modulation depth; whether the LFO or the slider sets the width | `32`, parameters `02`, `03`; `11` bit 0 | documented |
| C4 | DCO pulse and sawtooth (buttons with lights) | each wave on or off | `32`, parameter `10` bits 3, 4 | documented |
| C5 | DCO SUB, NOISE (sliders) | sub oscillator and noise levels | `32`, parameters `0F`, `04` | documented |
| C6 | HPF FREQ (slider, four positions) | high-pass filter 0–3 | `32`, parameter `11` bits 3–4 | documented |
| C7 | VCF FREQ, RES, ENV, LFO, KYBD (sliders) and the polarity switch | cutoff, resonance, envelope, LFO and key-follow depths; envelope normal or inverted | `32`, parameters `05`–`09`; `11` bit 1 | documented |
| C8 | VCA ENV/GATE switch, LEVEL (slider) | amplifier by the envelope or the gate; level | `32`, parameter `11` bit 2; `0A` | documented |
| C9 | ENV A, D, S, R (sliders) | the envelope | `32`, parameters `0B`–`0E` | documented |
| C10 | CHORUS OFF, I, II (buttons, lights on I and II) | chorus mode | `32`, parameter `10` bits 5, 6 | documented |
| C11 | KEY TRANSPOSE (button with light) | held with a key: transpose to that key; held at power-on: the test mode | none | documented |
| C12 | POLY 1, POLY 2 (assign mode buttons with lights) | voice assignment; in the test mode, unison, non-rotary or rotary | none | documented |
| C13 | MIDI CH | shows the channel; held with a BANK or PATCH button sets it; pressed alone it also clears stuck notes, bend and vibrato from MIDI | none | documented |
| C14 | SELECT (bank group, lights GROUP A and B) | group A or B | program change, function II and III | documented |
| C15 | BANK 1–8 | bank; channels 1–8 with MIDI CH held | program change | documented |
| C16 | PATCH NUMBER 1–8 | patch; channels 9–16 with MIDI CH held | program change | documented |
| C17 | MANUAL | the panel as it stands, not a patch; also stops a tape operation | none; it sends `F0 41 31 …` | documented |
| C18 | WRITE | held with BANK and PATCH: write or copy into that place | none | documented |
| C19 | SAVE, VERIFY, LOAD (buttons with lights) | tape functions for the bank group | none | documented |
| C20 | Display (two digits) | patch number, channel, key, `--` for manual, `E-` for a tape error; dots while editing | none | documented |
| C21 | VOLUME (knob) | output level | none | documented |
| C22 | PORTAMENTO (knob) and portamento switch | glide time; on or off | none | documented |
| C23 | Bender DCO, VCF, LFO (sliders) | bend depth to pitch and filter; depth of the LFO from pushing the lever | none | documented |
| C24 | Bender lever | left and right bend; pushed away, LFO modulation (LFO TRIG) | pitch bend; modulation | documented |
| C25 | MEMORY PROTECT (rear) | on: memory can't be written | none | documented |
| C26 | MIDI FUNCTION I, II, III (rear) | which messages are sent and received ([N2](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#N2)) | none | documented |
| C27 | TUNE (rear knob) | master tune ±50 cents | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> test: power-on with KEY TRANSPOSE
    play --> edit: move a control
    edit --> play: BANK or PATCH
    play --> manual: MANUAL
    manual --> play: BANK or PATCH
    play --> write: hold WRITE
    edit --> write: hold WRITE
    manual --> write: hold WRITE
    write --> play: BANK and PATCH
    play --> transpose: hold KEY TRANSPOSE
    transpose --> play: release
    play --> midich: hold MIDI CH
    midich --> play: release
    play --> tape: SAVE, VERIFY or LOAD
    tape --> play: done, or MANUAL
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S2 | `play` | the group light and a patch number such as `13` | (home) | patch, by group, bank and patch number | documented |
| S3 | `edit` | the patch number with its two dots lit | a slider or switch under the red line | the sound; the stored patch is unchanged | documented |
| S4 | `manual` | `--` | MANUAL | the sound, as the panel stands | documented |
| S5 | `write` | the patch number while WRITE is held | WRITE | the destination | documented |
| S6 | `transpose` | the current key, A to G (a minus sign for down) | KEY TRANSPOSE | the key, by a key on the keyboard | documented |
| S7 | `midich` | the MIDI channel, 1 to 16 | MIDI CH | the channel, by a BANK or PATCH button | documented |
| S8 | `tape.save` | SAVE light, display dark | SAVE | | documented |
| S9 | `tape.verify` | VERIFY light, display dark | VERIFY | | documented |
| S10 | `tape.load` | LOAD light, display dark | LOAD | | documented |
| S11 | `test` | a test sign in the display | power-on: KEY TRANSPOSE | adjustment settings, by BANK ([T5](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#T5)) | documented (service notes) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `play` | group A, channel 1 | none | documented |
| M2 | `off` | power-on: KEY TRANSPOSE | `test` | | none | documented (service notes) |
| M3 | `play` | a slider or switch under the red line | `edit` | | `F0 41 32 0n pp vv F7`, function III | documented |
| M4 | `play`, `edit` | BANK, PATCH NUMBER | `play` | another patch; SELECT first for the other group | program change, function II and III | documented |
| M5 | `manual` | BANK, PATCH NUMBER | `play` | | program change | documented |
| M6 | `play`, `edit` | MANUAL | `manual` | | none | documented |
| M7 | `play`, `edit`, `manual` | WRITE | `write` | held | none | documented |
| M8 | `write` | BANK+PATCH NUMBER | `play` | in either order, SELECT first for the other group; writes or copies, when protect is off | none | documented |
| M9 | `play` | KEY TRANSPOSE | `transpose` | held | none | documented |
| M10 | `transpose` | a key | `play` | transposed; middle C returns to C | none | documented |
| M11 | `play` | MIDI CH | `midich` | held | none | documented |
| M12 | `midich` | BANK or PATCH NUMBER | `play` | the new channel | none | documented |
| M13 | `play` | SAVE | `tape.save` | pilot tone 4–5 s, then the data, twice | none | documented |
| M14 | `play` | VERIFY | `tape.verify` | | none | documented |
| M15 | `play` | LOAD | `tape.load` | protect off; press before the pilot tone ends | none | documented |
| M16 | `tape.*` | wait | `play` | finished: the light goes out and `--` shows | none | documented |
| M17 | `tape.*` | MANUAL | `manual` | stops the transfer | none | documented |
| M18 | `test` | BANK 1–8 | `same` | loads that adjustment's settings | none | documented (service notes) |
| M19 | `test` | POLY 1, POLY 2 | `same` | unison, non-rotary, rotary | none | documented (service notes) |
| M20 | `test` | MIDI CH | `same` | D/A output to 0 V; a key releases it | none | documented (service notes) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store an edited sound | `edit` | protect off, hold WRITE, press BANK and PATCH, protect on | documented |
| T2 | Copy a patch | `play` | choose it, then hold WRITE and press the destination's BANK and PATCH | documented |
| T3 | Back up a bank group | `tape.save` | recorder recording; then `tape.verify` | documented |
| T4 | Set the MIDI channel | `midich` | BANK 1–8 for channels 1–8, PATCH 1–8 for 9–16 | documented |
| T5 | Let a computer edit the sound | `play` | MIDI FUNCTION to III; every slider and switch then sends and takes `32` messages | documented |
| T6 | Adjust the voices | `test` | the service notes' adjustment steps | documented (service notes) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `tape.load` | replaces all 64 patches of the bank group | documented |
| K2 | M8 | overwrites the patch at the destination | documented |

## Remote navigation

No: no MIDI message presses a button or reads the display. With the function switch on III the whole sound can be set
by `32` messages and a patch chosen by program change, which is most of what the panel does; writing, tape, channel
and transpose need hands.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the display shows in the test mode, and how to leave it other than by switching off |
| Q2 | Whether pressing MANUAL a second time does anything |
