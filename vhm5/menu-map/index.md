# DigiTech VHM5 Vocalist: menu map

For version 1.0, from the Program Edit and Utility menu maps and the chapters of DigiTech's
[owner's manual](https://web.archive.org/web/20050129122848/http://digitech.com/ftp_mirror/PDFs/Discontinued%20Products/Manuals/VHM5.pdf).
The two top-level loops and the MIDI, MIDI Dump and Restore sub-menus are mapped; the sub-menus of Vibrato, Load New
Harmony, Edit Titles, Harmony Edit, Song Edit and "ess" sensitivity are summarised. Nothing was watched on a unit.
Pages vary with the program's harmony type (some are absent in vocoder and pitch-correct programs).

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Program buttons | step the program up or down; held, they scroll | program change | documented |
| C2 | Parameter Right, Left | move along the current menu, which loops at both ends | none | documented |
| C3 | Parameter Up, Down | change the value; on a page marked with an arrow, enter or leave its sub-menu | none | documented |
| C4 | Variation buttons 1–4 | pick a variation; on a page with several values, pick which one to edit | program change or note on the key-change channel | documented |
| C5 | Keyboard, 12 keys | sets the key or chord root; with Utility, plays the cue synth | note on the key-change channel | documented |
| C6 | Utility | enters the Utility menu; pressed again, returns to the program screen | none | documented |
| C7 | Store | stores edits, and confirms dumps, restores and song-list changes | none | documented |
| C8 | Harmony Mute | mutes the harmonies, the voice passes | program change 256 bypasses | documented |
| C9 | Input, Effect and Voice level controls | input gain; harmony level; dry voice level (Line Out unaffected) | a controller can be assigned to harmony volume | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> program: power-on
    program --> edit: Parameter Right or Left
    edit --> program: Parameter Right or Left, at the ends
    program --> utility: Utility
    utility --> program: Utility
    utility --> midi: Parameter Down, on MIDI Parameters
    midi --> utility: Parameter Up, on its exit page
    utility --> dump: Parameter Down, on MIDI Dump
    dump --> utility: Parameter Up
    utility --> restore: Parameter Down, on Restore Factory
    restore --> utility: Parameter Up
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `program` | the program number and name, the four variations' names over the buttons | (home) | program, variation, key | documented |
| S2 | `edit.startup` | the program's start-up variation and key | Parameter Right | start-up key | documented |
| S3 | `edit.mute` | harmony mute for each voice | Parameter Right x2 | per-voice mute | documented |
| S4 | `edit.detune` | detune in cents, per voice | Parameter Right x3 | detune | documented |
| S5 | `edit.volumes` | harmony volumes, left (1 and 2) and right (3 and 4) | Parameter Right x4 | volumes | documented |
| S6 | `edit.vibrato` | Vibrato, with a sub-menu (depth, speed, delay) | Parameter Right x5 | vibrato | documented |
| S7 | `edit.random` | Pitch Randomize | Parameter Right x6 | amount | documented |
| S8 | `edit.portamento` | Portamento per voice; attack and release in pitch-correct programs | Parameter Right x7 | portamento | documented |
| S9 | `edit.load` | Load New Harmony, with a sub-menu: harmony type and its settings | Parameter Right x8 | the variation's harmony | documented |
| S10 | `edit.titles` | Edit Titles, with a sub-menu: program and variation titles | Parameter Right x9 | titles | documented |
| S11 | `edit.harmony` | Harmony Edit, with a sub-menu: the chord notes of each harmony | Parameter Right x10 | harmony notes | documented |
| S12 | `edit.song` | Song Edit, with a sub-menu: steps, insert, delete | Parameter Left | the song list | documented |
| S13 | `utility.synth` | Synth Play and Tuning | Utility | cue synth on or off; A = 420–460 Hz | documented |
| S14 | `utility.voiceedit` | Enable Voice Edit | Utility, Parameter Right | yes or no | documented |
| S15 | `utility.version` | the software version (1.0 in the manual) | Utility, Parameter Right x2 | | documented |
| S16 | `utility.midi` | MIDI Parameters, with a sub-menu | Utility, Parameter Right x3 | | documented |
| S17 | `utility.dump` | MIDI Dump Menu, with a sub-menu | Utility, Parameter Right x4 | | documented |
| S18 | `utility.cc` | the parameter a controller edits, and its controller number | Utility, Parameter Right x5 | controller assignment | documented |
| S19 | `utility.ess` | "ess" sensitivity, with a sub-menu behind a caution | Utility, Parameter Right x6 | 1–10 | documented |
| S20 | `utility.gate` | Harmony gate threshold | Utility, Parameter Right x7 | 1–10 | documented |
| S21 | `utility.synthvol` | Synth Volume | Utility, Parameter Right x8 | 1–10 | documented |
| S22 | `utility.restore` | Restore Factory Programs, with a sub-menu | Utility, Parameter Right x9 | | documented |
| S23 | `utility.bypass` | Bypass Action | Utility, Parameter Right x10 | momentary off, momentary on or latching | documented |
| S24 | `utility.footswitch` | FootSwitch Use | Utility, Parameter Left | program up/down or song list up/down, with bypass | documented |
| S25 | `midi.channel` | Basic MIDI channel | Utility, Parameter Right x3, Parameter Down | 1–16, omni, off | documented |
| S26 | `midi.txprog` | Transmit program changes | Utility, Parameter Right x3, Parameter Down, Parameter Right | yes or no | documented |
| S27 | `midi.rxprog` | Receive program changes | Utility, Parameter Right x3, Parameter Down, Parameter Right x2 | yes or no | documented |
| S28 | `midi.txkey` | Transmit key change | Utility, Parameter Right x3, Parameter Down, Parameter Right x3 | yes or no | documented |
| S29 | `midi.rxkey` | Receive key change | Utility, Parameter Right x3, Parameter Down, Parameter Right x4 | yes or no | documented |
| S30 | `midi.keychannel` | Key change MIDI channel | Utility, Parameter Right x3, Parameter Down, Parameter Right x5 | 1–16 | documented |
| S31 | `midi.keyfrom` | Key change from | Utility, Parameter Right x3, Parameter Down, Parameter Right x6 | program change, notes or chords | documented |
| S32 | `midi.split` | MIDI keyboard split | Utility, Parameter Right x3, Parameter Down, Parameter Right x7 | ignore above or below C0–G10 | documented |
| S33 | `midi.map` | MIDI program n is program m on the VHM5 | Utility, Parameter Right x3, Parameter Down, Parameter Right x8 | the program map | documented |
| S34 | `midi.exit` | MIDI Parameters, exit | Utility, Parameter Right x3, Parameter Down, Parameter Right x9 | | documented |
| S35 | `dump.send` | Store to dump: program number or all | Utility, Parameter Right x4, Parameter Down | one program or all | documented |
| S36 | `dump.exit` | MIDI Dump, exit | Utility, Parameter Right x4, Parameter Down, Parameter Right | | documented |
| S37 | `restore.confirm` | Are you sure? Then press Store | Utility, Parameter Right x9, Parameter Down | | documented |
| S38 | `restore.exit` | Restore Factory, exit | Utility, Parameter Right x9, Parameter Down, Parameter Right | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `program` | | none | inferred |
| M2 | `program` | Program up, down | same | next or previous program | program change | documented |
| M3 | `program` | Parameter Right | `edit.startup` | | none | documented (the menu map) |
| M4 | `program` | Parameter Left | `edit.song` | the menu loops | none | documented |
| M5 | `edit.*` | Parameter Right | next | | none | documented |
| M6 | `edit.*` | Parameter Left | prev | | none | documented |
| M7 | `edit.song` | Parameter Right | `program` | the loop closes | none | inferred |
| M8 | `edit.startup` | Parameter Left | `program` | the loop closes | none | inferred |
| M9 | `program` | Utility | `utility.synth` | | none | documented |
| M10 | `utility.*` | Utility | `program` | | none | documented |
| M11 | `utility.*` | Parameter Right | next, wraps | | none | documented |
| M12 | `utility.*` | Parameter Left | prev, wraps | | none | documented |
| M13 | `utility.midi` | Parameter Down | `midi.channel` | | none | documented |
| M14 | `midi.*` | Parameter Right | next, wraps | | none | documented |
| M15 | `midi.*` | Parameter Left | prev, wraps | | none | inferred |
| M16 | `midi.exit` | Parameter Up | `utility.midi` | | none | documented |
| M17 | `utility.dump` | Parameter Down | `dump.send` | | none | documented |
| M18 | `dump.*` | Parameter Right | next, wraps | | none | documented |
| M19 | `dump.send` | Store | same | sends the dump out of MIDI Out | none | documented |
| M20 | `dump.exit` | Parameter Up | `utility.dump` | | none | documented |
| M21 | `utility.restore` | Parameter Down | `restore.confirm` | | none | documented |
| M22 | `restore.*` | Parameter Right | next, wraps | | none | documented |
| M23 | `restore.confirm` | Store | same | programs 1–128 return to the factory copies | none | documented |
| M24 | `restore.exit` | Parameter Up | `utility.restore` | | none | documented |
| M25 | `program` | Harmony Mute | same | harmonies off or on | program change 256 bypasses | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Correct pitch automatically | `program` | load an automatic pitch-correct program, pick the key | documented |
| T2 | Correct pitch to played notes | `program` | load the manual pitch-correct program, play the target notes on the keyboard or by MIDI | documented |
| T3 | Follow a keyboard player's chords | `midi.keyfrom` | key change from chords, receive key change on, the keyboard's channel | documented |
| T4 | Back up the programs | `dump.send` | All, then Store, with MIDI Out to a sequencer | documented |
| T5 | Check the software version | `utility.version` | read it | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M23, `restore.confirm` | Store returns every user program (1–128) to the factory copy; all edits are lost | documented |
| K2 | `utility.ess` | a wrong "ess" setting badly degrades the harmonies; the manual puts a caution before its sub-menu | documented |
| K3 | `program` | a received all-programs dump very probably replaces the user programs | inferred |

## Remote navigation

No. MIDI selects programs, variations and keys, mutes the harmonies (program 256) and moves controllers, but nothing
documented presses a panel key or reads the display. The manual's two descriptions of the way to MIDI Parameters
differ (three presses of Parameter Right in one place, four in another); the menu map's order, used here, gives three.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the Program Edit loop includes the program screen, as mapped here (inferred from the menu map's layout) |
| Q2 | The pages of the sub-menus summarised above |
| Q3 | Whether SysEx can press keys or read the display |
