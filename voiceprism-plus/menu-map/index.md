# TC-Helicon VoicePrism Plus: menu map

For the software described in the [VoicePrism user manual, edition 1.4](https://web.archive.org/web/20101231163749/http://www.tc-helicon.com/download/manuals/voiceprism/VOICEprism.pdf),
with the upgrade page and self test from TC's [upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf).
Complete at the level of the edit buttons' menu tabs and the Utility tabs; the Plus's VoiceCraft pages are not mapped
(the manual supplement for them was not read). Every row is from the documents; nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Data wheel | presets on the preset screen; values elsewhere | program change picks a preset | documented |
| C2 | Tab arrows (left, right) | the previous or next menu tab, or preset | none | documented |
| C3 | Soft knobs 1–4 | turn: the value shown above; push: a sub-menu or a choice such as EXECUTE | none | documented; reported (four knobs: photos in [Reverb listing 104074399](https://reverb.com/item/104074399)) |
| C4 | VOCALS, EFFECTS, COMP/EQ, MIX, STEP | edit buttons: each opens its own menu tabs | none | documented |
| C5 | SHIFT, SCALE, MANUAL, CHORDS, EFFECTS (browser) | show only presets of one harmony type | none | documented |
| C6 | BYPASS, HARMONY | bypass everything; harmonies on or off | footswitch functions | documented |
| C7 | UTILITY | the Utility tabs | none | documented |
| C8 | HELP | context help; the wheel scrolls it, the tab arrows change topic, HELP again closes it | none | documented |
| C9 | PREVIEW | demo audio or a cue note, as set in Preferences | none | documented |
| C10 | STORE | store and copy-parameters tabs | none | documented |
| C11 | 48V, MIC ON | phantom power; front mic in place of Line In | none | documented |
| C12 | LEVEL knobs: LEAD, HARMONY, EFFECTS, INPUT; headphone level | global levels | CC 12–15 set levels | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> preset: power-on
    off --> bist: Left+Preview+Store
    preset --> vocals: VOCALS
    preset --> effects: EFFECTS
    preset --> compeq: COMP/EQ
    preset --> mix: MIX
    preset --> step: STEP
    preset --> utility: UTILITY
    preset --> store: STORE
    preset --> help: HELP
    utility --> upload: EXECUTE on Upgrade
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `preset` | the preset screen: name, harmony mode, effects path, soft-knob libraries | (home) | preset, soft-knob shortcuts | documented |
| S2 | `vocals.lead` | LEAD | VOCALS | thicken depth and level | documented |
| S3 | `vocals.harmony` | HARMONY | VOCALS, Tab right to page | voices: voicing, level, gender, timing | documented |
| S4 | `vocals.style` | STYLE | VOCALS, Tab right to page | humanising style per voice | documented |
| S5 | `vocals.setup` | SETUP | VOCALS, Tab right to page | key or root, scale or chord, portamento | documented |
| S6 | `vocals.mode` | MODE | VOCALS, Tab right to page | harmony mode | documented |
| S7 | `effects.fx` | FX1 / FX2 | EFFECTS | effect type and its parameters | documented |
| S8 | `effects.inputs` | FX1 and FX2 inputs | EFFECTS, Tab right to page | what feeds each effect | documented |
| S9 | `compeq.assign` | ASSIGN | COMP/EQ | which voices go through which processor | documented |
| S10 | `compeq.eq` | EQ1/EQ2 | COMP/EQ, Tab right to page | band type, frequency, boost or cut | documented |
| S11 | `compeq.compressor` | COMPRESSOR | COMP/EQ, Tab right to page | threshold, ratio | documented |
| S12 | `compeq.gate` | NOISE GATE | COMP/EQ, Tab right to page | gate | documented |
| S13 | `mix.main` | MAIN MIX | MIX | lead, harmony, effect levels for this preset | documented |
| S14 | `mix.voice` | VOICE MIX | MIX, Tab right to page | each voice's level and pan | documented |
| S15 | `step` | the step list | STEP | the song's steps and their presets | documented |
| S16 | `utility.midi` | MIDI CONFIGURATION | UTILITY | channel, SysEx filter, bend range | documented; that it opens here inferred |
| S17 | `utility.preferences` | PREFERENCES | UTILITY, Tab right to page | contrast, chords mode, preview mode, bypass mode | documented |
| S18 | `utility.audio` | AUDIO | UTILITY, Tab right to page | ess sensitivity, anti-feedback, bass reject, tuning | documented |
| S19 | `utility.footswitch` | FOOTSWITCH | UTILITY, Tab right to page | left, middle and right functions | documented |
| S20 | `utility.global` | GLOBAL | UTILITY, Tab right to page | global mode and its preset | documented |
| S21 | `utility.midi-dump` | MIDI DUMP | UTILITY, Tab right to page | dump preset(s), dump song(s) | documented |
| S22 | `utility.restore` | RESTORE/ERASE | UTILITY, Tab right to page | factory presets or songs back; delete step sequences | documented |
| S23 | `utility.version` | VERSION | UTILITY, Tab right to page | — | documented |
| S24 | `utility.upgrade` | UPGRADE | UTILITY, Tab right to page | the three-letter code | documented |
| S25 | `upload` | the upload screen (you may start the upload) | UTILITY, Tab right to page, soft knob 1: EXECUTE | receives the update files | documented |
| S26 | `store.store` | STORE | STORE | store to, name | documented |
| S27 | `store.copy` | COPY PARAMETERS | STORE, Tab right to page | vocals, dynamics, effects, mix source presets | documented |
| S28 | `help` | the help text | HELP | — | documented |
| S29 | `bist` | the self test's screens | power-on: Left+Preview+Store | — | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `preset` | | none | documented |
| M2 | `off` | power-on: Left+Preview+Store | `bist` | held within three seconds; no MIDI cables in | none | documented |
| M3 | `preset` | VOCALS | `vocals.lead` | | none | documented; first tab inferred |
| M4 | `preset` | EFFECTS | `effects.fx` | | none | documented; first tab inferred |
| M5 | `preset` | COMP/EQ | `compeq.assign` | | none | documented; first tab inferred |
| M6 | `preset` | MIX | `mix.main` | | none | documented; first tab inferred |
| M7 | `preset` | STEP | `step` | | none | documented |
| M8 | `preset` | UTILITY | `utility.midi` | | none | documented; first tab inferred |
| M9 | `preset` | STORE | `store.store` | | none | documented |
| M10 | `preset` | HELP | `help` | | none | documented |
| M11 | `help` | HELP | back | | none | documented |
| M12 | `vocals.*`, `effects.*`, `compeq.*`, `mix.*`, `utility.*`, `store.*` | Tab right | next | | none | documented |
| M13 | `vocals.*`, `effects.*`, `compeq.*`, `mix.*`, `utility.*`, `store.*` | Tab left | prev | | none | documented |
| M14 | `utility.upgrade` | soft knob 1: EXECUTE | `upload` | code entered; two confirmations | none | documented |
| M15 | `upload` | the update files over MIDI | `preset` | the unit restarts when the file ends | the files (midi-undocumented.md X2, X3) | documented |
| M16 | any | the internal `Upload` SysEx file | `upload` | | the file (X1) | documented |
| M17 | `bist` | power off | `off` | | none | documented |
| M18 | `utility.midi-dump`, `utility.restore` | soft knob: EXECUTE | same | sends a dump, or restores factory data | none | documented |
| M19 | `vocals.*`, `effects.*`, `compeq.*`, `mix.*`, `step`, `utility.*`, `store.*` | the same button again | `preset` | | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Read the version | `utility.version` | read it | documented |
| T2 | Back up presets | `utility.midi-dump` | DUMP PRESET all, EXECUTE, record MIDI OUT | documented |
| T3 | Update the firmware | `utility.upgrade` | code, EXECUTE, then the files (boot-and-firmware.md U1–U4) | documented |
| T4 | Ignore stray SysEx | `utility.midi` | SYSEX FILTER on | documented |
| T5 | Run the self test | `bist` | follow the screens | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `upload` | the clear-flash file erases the program, every user preset and the preferences; until the new file is in, the unit does not start | documented |
| K2 | M16 | any unit on the MIDI chain is put into upload mode by the service file | documented |
| K3 | `utility.restore` | puts factory presets or songs over yours; deletes step sequences | documented |

## Remote navigation

No. Program changes and the documented controllers reach presets, levels, scale and song steps, and the Plus's SysEx
sets 40 preset parameters, but no documented message presses a button or reads the screen, and the host's code has
no such message either: its SysEx handlers set parameters only ([P1](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#P1), code). A script can put a unit
into the upload screen (M16), which is not a way to navigate.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| R1 | `upload` | waits for the update files; after a clear-flash, only a complete program file brings the unit back | yes, by the `Upload` file (M16) | send a good program file; or power-cycle if the flash was not erased | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which tab each edit button opens on, and how a menu is left (M19 is inferred) |
| Q2 | The VoiceCraft card's pages on the Plus |
| Q3 | The Utility tabs a VoicePrism Plus adds or changes |
