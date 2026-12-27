# Yamaha A3000, A4000 and A5000: menu map

For the A4000/A5000 as their owner's manual describes them; the A3000 has the same five modes with fewer pages and is not mapped separately.
Complete at the level of modes, functions and commands; the pages inside each function are not listed. Every key has a documented SysEx
press (the remote column, for device number 1; send the same with `00` in place of `7F` to release). No unit was watched; the home page is
the one the [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) shows after boot.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PLAY, EDIT, REC, DISK, UTILITY | choose a mode | switch remote 9–13 | documented |
| C2 | F1–F6 | choose a function of the mode; the lamp shows which | switch remote 0–5 | documented |
| C3 | COMMAND/EXIT | open the commands of the mode; leave a command | switch remote 6 | documented |
| C4 | ASSIGNABLE, AUDITION | a key set to a function of your choice; play the selected sample or program | switch remote 7, 8 | documented |
| C5 | Knobs 1–5 | turn to set the value under them, press to act (EXEC, YES, NO and the like) | switch remote 123–127 (turn), 14–18 (press) | documented |
| C6 | COMMAND/EXIT held with ASSIGNABLE or AUDITION | shortcuts | switch remote 20, 21 | documented |
| C7 | Volume, REC VOL | output level, input gain | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> edit: EDIT
    play --> rec: REC
    play --> disk: DISK
    play --> utility: UTILITY
    edit --> play: PLAY
    rec --> play: PLAY
    disk --> play: PLAY
    utility --> play: PLAY
    play --> command: COMMAND/EXIT
    edit --> command: COMMAND/EXIT
    utility --> command: COMMAND/EXIT
    disk --> diskcommand: COMMAND/EXIT
    command --> play: COMMAND/EXIT
    diskcommand --> disk: COMMAND/EXIT
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.program` | PLAY, F1: program select, single or multi | F1 | programs; level, pan, transpose, portamento per program | documented |
| S2 | `play.sample` | PLAY, F2: the samples and banks of the program | (home) | which samples the program uses | documented; reported (home: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| S3 | `play.easyedit` | PLAY, F3: Easy Edit | F3 | offsets for the program's samples | documented |
| S4 | `play.effect` | PLAY, F4: effects | F4 | effect types and routing | documented |
| S5 | `play.setup` | PLAY, F5: setup | F5 | LFO sample-and-hold speed, A/D input | documented |
| S6 | `play.control` | PLAY, F6: control | F6 | MIDI controllers, program LFO | documented |
| S7 | `edit.trimloop` | EDIT, F1: trim and loop | EDIT, F1 | start, end, loop points, Loop Remix | documented |
| S8 | `edit.mapout` | EDIT, F2: map and outputs | EDIT, F2 | key, range, output, tuning | documented |
| S9 | `edit.filter` | EDIT, F3: filter and EQ | EDIT, F3 | filter and EQ | documented |
| S10 | `edit.eg` | EDIT, F4: envelopes | EDIT, F4 | amplitude, filter and pitch EGs | documented |
| S11 | `edit.lfo` | EDIT, F5: LFO | EDIT, F5 | LFO | documented |
| S12 | `edit.midictrl` | EDIT, F6: MIDI and control | EDIT, F6 | receive channels, controllers | documented |
| S13 | `rec.record` | REC, F1: record | REC, F1 | records a sample | documented |
| S14 | `rec.setup` | REC, F2: setup | REC, F2 | source, rate, key range, normalise | documented |
| S15 | `rec.trigger` | REC, F3: trigger | REC, F3 | how recording starts and stops | documented |
| S16 | `rec.effect` | REC, F4: record effects | REC, F4 | effects on the input | documented |
| S17 | `rec.extctrl` | REC, F5: external CD control | REC, F5 | an audio CD in a SCSI drive | documented |
| S18 | `rec.monitor` | REC, F6: monitor | REC, F6 | monitoring, click | documented |
| S19 | `disk.program` | DISK, F1: load programs | DISK, F1 | which programs to load | documented |
| S20 | `disk.sample` | DISK, F2: load samples | DISK, F2 | which samples or banks to load | documented |
| S21 | `disk.sequence` | DISK, F3: load sequences | DISK, F3 | which sequences to load | documented |
| S22 | `disk.volume` | DISK, F4: volumes | DISK, F4 | select, create or load a volume | documented |
| S23 | `disk.disk` | DISK, F5: disks | DISK, F5 | select, name, mount, the unit's SCSI ID | documented |
| S24 | `disk.import` | DISK, F6: import | DISK, F6 | WAV, AIFF and other makers' samples | documented |
| S25 | `utility.totaleq` | UTILITY, F1: total EQ | UTILITY, F1 | four-band EQ | documented |
| S26 | `utility.panelplay` | UTILITY, F2: panel play | UTILITY, F2 | knobs and F keys as a play controller | documented |
| S27 | `utility.sequence` | UTILITY, F3: sequence | UTILITY, F3 | record and play MIDI | documented |
| S28 | `utility.master` | UTILITY, F4: master | UTILITY, F4 | overall settings | documented |
| S29 | `utility.system` | UTILITY, F5: system | UTILITY, F5 | system and display | documented |
| S30 | `utility.midi` | UTILITY, F6: MIDI | UTILITY, F6 | channels, device number, bulk protect | documented |
| S31 | `command` | command select: COPY to REVERT, 16 in all | COMMAND/EXIT | the command | documented |
| S32 | `diskcommand` | disk command select: SAVE, FORMAT, COPY VOLUME, SYSTEM FILE, BACKUP, CD-DA, LOAD OS | DISK, COMMAND/EXIT | the command | documented |
| S33 | `diskcommand.format` | FORMAT | DISK, COMMAND/EXIT, knob 4 press | drive, partitions | documented |
| S34 | `diskcommand.loados` | LOAD OS | DISK, COMMAND/EXIT, knob 1 turn then knob 4 press | OS file type, disk | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play.sample` | | none | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| M2 | `off` | power-on: F1+ASSIGNABLE | `play.sample` | factory reset | none | documented |
| M3 | any | PLAY | `play.*` | | `F0 43 10 58 03 09 00 00 00 00 00 7F F7` | documented |
| M4 | any | EDIT | `edit.*` | | `F0 43 10 58 03 0A 00 00 00 00 00 7F F7` | documented |
| M5 | any | REC | `rec.*` | | `F0 43 10 58 03 0B 00 00 00 00 00 7F F7` | documented |
| M6 | any | DISK | `disk.*` | | `F0 43 10 58 03 0C 00 00 00 00 00 7F F7` | documented |
| M7 | any | UTILITY | `utility.*` | | `F0 43 10 58 03 0D 00 00 00 00 00 7F F7` | documented |
| M8 | `play.*` | F1 | `play.program` | | `F0 43 10 58 03 00 00 00 00 00 00 7F F7` | documented |
| M9 | `play.*` | F2 | `play.sample` | | `F0 43 10 58 03 01 00 00 00 00 00 7F F7` | documented |
| M10 | `play.*` | F3 | `play.easyedit` | | `F0 43 10 58 03 02 00 00 00 00 00 7F F7` | documented |
| M11 | `play.*` | F4 | `play.effect` | | `F0 43 10 58 03 03 00 00 00 00 00 7F F7` | documented |
| M12 | `play.*` | F5 | `play.setup` | | `F0 43 10 58 03 04 00 00 00 00 00 7F F7` | documented |
| M13 | `play.*` | F6 | `play.control` | | `F0 43 10 58 03 05 00 00 00 00 00 7F F7` | documented |
| M14 | `edit.*` | F1 | `edit.trimloop` | | `F0 43 10 58 03 00 00 00 00 00 00 7F F7` | documented |
| M15 | `edit.*` | F2 | `edit.mapout` | | `F0 43 10 58 03 01 00 00 00 00 00 7F F7` | documented |
| M16 | `edit.*` | F3 | `edit.filter` | | `F0 43 10 58 03 02 00 00 00 00 00 7F F7` | documented |
| M17 | `edit.*` | F4 | `edit.eg` | | `F0 43 10 58 03 03 00 00 00 00 00 7F F7` | documented |
| M18 | `edit.*` | F5 | `edit.lfo` | | `F0 43 10 58 03 04 00 00 00 00 00 7F F7` | documented |
| M19 | `edit.*` | F6 | `edit.midictrl` | | `F0 43 10 58 03 05 00 00 00 00 00 7F F7` | documented |
| M20 | `rec.*` | F1 | `rec.record` | | `F0 43 10 58 03 00 00 00 00 00 00 7F F7` | documented |
| M21 | `rec.*` | F2 | `rec.setup` | | `F0 43 10 58 03 01 00 00 00 00 00 7F F7` | documented |
| M22 | `rec.*` | F3 | `rec.trigger` | | `F0 43 10 58 03 02 00 00 00 00 00 7F F7` | documented |
| M23 | `rec.*` | F4 | `rec.effect` | | `F0 43 10 58 03 03 00 00 00 00 00 7F F7` | documented |
| M24 | `rec.*` | F5 | `rec.extctrl` | | `F0 43 10 58 03 04 00 00 00 00 00 7F F7` | documented |
| M25 | `rec.*` | F6 | `rec.monitor` | | `F0 43 10 58 03 05 00 00 00 00 00 7F F7` | documented |
| M26 | `disk.*` | F1 | `disk.program` | | `F0 43 10 58 03 00 00 00 00 00 00 7F F7` | documented |
| M27 | `disk.*` | F2 | `disk.sample` | | `F0 43 10 58 03 01 00 00 00 00 00 7F F7` | documented |
| M28 | `disk.*` | F3 | `disk.sequence` | | `F0 43 10 58 03 02 00 00 00 00 00 7F F7` | documented |
| M29 | `disk.*` | F4 | `disk.volume` | | `F0 43 10 58 03 03 00 00 00 00 00 7F F7` | documented |
| M30 | `disk.*` | F5 | `disk.disk` | | `F0 43 10 58 03 04 00 00 00 00 00 7F F7` | documented |
| M31 | `disk.*` | F6 | `disk.import` | | `F0 43 10 58 03 05 00 00 00 00 00 7F F7` | documented |
| M32 | `utility.*` | F1 | `utility.totaleq` | | `F0 43 10 58 03 00 00 00 00 00 00 7F F7` | documented |
| M33 | `utility.*` | F2 | `utility.panelplay` | | `F0 43 10 58 03 01 00 00 00 00 00 7F F7` | documented |
| M34 | `utility.*` | F3 | `utility.sequence` | | `F0 43 10 58 03 02 00 00 00 00 00 7F F7` | documented |
| M35 | `utility.*` | F4 | `utility.master` | | `F0 43 10 58 03 03 00 00 00 00 00 7F F7` | documented |
| M36 | `utility.*` | F5 | `utility.system` | | `F0 43 10 58 03 04 00 00 00 00 00 7F F7` | documented |
| M37 | `utility.*` | F6 | `utility.midi` | | `F0 43 10 58 03 05 00 00 00 00 00 7F F7` | documented |
| M38 | `play.*` | COMMAND/EXIT | `command` | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M39 | `edit.*` | COMMAND/EXIT | `command` | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M40 | `utility.*` | COMMAND/EXIT | `command` | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M41 | `disk.*` | COMMAND/EXIT | `diskcommand` | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M42 | `command` | COMMAND/EXIT | back | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M43 | `diskcommand` | COMMAND/EXIT | back | | `F0 43 10 58 03 06 00 00 00 00 00 7F F7` | documented |
| M44 | `diskcommand` | knob 4 press | `diskcommand.format` | FORMAT highlighted | `F0 43 10 58 03 11 00 00 00 00 00 7F F7` | documented |
| M45 | `diskcommand` | knob 1 turn then knob 4 press | `diskcommand.loados` | LOAD OS on the second line | unknown | documented |
| M46 | `diskcommand.format` | knob 1 (EXEC), knob 5 (YES) | same | formats the drive | unknown | documented |
| M47 | `diskcommand.loados` | knob 5 (EXEC), knob 5 (YES) | same | loads the OS file, then asks whether to write it | unknown | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a volume | `disk.volume` | choose it, load all | documented |
| T2 | Import a WAV or another maker's sample | `disk.import` | choose the file | documented |
| T3 | Save everything | `diskcommand` | SAVE, choose the volume | documented |
| T4 | Set the device number for SysEx | `utility.midi` | Device#; Bulk Protect off to receive dumps | documented |
| T5 | Update the OS | `diskcommand.loados` | see [boot-and-firmware.md](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#a4000a5000) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M2 | every setting and all memory back to factory values | documented |
| K2 | M46 | erases the drive | documented |
| K3 | M47 | erases memory, then rewrites the flash if YES is pressed | documented |
| K4 | `command`, DELETE | removes samples or sequences from memory | documented |
| K5 | Switch remote with knob turns | the same turn sets a different parameter on every page; a script that is lost can change anything | inferred |

## Remote navigation

Yes for pressing: every key and knob has a documented switch-remote message ([midi-documented.md](https://wiki.jamtronix.com/a5000/midi-documented/index.md#switch-remote)), and
objects and parameters can also be set directly by parameter change. No for reading: nothing returns the display, the lamps or which page
is shown. A script can find a known place by pressing a mode key and then an F key, which always opens the same function (inferred), and can
check the effect of an edit by asking for the parameter or the object's bulk dump.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `diskcommand.loados` after YES | the flash is being written; the unit must be restarted by hand | yes, with M47 | power switch, after the lamps light | documented |
| X2 | Disk operations | the unit is busy and may not take keys until the drive answers | yes | wait | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The pages inside each function, and the A3000's own layout |
| Q2 | Whether a remote press works while a command's confirmation is shown |
| Q3 | What Test Entry (see [midi-undocumented.md](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#messages)) shows on the screen |
