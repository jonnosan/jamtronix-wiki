# Behringer Virtualizer 3D FX2000: menu map

The front panel of the FX2000. The firmware version is not known (it has not been read). The map is **from the user
manual** (`documented`), with what the manual leaves out marked `inferred`; the preset numbering and the bypass
behaviour were seen on a unit (`measured`). Every page is here; the exact display on entering SETUP is not.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| P1 | PRESET | then the wheel picks one of the 200 presets (I.001–I.100, U.001–U.100) | Program Change, with CC 0 for the bank | documented; measured 30 Nov 2026 (the numbering) |
| P2 | EFFECT | then the wheel picks one of the 71 algorithms | CC 102 | documented |
| P3 | EDIT | switches the four EDIT knobs between their rows: Edit A–D, then Edit E, Edit F, EQ LO, EQ HI; the EDIT LED chain shows which | none (each parameter has its own CC) | documented |
| P4 | EDIT 1 to EDIT 4 (the four EDIT knobs) | edit the row's parameters (CC 103–110); in SETUP, EDIT 1 picks the MIDI pages, EDIT 2 INPUT, EDIT 3 OUTPUT, EDIT 4 CONFIG. Turned a little, a knob shows its parameter's name for about a second | CC 103–110 | documented |
| P5 | MIX/BYPASS | turned: the mix, 0–100%; pushed: bypass, on and off | CC 111; CC 113 | documented |
| P6 | STORE | its LED blinks once a preset is edited; press twice to store over the current preset, or once, pick a user slot with the wheel, then again | CC 112 with STOR on | documented |
| P7 | COMPARE | while edited, holds the stored version for comparison (`COMP`); again to return | none | documented |
| P8 | SETUP | enters and leaves SETUP mode (its red LED under the EDIT knobs) | none | documented |
| P9 | WHEEL (the jog wheel) | sets the value of the page or the selection; with nothing chosen, it picks a preset (a dot shows until it loads, about 1 s later) | none | documented |
| P10 | POWER | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    [*] --> off
    off --> preset
    off --> factory_restore
    factory_restore --> preset
    preset --> effect
    effect --> preset
    preset --> store
    store --> preset
    preset --> compare
    compare --> preset
    preset --> setup
    setup --> midi
    setup --> input
    setup --> output
    setup --> config
    midi --> dump_send
    midi --> dump_receive
    setup --> preset
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset's number or effect name; PRESET lit | (home) | the preset (wheel); parameters (EDIT knobs, mix) | documented |
| S2 | `effect` | the algorithm's name; EFFECT lit | `EFFECT` | the algorithm, 1–71 (wheel) | documented |
| S3 | `store` | the slot number, blinking | `STORE` | the user slot to store to (wheel) | documented |
| S4 | `compare` | `COMP`; COMPARE blinking | `COMPARE` | — (no editing) | documented |
| S5 | `setup` | SETUP LED lit; the first page shown is not stated | `SETUP` | — | documented; inferred (what shows) |
| S6 | `midi.chan` | `CHAN` and 01–16 or `OFF` | `SETUP, EDIT 1` | the MIDI channel | documented |
| S7 | `midi.omni` | `OMNI` and `ON` or `OFF` | `SETUP, EDIT 1, EDIT 1` | omni | documented |
| S8 | `midi.cont` | `CONT` and `OFF`, `RECV`, `SEND` or `BOTH` | `SETUP, EDIT 1 x3` | controller direction | documented |
| S9 | `midi.prgm` | `PRGM` and `OFF`, `RECV`, `SEND` or `BOTH` | `SETUP, EDIT 1 x4` | program change direction | documented |
| S10 | `midi.stor` | `STOR` and `ON` or `OFF` | `SETUP, EDIT 1 x5` | store enable for CC 112 | documented |
| S11 | `midi.dump` | `DUMP` | `SETUP, EDIT 1 x6` | — (the wheel sends the dump) | documented |
| S12 | `midi.dren` | `DR.EN` | `SETUP, EDIT 1 x7` | — (the wheel arms dump receive) | documented |
| S13 | `input` | `MONO` or `STER` | `SETUP, EDIT 2` | input mode | documented |
| S14 | `output` | `EXTN` or `INTN` | `SETUP, EDIT 3` | output mix: external (100% wet) or internal (the mix knob sets it) | documented |
| S15 | `config` | `SER1`, `SER2` or `PARA` | `SETUP, EDIT 4` | how the combinations 61–71 are joined | documented |
| S16 | `dump-send` | `GO` | `SETUP, EDIT 1 x6, WHEEL` | — (the whole memory goes out) | documented |
| S17 | `dump-receive` | `DR.EN` blinking | `SETUP, EDIT 1 x7, WHEEL` | — (waits; stores what arrives) | documented |
| S18 | `factory-restore` | `INIT`, then `R 1` to `R 100` | `power-on: STORE+PRESET` | — (rewrites the user presets) | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| MV1 | `off` | POWER | `preset` | the last preset used comes back | none | documented |
| MV2 | `off` | power-on: STORE+PRESET | `factory-restore` | | none | documented |
| MV3 | `factory-restore` | wait | `preset` | after `R 100` | none | inferred |
| MV4 | `preset` | EFFECT | `effect` | | none | documented |
| MV5 | `effect` | PRESET | `preset` | | none | documented |
| MV6 | `preset`, `effect` | STORE | `store` | the preset has been edited (STORE blinking) | none | documented |
| MV7 | `store` | STORE | `preset` | stores to the slot shown | CC 112 with STOR on | documented |
| MV8 | `store` | wait | `preset` | about 5 s with no input; nothing stored | none | documented |
| MV9 | `preset`, `effect` | COMPARE | `compare` | the preset has been edited | none | documented |
| MV10 | `compare` | COMPARE | back | | none | documented |
| MV11 | `preset`, `effect` | SETUP | `setup` | | none | documented |
| MV12 | `setup`, `midi.*`, `input`, `output`, `config` | SETUP | `preset` | leaves SETUP | none | documented; inferred (where it returns) |
| MV13 | `setup`, `input`, `output`, `config` | EDIT 1 | `midi.chan` | | none | documented; inferred (that CHAN comes first from here) |
| MV14 | `midi.*` | EDIT 1 | next | turned clockwise | none | documented (the page order); inferred (the direction) |
| MV15 | `midi.*` | EDIT 1 back | prev | turned anticlockwise | none | inferred |
| MV16 | `setup`, `midi.*`, `output`, `config` | EDIT 2 | `input` | | none | documented |
| MV17 | `setup`, `midi.*`, `input`, `config` | EDIT 3 | `output` | | none | documented |
| MV18 | `setup`, `midi.*`, `input`, `output` | EDIT 4 | `config` | | none | documented |
| MV19 | `midi.dump` | WHEEL | `dump-send` | | none | documented |
| MV20 | `dump-send` | wait | `midi.dump` | the dump has gone out | none | inferred |
| MV21 | `midi.dren` | WHEEL | `dump-receive` | | none | documented |
| MV22 | `dump-receive` | WHEEL | `midi.dren` | `----` shows; receiving stops | none | documented |
| MV23 | `preset`, `effect` | MIX/BYPASS push | same | bypass on or off; kept across program changes | CC 113 | documented; measured 30 Nov 2026 (kept) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | back up the whole unit over MIDI | `midi.dump` | start recording on the sequencer, turn the wheel | documented |
| T2 | load a backup | `midi.dren` | turn the wheel until it blinks, then play the dump in | documented |
| T3 | use it on a mixer's aux send and return | `output` | set `EXTN`; the output is then all effect | documented |
| T4 | feed it from one mono send | `input` | set `MONO` and use input 1 | documented |
| T5 | choose how a combination's two effects join | `config` | `SER1`, `SER2` or `PARA` | documented |
| T6 | store presets from a computer by CC 112 | `midi.stor` | set `ON`; it goes back to `OFF` at the next power-on | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `factory-restore`, MV2 | every user preset is rewritten with the factory ones | documented |
| TC2 | `dump-receive` | an incoming dump overwrites all presets and settings as it arrives, without asking | documented |
| TC3 | `midi.stor` | with `ON`, any CC 112 that arrives stores the current settings over a user preset, without asking | documented |
| TC4 | `store`, MV7 | stores over the user preset shown; STORE twice from an edited preset overwrites the current one | documented |
| TC5 | MV23 | with OUTPUT = `EXTN`, bypass gives silence, not the dry signal | measured 28 and 30 Nov 2026 |

## Remote navigation

**No.** No documented message presses a key, turns the wheel or reads the display, and nothing undocumented is known
([midi-undocumented.md](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md)). A script doesn't need to navigate for most work, though: every preset
parameter and four of the SETUP settings (input mode CC 115, output mix CC 116, combination mode CC 114, bypass CC 113)
have their own controller, and a program change picks a preset. What it can't reach is the MIDI pages themselves
(channel, omni, directions, store enable), the dump pages and the factory restore. There is no way to read back where
the panel is.

## Open questions

- What the display shows on entering SETUP, and whether EDIT 1 starts the MIDI pages at `CHAN` or at the page last used.
- Which way EDIT 1 steps through the MIDI pages, and whether it wraps.
- Everything here except the preset numbering and bypass comes from the manual, not from watching a unit.
