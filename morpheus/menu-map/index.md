# E-mu Morpheus and UltraProteus: menu map

From reviews ([Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/morphology/10809)), editors' notes
([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus),
[Morphedit](https://github.com/SaintFlipper/morphedit)) and an owner's page
([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)), not from the operation
manual's menu chapters. Modes only; the pages of each menu are not mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Eight buttons, among them PRESET and two cursor keys | modes and navigation; the other buttons' names are not in the sources read | not known ([U2](https://wiki.jamtronix.com/morpheus/midi-undocumented/index.md#U2)) | reported |
| C2 | Data wheel | values and selection | not known | reported |
| C3 | Volume knob, headphones, power switch | | none | reported |
| C4 | Card slot | presets, hyperpresets and midimaps on a memory card | none | reported |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power-on
    off --> diag: power-on, both cursor keys
    play --> preset: PRESET
    preset --> play: wheel
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the current preset, hyperpreset or midimap | (home) | the selection, by the wheel | reported |
| S2 | `preset` | the preset view an editor needs before its changes take effect | PRESET | | reported ([Morphedit](https://github.com/SaintFlipper/morphedit), [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)) |
| S3 | `diag` | diagnostics; initialise and reboot among its items | power-on: CURSOR LEFT+CURSOR RIGHT | | reported ([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html), UltraProteus) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `play` | no key held | none | reported |
| M2 | `off` | power-on: CURSOR LEFT+CURSOR RIGHT | `diag` | UltraProteus; Morpheus inferred | none | reported |
| M3 | `play` | PRESET | `preset` | | none | reported |
| M4 | `preset` | wheel | same | another preset | Bank Select CC 32 and a program change | reported |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Let an editor drive the unit | `preset` | edit from the computer | reported |
| T2 | Reset the unit | `diag` | its initialise item | reported |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `diag` | initialise clears user memory; use only initialise and reboot there | reported ([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)) |

## Remote navigation

No. MIDI selects presets and edits parameters; no documented message presses a key or reads the display. The family's
front-panel messages ([U1](https://wiki.jamtronix.com/morpheus/midi-undocumented/index.md#U1)) are untried on these models.

## Open questions

| ID | Question |
|---|---|
| Q1 | The eight buttons' names and every menu's pages, from the operation manual |
| Q2 | How diagnostics is left |
