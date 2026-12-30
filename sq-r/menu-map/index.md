# Ensoniq SQ-R: menu map

For the software described in the SQ-R musician's manual, version 1.00, read through its
[ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html) copy. Pages only: the front panel's
modes and the System bank's parameters in the manual's order; how the arrows step between System pages is not
stated in what was read, so those pages have unknown paths. Edit pages are summarised. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | SELECT SOUND, EDIT SOUND | choose a sound; edit it | program change selects sounds | documented |
| C2 | SELECT PRESET, EDIT TRACK | choose a preset; edit its tracks | program change selects presets | documented |
| C3 | Track buttons | choose a track (part) of the preset | none | documented |
| C4 | SYSTEM, EFFECTS | the System bank; the effects | none | documented |
| C5 | ENTER/SAVE | carry out, store | none | documented |
| C6 | BANK SELECT | the sound or preset bank: internal, ROM, card | none | documented |
| C7 | Arrow buttons: Left, Right, Up, Down | choose sounds and presets, scroll parameters, change values; Up answers yes and Down no | none | documented |
| C8 | VOLUME, PHONES | level; headphones | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> sound: power-on
    sound --> sound_edit: EDIT SOUND
    sound --> preset: SELECT PRESET
    preset --> track_edit: EDIT TRACK
    sound --> effects: EFFECTS
    sound --> system: SYSTEM
    system --> reinit: SYSTEM+Down
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `sound` | Select Sound: bank and sound name | (home) | sound | documented; the unit's start-up mode taken here as Select Sound |
| S2 | `sound-edit` | Edit Sound: waves, envelopes, filters, LFO, output | EDIT SOUND | | documented |
| S3 | `preset` | Select Preset | SELECT PRESET | preset | documented |
| S4 | `track-edit` | Edit Track: the track's sound, volume, pan, zone, MIDI | SELECT PRESET, EDIT TRACK | | documented |
| S5 | `effects` | the effect and its parameters | EFFECTS | | documented |
| S6 | `system.master-tune` | Master Tune, Global Bend | SYSTEM | | documented; that SYSTEM opens here inferred |
| S7 | `system.pedal` | Pedal, Edit Key Range | unknown | | documented |
| S8 | `system.track-name` | MIDI Track Name | unknown | | documented |
| S9 | `system.voice-muting` | Voice Muting | unknown | | documented |
| S10 | `system.base-channel` | Base Channel | unknown | | documented |
| S11 | `system.midi-mode` | MIDI In Mode, global controllers in Mono mode | unknown | | documented |
| S12 | `system.midi-loop` | MIDI Loop, Xctrl | unknown | | documented |
| S13 | `system.sysex` | Controllers, System Excl | unknown | on to receive SysEx | documented |
| S14 | `system.program-change` | Program Change, Preset Prog | unknown | | documented |
| S15 | `system.retransmit` | Retransmit, All Notes Off | unknown | | documented |
| S16 | `system.store-sounds` | Store Sounds: one or all as SysEx | unknown | | documented |
| S17 | `system.store-presets` | Store Presets as SysEx | unknown | | documented |
| S18 | `reinit` | Re-initialize all RAM? | SYSTEM+Down | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `sound` | | none | documented |
| M2 | any | SELECT SOUND | `sound` | | none | documented |
| M3 | `sound` | EDIT SOUND | `sound-edit` | | none | documented |
| M4 | any | SELECT PRESET | `preset` | | none | documented |
| M5 | `preset` | EDIT TRACK | `track-edit` | | none | documented |
| M6 | `sound`, `preset` | EFFECTS | `effects` | | none | documented |
| M7 | `sound`, `preset` | SYSTEM | `system.master-tune` | | none | documented; the page inferred |
| M8 | `sound`, `preset` | SYSTEM+Down | `reinit` | | none | documented |
| M9 | `reinit` | Up | `sound` | erases every internal sound and preset, reloads the ROM sounds | none | documented |
| M10 | `reinit` | Down | back | no change | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up sounds over MIDI | `system.store-sounds` | all, ENTER | documented |
| T2 | Let SysEx in | `system.sysex` | System Excl on | documented |
| T3 | Set the receive channel | `system.base-channel` | the channel | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M9 | erases every internal sound and preset | documented |
| K2 | `system.sysex` | with SysEx on, a received dump replaces sounds or presets | documented |

## Remote navigation

Partly. Ensoniq's SysEx specification has a virtual button press, and an SQ-R Plus takes its own eighteen button
numbers (reported: [ensqsqed BUTTON-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/BUTTON-MAP.md); [T7](https://wiki.jamtronix.com/sq-r/midi-documented/index.md#T7)), so a script can press keys. Nothing reads the display back, so a
script can't see where it is.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the arrows move between System pages, and which page SYSTEM opens on |
| Q2 | Whether SYSTEM+Down must be pressed from a particular mode |
| Q3 | The SQ-R's start-up mode |
