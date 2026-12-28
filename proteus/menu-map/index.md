# E-mu Proteus: menu map

For the Proteus/1, /2 and /3 as the [operation manual, Revision 4](https://www.manualslib.com/manual/895817/E-Mu-Proteus.html)
describes them, with the diagnostics from others' reading of XR 2.00
([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) and the
[MiSTer core's](https://github.com/gmcnaught/emu-proteus-xr-MiSTer) panel. The modes and the Edit menu's pages are
mapped; the Master menu's pages are not all listed. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | VOLUME knob | master level (read by a timer, not a converter) | `Bn 07` sets a channel's volume | documented; the reading reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| C2 | MASTER | in and out of the Master menu; its LED lights inside | not known ([U2](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md#U2)) | documented |
| C3 | EDIT | in and out of the Edit menu | not known | documented |
| C4 | CURSOR | moves the cursor between the page title and its values; held, the data knob moves it | not known | documented |
| C5 | ENTER | confirms; its LED blinks when a page waits for it | not known | documented; the blink reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| C6 | Data knob | changes the page under the cursor's title, or the value | not known | documented |
| C7 | Power switch | left of the panel | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> home: power-on
    off --> diag: power-on, two keys
    home --> master: MASTER
    master --> home: MASTER
    home --> edit: EDIT
    edit --> home: EDIT
    diag --> home: power cycle
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `home` | the channel, its preset, volume and pan (Preset Select) | (home) | channel, preset, volume, pan by the cursor and knob | documented |
| S2 | `master.tune` | Master Tune, ±1 semitone in 1/64 steps | MASTER | tuning | documented |
| S3 | `master.send-midi` | SEND MIDI DATA, user presets one or all | MASTER, knob to page | which presets; ENTER sends | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| S4 | `master.sysex-id` | the SysEx device ID | MASTER, knob to page | 0–15 | reported ([proteusctrl](https://github.com/dangermccann/proteusctrl)) |
| S5 | `edit.mix-output` | the preset's output: Main, Sub 1, Sub 2 | EDIT, knob to page | output | documented |
| S6 | `edit.key-range` | the two instruments' key ranges | EDIT, knob to page | ranges | documented |
| S7 | `edit.alt-envelope` | alternate volume envelope | EDIT, knob to page | AHDSR | documented |
| S8 | `edit.crossfade` | crossfade between primary and secondary | EDIT, knob to page | mode, balance, amount | documented |
| S9 | `edit.lfo` | LFO 1 and 2 | EDIT, knob to page | shape, rate, delay, variation | documented |
| S10 | `edit.aux-envelope` | auxiliary envelope | EDIT, knob to page | AHDSR, amount | documented |
| S11 | `edit.mod-control` | key, velocity, realtime and footswitch routings | EDIT, knob to page | sources, destinations, amounts | documented |
| S12 | `edit.pitch-bend` | bend range | EDIT, knob to page | range | documented |
| S13 | `edit.keyboard` | keyboard centre, tuning table choice | EDIT, knob to page | centre key, tuning | documented |
| S14 | `edit.links` | preset links | EDIT, knob to page | linked presets, ranges | documented |
| S15 | `edit.save` | Save Preset to | EDIT, knob to page | the destination number; ENTER saves | documented |
| S16 | `diag.menu` | the diagnostics list | power-on: MASTER+EDIT | one test, chosen by the knob | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md); keys by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/)) |
| S17 | `diag.initialize` | Initialize, asking for ENTER twice | power-on: MASTER+EDIT, knob | | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/)) |
| S18 | `error` | SYSTEM ERROR, ENTER lit | unknown | | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `home` | no key held | none | documented |
| M2 | `off` | power-on: MASTER+EDIT | `diag.menu` | two keys held; which two reported | none | reported |
| M3 | `home` | MASTER | `master.tune` | the first time after power-on; later the last Master page used | none | documented; the first page inferred |
| M4 | `master.*` | MASTER | `home` | | none | documented |
| M5 | `master.*` | knob | `next` | with the cursor under the page title (CURSOR first) | none | documented; the order inferred |
| M6 | `home` | EDIT | `edit.mix-output` | the first time; later the last Edit page used | none | documented; the first page inferred |
| M7 | `edit.*` | EDIT | `home` | | none | documented |
| M8 | `edit.*` | knob | `next` | with the cursor under the page title (CURSOR first) | none | documented; the order inferred |
| M9 | `edit.save` | ENTER | `home` | stores the edited preset | none | documented; the end state inferred |
| M10 | `master.send-midi` | ENTER | same | sends the presets as SysEx | none | reported |
| M11 | `diag.menu` | knob | `diag.initialize` | | none | reported |
| M12 | `diag.initialize` | ENTER, ENTER | `home` | rewrites the user presets, then restarts | none | reported |
| M13 | `error` | ENTER | `home` | | none | reported; the end state inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up the user presets | `master.send-midi` | choose all, ENTER, record the SysEx | reported |
| T2 | Set the SysEx ID for an editor | `master.sysex-id` | match the editor | reported |
| T3 | Store an edit | `edit.save` | choose the number, ENTER | documented |
| T4 | Put the factory presets back | `diag.initialize` | ENTER twice | reported |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M12 | every user preset is replaced | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/)) |
| K2 | M9 | overwrites the preset at the chosen number | documented |
| K3 | `diag.*` | the tests drive the sound chip directly; leave by power cycle | inferred |

## Remote navigation

Not on the documents' evidence. MIDI plays notes, picks presets and edits parameters, but the Proteus manual's pages
seen here list no key press or display read. The SoundEngine's front-panel commands ([U1, U2](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md#U1))
would be one, if the firmware has them.

## Open questions

| ID | Question |
|---|---|
| Q1 | The full list and order of the Master menu's pages, and of the diagnostics |
| Q2 | Whether the Edit pages are in the order of the manual's chapters, as assumed here |
| Q3 | How diagnostics is left without a power cycle |
