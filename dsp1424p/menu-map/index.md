# Behringer Ultramizer Pro DSP1424P: menu map

For the software described in the [user's manual](https://www.manualsdir.com/manuals/55236/behringer-dsp1424p.html),
version 1.0. Complete: the preset page, the parameter keys and the six-page MIDI menu. The controls' places and printed names
are from Behringer's [front photo](https://www.behringer.com/en/products/0817-AAN), the power-on keys and the end of `receive` from the code, everything else from the manual. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | ULTRAMIZER | density, then speed, then range, by repeated presses | CC 73–75 | documented |
| C2 | DENOISER | threshold, then sensitivity | CC 76–77 | documented |
| C3 | EXCITER | process, then tune; held 2 s mutes the high band; with SUPER BASS, the crossover | CC 79–80, 85, 83 | documented |
| C4 | SUPER BASS | process, then tune; held 2 s mutes the low band | CC 81–82, 84 | documented |
| C5 | LEFT, RIGHT | edit one channel; both together, couple | CC 78 | documented |
| C6 | IN/OUT | bypass; steps the MIDI menu's pages | CC 87 | documented |
| C7 | PRESET | shows the preset; again to choose one; a third time stores; starts a dump | program change; CC 86 | documented |
| C8 | Jog wheel | values and presets | none | documented |
| C9 | POWER | on and off; does not disconnect the mains | none | documented |
| C10 | MAX. OUT LEVEL | the output ceiling; held 2 s, switches between peak and RMS mode | CC 70–71 | documented |
| C11 | 3D SURROUND (STEREO WIDTH) | stereo width; works only with the channels coupled | CC 72 | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    preset --> param: a parameter key
    param --> preset: PRESET
    preset --> midi: IN/OUT+PRESET
    midi --> preset: another key
    midi --> receive: PRESET on d1
    midi --> sending: PRESET on d2
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset number | (home) | the preset | documented |
| S2 | `param` | a parameter value with its unit LED | ULTRAMIZER | the value | documented |
| S3 | `midi.channel` | `c` and 1–16 or `-` | IN/OUT+PRESET | channel | documented |
| S4 | `midi.omni` | `O` and 0 or 1 | IN/OUT+PRESET, IN/OUT | omni | documented |
| S5 | `midi.controller` | `C` and 0–3 | IN/OUT+PRESET, IN/OUT x2 | controller mode | documented |
| S6 | `midi.program` | `P` and 0–3 | IN/OUT+PRESET, IN/OUT x3 | program-change mode | documented |
| S7 | `midi.store-enable` | `S` and 0 or 1 | IN/OUT+PRESET, IN/OUT x4 | whether CC 86 may store | documented |
| S8 | `midi.dump` | `d` and 0, 1 or 2 | IN/OUT+PRESET, IN/OUT x5 | off, receive, send | documented |
| S9 | `receive` | waiting; the MIDI LED flashes as data arrives | IN/OUT+PRESET, IN/OUT x5, PRESET | | documented |
| S10 | `sending` | the dump going out; audio off | IN/OUT+PRESET, IN/OUT x5, PRESET | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `preset` | the last preset | none | documented |
| M13 | `off` | power-on: MAX. OUT LEVEL+PRESET | `preset` | **factory reset**: erases every preset and setting ([K1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#K1)) | none | code |
| M14 | `off` | power-on: MAX. OUT LEVEL | `preset` | shows `1.3` until the key is released ([K2](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#K2)) | none | code |
| M2 | `preset` | ULTRAMIZER | `param` | also DENOISER, EXCITER, SUPER BASS and the other parameter keys | the matching CC | documented |
| M3 | `param` | PRESET | `preset` | | none | documented |
| M4 | `preset` | PRESET x2 | same | the number flashes; the wheel picks a preset | program change | documented |
| M5 | `preset`, `param` | PRESET x3 | `preset` | stores to the flashing number | CC 86 | documented |
| M6 | `preset` | IN/OUT+PRESET | `midi.channel` | held about 2 s | none | documented |
| M7 | `midi.*` | IN/OUT | next | | none | documented |
| M8 | `midi.omni`, `midi.controller`, `midi.program`, `midi.store-enable` | PRESET | prev | steps back a page | none | documented |
| M9 | `midi.dump` | IN/OUT | `preset` | leaves the MIDI menu | none | documented |
| M10 | `midi.dump` | PRESET | `receive` | the page shows 1 | none | documented |
| M11 | `midi.dump` | PRESET | `sending` | the page shows 2 | none | documented |
| M12 | `midi.*` | ULTRAMIZER | `preset` | any other key leaves the menu | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up every preset | `midi.dump` | set 2, start the recorder, PRESET | documented |
| T2 | Restore a backup | `midi.dump` | set 1, PRESET, play the dump | documented |
| T3 | Let a sequencer store presets | `midi.store-enable` | set 1; it clears at power-off | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `receive` | a received dump replaces every preset and setting, and its content is not checked ([L4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#L4)) | documented; code (no check) |
| K4 | power-on | MAX. OUT LEVEL+PRESET held erases every preset and setting | code |
| K2 | `midi.store-enable` | with 1 set, any CC 86 on the channel overwrites a preset | documented |
| K3 | M5 | overwrites the chosen preset | documented |

## Remote navigation

No. MIDI controllers set every parameter and CC 86 stores, so a script can do the work without the panel, but it
cannot press keys or read the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | What PRESET does on the first page, `midi.channel` |
| Q2 | What the display shows when `sending` ends. `receive` ends with a restart: after a whole dump, or at any key ([L2, L5](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#loading-a-dump-back)) |
