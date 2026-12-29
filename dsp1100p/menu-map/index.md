# Behringer Feedback Destroyer Pro DSP1100P: menu map

For the software described in the [user's manual](https://archive.org/details/manual_DSP1100P_OM_BEHRINGER_EN), version 1.0 of October 1998.
Complete: the preset page, the filter keys, the sensitivity page, the store page, the six-page MIDI menu and the
power-on reset. Every row is from the manual. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | FILTER SELECT | the wheel picks filter 1–12 | CC 10 | documented |
| C2 | FILTER MODE | the wheel picks OF, PA, AU or SI for the selected filter; held about 2 s, turns an automatic filter into a parametric one at the same frequency | CC 11 | documented |
| C3 | FILTER MODE + GAIN | held about a second (the text also says 2 s): the feedback threshold, −3 to −9 dB | CC 17 | documented |
| C4 | ENGINE L, ENGINE R | edit one channel; both together, couple, copying the side pressed first to the other | CC 12 | documented |
| C5 | FREQUENCY, FINE, BANDWIDTH, GAIN | the selected filter's values, in parametric mode only | CC 13–16 | documented |
| C6 | IN/OUT | short: bypass the parametric filters; held about 2 s: total bypass; steps forward through the MIDI menu | CC 19 | documented |
| C7 | STORE | starts a store, then stores; steps back through the MIDI menu; starts a dump | CC 18; program change | documented |
| C8 | Jog wheel | presets, values | none | documented |
| C9 | POWER | on and off | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    off --> reset: power-on with FILTER SELECT+STORE
    reset --> preset
    preset --> param: a filter key
    param --> preset: STORE twice
    preset --> store: STORE
    store --> preset: STORE
    preset --> midi: IN/OUT+STORE
    midi --> preset: IN/OUT on the last page
    midi --> receive: STORE on d1
    midi --> sending: STORE on d2
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number 1–10, or `--` for the default (a dot while a new one loads) | (home) | the preset (wheel) | documented |
| S2 | `param` | a value with its unit indicator, the filter LEDs | FILTER SELECT | filter, mode, engine, frequency, fine, bandwidth, gain, by the key pressed | documented |
| S3 | `sensitivity` | −3 to −9 | FILTER MODE+GAIN | the feedback threshold | documented |
| S4 | `store` | the preset number flashing | STORE | the destination preset (wheel) | documented |
| S5 | `midi.channel` | `c` and 1–16 or `-` | IN/OUT+STORE | channel | documented |
| S6 | `midi.omni` | `O` and 0 or 1 | IN/OUT+STORE, IN/OUT | omni | documented |
| S7 | `midi.controller` | `C` and 0–4 | IN/OUT+STORE, IN/OUT x2 | controller mode | documented |
| S8 | `midi.program` | `P` and 0–3 | IN/OUT+STORE, IN/OUT x3 | program-change mode | documented |
| S9 | `midi.store-enable` | `S` and 0 or 1 | IN/OUT+STORE, IN/OUT x4 | whether CC 18 may store | documented |
| S10 | `midi.dump` | `d` and 0, 1 or 2 | IN/OUT+STORE, IN/OUT x5 | off, receive, send | documented |
| S11 | `receive` | flashing dots while it waits; the IN/OUT LED flashes as data arrives | IN/OUT+STORE, IN/OUT x5, STORE | | documented |
| S12 | `sending` | the dump going out; audio off | IN/OUT+STORE, IN/OUT x5, STORE | | documented |
| S13 | `reset` | the preset numbers counting up | power-on: FILTER SELECT+STORE | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `preset` | the last preset | none | documented |
| M2 | `off` | power-on: FILTER SELECT+STORE | `reset` | held about a second after switch-on | none | documented |
| M3 | `reset` | (all presets rewritten) | `preset` | | none | inferred |
| M4 | `preset` | FILTER SELECT | `param` | also FILTER MODE, ENGINE, FREQUENCY, FINE, BANDWIDTH, GAIN | the matching CC | documented |
| M5 | `preset` | FILTER MODE+GAIN | `sensitivity` | | CC 17 | documented |
| M6 | `preset` | STORE | `store` | | none | documented |
| M7 | `param` | STORE | `store` | the STORE LED flashes after an edit | none | documented |
| M8 | `store` | STORE | `preset` | stores to the flashing number | CC 18 | documented |
| M9 | `preset` | IN/OUT+STORE | `midi.channel` | held about 2 s | none | documented |
| M10 | `midi.*` | IN/OUT | next | | none | documented |
| M11 | `midi.omni`, `midi.controller`, `midi.program`, `midi.store-enable`, `midi.dump` | STORE | prev | | none | documented |
| M12 | `midi.dump` | IN/OUT | `preset` | leaves the MIDI menu | none | documented |
| M13 | `midi.*` | FILTER SELECT | `preset` | any other key leaves the menu | none | documented |
| M14 | `midi.dump` | STORE | `receive` | the page shows 1 | none | documented |
| M15 | `midi.dump` | STORE | `sending` | the page shows 2 | none | documented |
| M16 | `preset` | IN/OUT | same | bypass; held 2 s total bypass | CC 19 | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `midi.dump` | set 2, start the recorder, STORE | documented |
| T2 | Restore a backup | `midi.dump` | set 1, play the dump | documented |
| T3 | Let a sequencer store presets | `midi.store-enable` | set 1; it clears at power-off | documented |
| T4 | Set one filter by MIDI | — | CC 12 engine, CC 10 filter, CC 11 = 1 (parametric), then CCs 13–16 | documented; inferred (the order) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| TC1 | `receive` | a received dump replaces the memory; on the DSP1000P nothing checks it | documented; inferred (no check) |
| TC2 | `midi.store-enable` | with 1 set, any CC 18 on the channel overwrites a preset | documented |
| TC3 | `reset` | every preset returns to its factory setting | documented |
| TC4 | M8 | overwrites the chosen preset | documented |
| TC5 | M16 | total bypass also stops the automatic filters, so held feedback can return | documented |

## Remote navigation

No. MIDI controllers set every filter parameter and CC 18 stores, so a script can do the work without the panel, but
it cannot press keys or read the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the unit ends `receive` and `sending` |
| Q2 | What STORE does on `midi.channel`, which has no earlier page |
