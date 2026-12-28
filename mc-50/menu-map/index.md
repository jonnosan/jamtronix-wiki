# Roland MC-50 and MC-50mkII: menu map

For Super-MRC and Super-MRP in ROM (MC-50 and mkII), from Roland's owner's manual (Reference)
([Roland](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)), the mkII TurboStart
([Roland](https://static.roland.com/assets/media/pdf/MC50mkIIts.pdf)) and the service notes
([MC-50](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6), [mkII](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)).
Complete at the level of the five modes, the mode 1 menus, the mode 2, 4 and 5 functions, the power-on keys and the test
program; the pages inside each function and Super-MRP's own menus are not mapped. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, STOP, REC, RESET, PAUSE, and the fast-wind keys | transport; STOP also leaves any function | Start, Stop and Continue when sync is MIDI or REMOTE | documented |
| C2 | SHIFT | with another key, its second function | none | documented |
| C3 | MODE | with SHIFT: the mode select display | none | documented |
| C4 | FUNC, EDIT, MIDI, UTIL (with SHIFT) | the mode 1 menus: functions 1–14, edits 1–15, MIDI 1–3, utilities 1–8 | none | documented |
| C5 | MICROSCOPE | event list of a track; EDIT there changes, erases, creates, moves and copies events | none | documented |
| C6 | TRACK MONITOR | what each track is sending; with MIDI, the MIDI IN monitor | none | documented |
| C7 | TRACK 1–8, R (rhythm), TEMPO | track select and mute | none | documented |
| C8 | Numeric keys 0–9, ENTER, CANCEL, cursor keys, alpha dial | values, names, menu choices; CANCEL drops a value not yet entered | none | documented |
| C9 | LOC | locate points | Song Position when sync is MIDI | documented |
| C10 | Display | 20 characters × 2 lines, backlit | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> standby: power-on
    off --> sysdisk: power-on 3
    off --> version: power-on CANCEL+0
    off --> test: power-on with test disk
    standby --> func: FUNC
    func --> standby: STOP
    standby --> edit: EDIT
    edit --> standby: STOP
    standby --> mode_select: SHIFT+MODE
    mode_select --> mode2: 2
    mode_select --> mode3: 3
    mode_select --> mode4: 4
    mode_select --> mode5: 5
    mode_select --> standby: 1
    mode4 --> mrp: Restart 2
    mode4 --> sysdisk: Restart 3
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `standby` | song number, title, bar, tempo | (home) | play, record, track mutes | documented |
| S2 | `func` | FUNC menu | FUNC | 1 sync clock, 2 metronome, 3 song name, 4 rhythm velocity, 5 rhythm instruments, 6 punch, 7 block, 8 auto stop, 9 basic tempo, 10 locate, 11 output assign, 12 channel convert, 13 note names, 14 song log | documented |
| S3 | `edit` | EDIT menu | EDIT | 1 erase, 2 delete, 3 insert bars, 4 merge, 5 extract, 6 transpose, 7 velocity, 8 channel, 9 quantize, 10 copy, 11 gate time, 12 shift clock, 13 data thin, 14 track exchange, 15 multi edit | documented |
| S4 | `midi` | MIDI menu | MIDI | 1 receive channel, 2 receive status, 3 transmit condition (soft thru, clock, active sensing) | documented |
| S5 | `util` | UTIL menu | SHIFT+UTIL | 1 song delete, 2 time calculation, 3 function copy, 4 rhythm pattern copy, 5 song exchange, 6 data check, 7 data, 8 tune modules | documented |
| S6 | `microscope` | one event of a track | MICROSCOPE | events | documented |
| S7 | `track-monitor` | the kind and channel of what each track sends | TRACK MONITOR | | documented |
| S8 | `midi-monitor` | the kind and channel of what arrives at MIDI IN | TRACK MONITOR+MIDI | | documented |
| S9 | `mode-select` | a mode number | SHIFT+MODE | 1–5 | documented |
| S10 | `mode2.load` | load a song file (mkII: or a MIDI file) | SHIFT+MODE, 2 | | documented |
| S11 | `mode2.save` | save to disk | SHIFT+MODE, 2, ALPHA DIAL to page | | documented |
| S12 | `mode2.delete` | delete a song file | SHIFT+MODE, 2, ALPHA DIAL to page | | documented; the order inferred |
| S13 | `mode2.rename` | rename a song file | SHIFT+MODE, 2, ALPHA DIAL to page | | documented; the order inferred |
| S14 | `mode2.verify` | compare memory with disk | SHIFT+MODE, 2, ALPHA DIAL to page | | documented; the order inferred |
| S15 | `mode3.link` | Song Link: join songs in memory | SHIFT+MODE, 3 | | documented |
| S16 | `mode4.initialize` | Initialize a disk | SHIFT+MODE, 4 | | documented |
| S17 | `mode4.backup` | copy a disk | SHIFT+MODE, 4, 2 | | documented; the number inferred |
| S18 | `mode4.transfer` | copy song files between disks | SHIFT+MODE, 4, 3 | | documented; the number inferred |
| S19 | `mode4.convert` | convert MRC-500 and MRC-300 song files | SHIFT+MODE, 4, 4 | | documented; the number inferred |
| S20 | `mode4.disk-name` | name a disk | SHIFT+MODE, 4, 5 | | documented; the number inferred |
| S21 | `mode4.restart` | start Super-MRC, Super-MRP or a system disk | SHIFT+MODE, 4, 6 | 1 Super-MRC, 2 Super-MRP, 3 disk | documented |
| S22 | `mode5.change` | configuration: CNFG 1–6, MIDI settings, view field, auto-load file | SHIFT+MODE, 5 | CNFG 1 locate mode, 2 step and gate, 3 gate ratio, 4 MIDI update, 5 rewrite mode, 6 MIDI control | documented |
| S23 | `mode5.load` | load a configuration file | SHIFT+MODE, 5, ALPHA DIAL to page | | documented |
| S24 | `mode5.save` | save the configuration to the song disk | SHIFT+MODE, 5, ALPHA DIAL to page | | documented |
| S25 | `mode5.initialize` | configuration back to its defaults | SHIFT+MODE, 5, ALPHA DIAL to page | | documented |
| S26 | `mrp` | Super-MRP's standby | SHIFT+MODE, 4, 6, 2 | | documented |
| S27 | `sysdisk` | asks for a system disk | power-on: 3 | | documented |
| S28 | `version` | ROM version and date (MC-50) | power-on: CANCEL+0 | | documented; key names from a poor scan |
| S29 | `test.version` | test program and ROM versions | unknown | | documented (MC-50: the test disk at power-on; mkII: two keys at power-on) |
| S30 | `test.ram` | test 2 | unknown | | documented |
| S31 | `test.metronome` | test 3 | unknown | | documented |
| S32 | `test.switch` | test 4 | unknown | | documented |
| S33 | `test.led` | test 5 | unknown | | documented |
| S34 | `test.lcd` | test 6 | unknown | | documented |
| S35 | `test.midi` | test 7 | unknown | | documented |
| S36 | `test.fsk` | test 8 | unknown | | documented |
| S37 | `test.disk` | test 9 | unknown | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: no key | `standby` | a song disk in the drive is auto-loaded | none | documented |
| M2 | `off` | power-on: 3 | `sysdisk` | | none | documented |
| M3 | `sysdisk` | ENTER | `standby` | after the system disk's program starts; it leaves Super-MRC's map | none | inferred |
| M4 | `off` | power-on: CANCEL+0 | `version` | MC-50 | none | documented |
| M5 | `version` | power off and on | `off` | | none | documented |
| M6 | `standby` | FUNC | `func` | stopped | none | documented |
| M7 | `standby` | EDIT | `edit` | stopped | none | documented |
| M8 | `standby` | MIDI | `midi` | stopped | none | documented |
| M9 | `standby` | SHIFT+UTIL | `util` | stopped | none | documented |
| M10 | `standby` | MICROSCOPE | `microscope` | | none | documented |
| M11 | `standby` | TRACK MONITOR | `track-monitor` | | none | documented |
| M12 | `standby` | TRACK MONITOR+MIDI | `midi-monitor` | | none | documented |
| M13 | `func`, `edit`, `midi`, `util`, `microscope`, `track-monitor`, `midi-monitor` | STOP | `standby` | | none | documented |
| M14 | `standby` | SHIFT+MODE | `mode-select` | | none | documented |
| M15 | `mode-select` | 1 | `standby` | then ENTER | none | documented |
| M16 | `mode-select` | 2 | `mode2.load` | then ENTER | none | documented |
| M17 | `mode-select` | 3 | `mode3.link` | then ENTER | none | documented |
| M18 | `mode-select` | 4 | `mode4.initialize` | then ENTER | none | documented |
| M19 | `mode-select` | 5 | `mode5.change` | then ENTER | none | documented |
| M20 | `mode2.*` | ALPHA DIAL | next | | none | documented; the order inferred |
| M21 | `mode5.*` | ALPHA DIAL | next | | none | documented; the order inferred |
| M22 | `mode4.initialize` | 2 | `mode4.backup` | from the Mode 4 menu, then ENTER | none | documented; the number inferred |
| M29 | `mode4.initialize` | 3 | `mode4.transfer` | from the Mode 4 menu, then ENTER | none | documented; the number inferred |
| M30 | `mode4.initialize` | 4 | `mode4.convert` | from the Mode 4 menu, then ENTER | none | documented; the number inferred |
| M31 | `mode4.initialize` | 5 | `mode4.disk-name` | from the Mode 4 menu, then ENTER | none | documented; the number inferred |
| M32 | `mode4.initialize` | 6 | `mode4.restart` | from the Mode 4 menu, then ENTER | none | documented |
| M23 | `mode2.*`, `mode3.*`, `mode4.*`, `mode5.*` | SHIFT+MODE | `mode-select` | from the mode's menu; STOP first inside a function | none | documented |
| M24 | `mode4.restart` | 2 | `mrp` | then ENTER; songs in memory are erased | none | documented |
| M25 | `mode4.restart` | 3 | `sysdisk` | then ENTER, a system disk inserted first; songs erased | none | documented |
| M26 | `mode4.restart` | 1 | `standby` | then ENTER; songs erased | none | documented |
| M27 | `test.*` | ENTER | next | after each check | none | documented |
| M28 | `test.*` | SHIFT+STOP | `test.version` | back to the first test | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Save songs before power-off | `mode2.save` | name, ENTER, SAVE | documented |
| T2 | Load a Standard MIDI File (mkII) | `mode2.load` | dial LOAD MIDI FILE, ENTER twice, pick the song | documented |
| T3 | Format a disk | `mode4.initialize` | ENTER; confirm | documented |
| T4 | Run another Roland system program | `sysdisk` | insert its disk, ENTER | documented |
| T5 | Read the ROM version (MC-50) | `version` | power-cycle to leave | documented |
| T6 | Silence stuck notes | `standby` | STOP+MIDI sends controller resets and All Notes Off on every channel | documented |
| T7 | Bring old MC-500 songs in | `mode4.convert` | | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `off` | every song in memory is lost at power-off; nothing is battery-backed | documented |
| K3 | `mode4.initialize` | erases the disk | documented |
| K4 | `mode4.backup` | overwrites the target disk | documented |
| K5 | `mode4.restart` | erases all songs in memory (M24–M26) | documented |
| K6 | `mode5.initialize` | configuration back to defaults | documented |
| K7 | `util` | UTIL 1 deletes a song | documented |

## Remote navigation

No. The MC-50 has no SysEx of its own; MIDI can start, stop and position the sequencer (with sync on MIDI, or REMOTE
on the mkII) and select a song by Song Select, but nothing presses keys or reads the display. The panel pages above are
for hands only.

## Open questions

| ID | Question |
|---|---|
| Q1 | The keys that start the mkII test program, and whether the MC-50's ROM has a key route into it too |
| Q2 | The order of Mode 2's and Mode 5's functions on the dial, and Mode 4's numbers other than 1 and 6 |
| Q3 | How Available Memory is opened (a SHIFT chord the scan does not show) |
