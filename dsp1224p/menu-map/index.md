# Behringer Modulizer Pro DSP1224P: menu map

From the predecessor's manual, Behringer's [DSP1200P user's manual](https://www.deepsonic.ch/deep/docs_manuals/behringer_dsp1200p_rev_d_manual.pdf)
(version 1.0, November 1998), because the DSP1224P's own manual was not found in a readable copy. The DSP1224P has the
same 24 effects and 100 presets by its [specification sheet](https://archive.org/details/manualsbase-id-119784)
(documented), so the panel is very probably the same (inferred). Every row is documented for the DSP1200P and
inferred for the DSP1224P. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | EFFECT | the wheel picks one of the 24 effects; the parameters return to their defaults | CC 50 | documented (DSP1200P); inferred (DSP1224P) |
| C2 | VARIATION | the effect's main parameter set | CC 51 | documented (DSP1200P); inferred (DSP1224P) |
| C3 | EDIT A, B, C, D | the effect's further parameters | CC 52–55 | documented (DSP1200P); inferred (DSP1224P) |
| C4 | EDIT A + EDIT C | with the LFO speed at 0, the fixed modulation position | CC 56 | documented (DSP1200P); inferred (DSP1224P) |
| C5 | EQ LO, EQ HI | low and high EQ; both together, the mix page | CC 57, 58 | documented (DSP1200P); inferred (DSP1224P) |
| C6 | IN/OUT | bypass, or mute in external mix; steps through the MIDI menu | CC 61 | documented (DSP1200P); inferred (DSP1224P) |
| C7 | STORE | starts a store, then stores; starts a dump | CC 60; program change | documented (DSP1200P); inferred (DSP1224P) |
| C8 | Jog wheel | presets, values | none | documented (DSP1200P); inferred (DSP1224P) |
| C9 | POWER | on and off | none | documented (DSP1200P); inferred (DSP1224P) |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    off --> reset: power-on with EFFECT+STORE
    reset --> preset
    preset --> param: a parameter key
    preset --> store: STORE
    store --> preset: STORE
    preset --> mix: EQ LO+EQ HI
    preset --> midi: IN/OUT+STORE
    midi --> preset: IN/OUT on the last page
    midi --> receive: STORE on d1
    midi --> sending: STORE on d2
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number 1–100 (a dot while a new one loads) | (home) | the preset (wheel) | documented (DSP1200P); inferred (DSP1224P) |
| S2 | `param` | a value, with plus or minus while it changes | EFFECT | effect, variation, edits, EQ, by the key pressed | documented (DSP1200P); inferred (DSP1224P) |
| S3 | `store` | the preset number flashing | STORE | the destination preset (wheel) | documented (DSP1200P); inferred (DSP1224P) |
| S4 | `mix` | two dashes (external) or 0–100 (internal) | EQ LO+EQ HI | the mix; both EQ keys about a second to toggle | documented (DSP1200P); inferred (DSP1224P) |
| S5 | `midi.channel` | `c` and 1–16 or `-` | IN/OUT+STORE | channel | documented (DSP1200P); inferred (DSP1224P) |
| S6 | `midi.omni` | `O` and 0 or 1 | IN/OUT+STORE, IN/OUT | omni | documented (DSP1200P); inferred (DSP1224P) |
| S7 | `midi.controller` | `C` and 0–3 | IN/OUT+STORE, IN/OUT x2 | controller mode | documented (DSP1200P); inferred (DSP1224P) |
| S8 | `midi.program` | `P` and 0–3 | IN/OUT+STORE, IN/OUT x3 | program-change mode | documented (DSP1200P); inferred (DSP1224P) |
| S9 | `midi.store-enable` | `S` and 0 or 1 | IN/OUT+STORE, IN/OUT x4 | whether CC 60 may store | documented (DSP1200P); inferred (DSP1224P) |
| S10 | `midi.dump` | `d` and 0, 1 or 2 | IN/OUT+STORE, IN/OUT x5 | off, receive, send | documented (DSP1200P); inferred (DSP1224P) |
| S11 | `receive` | flashing dots while it waits | IN/OUT+STORE, IN/OUT x5, STORE | | documented (DSP1200P); inferred (DSP1224P) |
| S12 | `sending` | the dump going out; audio off | IN/OUT+STORE, IN/OUT x5, STORE | | documented (DSP1200P); inferred (DSP1224P) |
| S13 | `reset` | the preset numbers counting up | power-on: EFFECT+STORE | | documented (DSP1200P); inferred (DSP1224P) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `preset` | the last preset | none | documented (DSP1200P); inferred (DSP1224P) |
| M2 | `off` | power-on: EFFECT+STORE | `reset` | held about a second after switch-on | none | documented (DSP1200P); inferred (DSP1224P) |
| M3 | `reset` | (all presets rewritten) | `preset` | | none | inferred |
| M4 | `preset` | EFFECT | `param` | also VARIATION, EDIT A–D, EQ LO, EQ HI | the matching CC | documented (DSP1200P); inferred (DSP1224P) |
| M5 | `preset` | STORE | `store` | | none | documented (DSP1200P); inferred (DSP1224P) |
| M6 | `param` | STORE | `store` | | none | documented (DSP1200P); inferred (DSP1224P) |
| M7 | `store` | STORE | `preset` | stores to the flashing number | CC 60 | documented (DSP1200P); inferred (DSP1224P) |
| M8 | `preset` | EQ LO+EQ HI | `mix` | | CC 59, 62 | documented (DSP1200P); inferred (DSP1224P) |
| M9 | `mix` | EFFECT | `preset` | another key leaves | none | inferred |
| M10 | `preset` | IN/OUT+STORE | `midi.channel` | held about 2 s | none | documented (DSP1200P); inferred (DSP1224P) |
| M11 | `midi.*` | IN/OUT | next | | none | documented (DSP1200P); inferred (DSP1224P) |
| M12 | `midi.dump` | IN/OUT | `preset` | leaves the MIDI menu | none | documented (DSP1200P); inferred (DSP1224P) |
| M13 | `midi.*` | EFFECT | `preset` | any other key leaves the menu | none | documented (DSP1200P); inferred (DSP1224P) |
| M14 | `midi.dump` | STORE | `receive` | the page shows 1 | none | documented (DSP1200P); inferred (DSP1224P) |
| M15 | `midi.dump` | STORE | `sending` | the page shows 2 | none | documented (DSP1200P); inferred (DSP1224P) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `midi.dump` | set 2, start the recorder, STORE | documented (DSP1200P); inferred (DSP1224P) |
| T2 | Restore a backup | `midi.dump` | set 1, STORE, play the dump | documented (DSP1200P); inferred (DSP1224P) |
| T3 | Let a sequencer store presets | `midi.store-enable` | set 1; it clears at power-off | documented (DSP1200P); inferred (DSP1224P) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `receive` | a received dump replaces the presets and settings ([X5](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X5)) | documented (DSP1200P); code |
| TC2 | `midi.store-enable` | with 1 set, any store controller on the channel overwrites a preset | documented (DSP1200P); inferred (DSP1224P) |
| TC3 | `reset` | every preset returns to its default | documented (DSP1200P); inferred (DSP1224P) |
| TC4 | M7 | overwrites the chosen preset | documented (DSP1200P); inferred (DSP1224P) |

## Remote navigation

No. MIDI controllers set every preset parameter and a store controller stores, so a script can do the work without
the panel, but it cannot press keys or read the display (documented for the DSP1200P; inferred here).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the DSP1224P's panel and MIDI menu are exactly the DSP1200P's |
| Q2 | How the unit ends `receive` and `sending` |
