# Roland S-220, MKS-100 and S-10: menu map

The S-220's front panel as its owner's manual describes it (MIDI implementation 1.00); the MKS-100 and S-10 have
the same modes with fewer keys and no Multi or Level pages. Complete at the level of modes and their entry pages;
the parameters inside each page are stepped with FORWARD and BACKWARD and are not listed one by one. Nothing was
watched on a unit. The remote column gives the documented edit-mode SysEx for device ID 0 (basic channel 1); the
last byte before `F7` is the checksum.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Structure keys (A, B, C, D, AB, CD, ABCD, A/B, C/D, AB/CD, A/B/C/D) | choose how the four banks are played; select a bank when editing | program change ([C6](https://wiki.jamtronix.com/s-220/midi-documented/index.md#C6)) | documented |
| C2 | MULTI | Multi modes 1 to 5, a different MIDI channel per structure | `00 10 05` ([X18](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X18)) | documented |
| C3 | F1/▶, F2/◀ | prefixes that open a key's second and third pages; cursor right and left | parameter select 6, 7 ([X21](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X21)) | documented |
| C4 | TUNE, PERFORMANCE, PARAMETER, MIDI, LEVEL | open the edit pages | edit mode change ([X20](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X20)) | documented |
| C5 | FORWARD, BACKWARD | step to the next or previous parameter; held with F1 or F2 they jump | parameter select 0–5 ([X21](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X21)) | documented |
| C6 | Alpha dial | change the value | alpha-dial edit ([X23](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X23)) | documented |
| C7 | MODE/MINIMUM, STAND-BY/CANCEL, START/MAXIMUM | sampling controls; while editing, minimum, cancel and maximum | value edit 0–2 ([X22](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X22)) | documented |
| C8 | ENTER | confirm and leave a page; sent as the write request | `00 10 00` ([X13](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X13)) | documented |
| C9 | RECORDING, MODIFY, SEPARATE | sampling, wave modification, split a structure across two outputs | none | documented |
| C10 | LOAD, SAVE | Quick Disk; on a parameter page they also request or send that parameter by SysEx | none | documented |
| C11 | VOLUME, REC LEVEL, limiter switch | output level, input gain, input limiter | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> tune: TUNE
    play --> perf: PERFORMANCE
    play --> wave: PARAMETER
    play --> midi: MIDI
    play --> level: LEVEL
    play --> multi: MULTI
    play --> rec: RECORDING
    play --> modify: MODIFY
    play --> load: F1 then LOAD
    play --> save: SAVE
    tune --> play: ENTER
    perf --> play: ENTER
    wave --> play: ENTER
    midi --> play: ENTER
    level --> play: ENTER
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the sound name and structure | (home) | structure, by its keys | documented |
| S2 | `tune` | master tune | TUNE | the tuning in cents | documented |
| S3 | `perf.params` | performance parameters | PERFORMANCE | vibrato, arpeggio settings, detune, delay, trigger | documented |
| S4 | `perf.bend` | bend range | F1 then PERFORMANCE | 0–12 semitones | documented |
| S5 | `perf.arpeggio` | arpeggio on or off | F2 then PERFORMANCE | on, off | documented |
| S6 | `wave.params` | wave parameters, with the bank being edited | PARAMETER | loop, tune, scan, start, envelope and the rest | documented |
| S7 | `wave.split` | split points, the top key of each bank | F1 then PARAMETER | split keys | documented |
| S8 | `midi.functions` | MIDI functions | MIDI | channel, receive switches, SysEx, key range, mode | documented |
| S9 | `midi.transfer` | data transfer pages: one-way or handshake, send or receive | F1 then MIDI | which transfer; ENTER starts it | documented |
| S10 | `midi.progtable` | program-change table | F2 then MIDI | browse only | documented |
| S11 | `level` | output levels, balance and their aftertouch control | LEVEL | levels | documented |
| S12 | `multi` | the Multi mode | MULTI | MULTI-1 to 5 | documented |
| S13 | `rec.standby` | the bank to sample, flashing | RECORDING | key, trigger mode, sampling clock | documented |
| S14 | `modify` | wave modify factors: level, reverse, auto loop, copy, swap, digital filter, mix, combine | MODIFY | the factor | documented |
| S15 | `load.monitor` | the disk's sound name and target bank, not yet loaded | F1 then LOAD | — | documented |
| S16 | `save` | the bank to save and its file name | SAVE | file name by alpha dial and ▶ | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | documented |
| M2 | `play` | TUNE | `tune` | | `F0 41 00 10 12 00 11 00 01 6E F7` | documented |
| M3 | `play` | PERFORMANCE | `perf.params` | | `F0 41 00 10 12 00 11 00 02 6D F7` | documented |
| M4 | `play` | F1 then PERFORMANCE | `perf.bend` | or PERFORMANCE twice | `F0 41 00 10 12 00 11 00 08 67 F7` | documented |
| M5 | `play` | F2 then PERFORMANCE | `perf.arpeggio` | or PERFORMANCE three times | `F0 41 00 10 12 00 11 00 09 66 F7` | documented |
| M6 | `play` | PARAMETER | `wave.params` | | `F0 41 00 10 12 00 11 00 04 6B F7` | documented |
| M7 | `play` | F1 then PARAMETER | `wave.split` | or PARAMETER twice | `F0 41 00 10 12 00 11 00 06 69 F7` | documented |
| M8 | `play` | MIDI | `midi.functions` | | `F0 41 00 10 12 00 11 00 03 6C F7` | documented |
| M9 | `play` | F1 then MIDI | `midi.transfer` | | `F0 41 00 10 12 00 10 02 00 6E F7` | documented (the remote enters bulk-dump mode directly, [X15](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X15)) |
| M10 | `play` | F2 then MIDI | `midi.progtable` | | `F0 41 00 10 12 00 11 00 05 6A F7` | documented |
| M11 | `play` | LEVEL | `level` | | `F0 41 00 10 12 00 11 00 0A 65 F7` | documented |
| M12 | `play` | MULTI | `multi` | | none | documented |
| M13 | `play` | RECORDING | `rec.standby` | a bank chosen first | none | documented |
| M14 | `play` | MODIFY | `modify` | a structure chosen first | none | documented |
| M15 | `play` | F1 then LOAD | `load.monitor` | a disk inserted | none | documented |
| M16 | `play` | SAVE | `save` | a bank chosen | none | documented |
| M17 | `tune`, `perf.*`, `wave.*`, `midi.functions`, `midi.progtable`, `level`, `multi` | ENTER | `play` | | `F0 41 00 10 12 00 11 00 00 6F F7` | documented (ENTER ends each page); inferred (the return to play) |
| M18 | `perf.*`, `wave.*`, `midi.functions`, `level` | FORWARD | same | next parameter | `F0 41 00 10 12 00 11 01 03 6B F7` | documented |
| M19 | `perf.*`, `wave.*`, `midi.functions`, `level` | BACKWARD | same | previous parameter | `F0 41 00 10 12 00 11 01 02 6C F7` | documented |
| M20 | `midi.functions` | MIDI+ENTER | `play` | resets the MIDI functions | none | documented |
| M21 | `tune` | TUNE+ENTER | `play` | master tune to 0 | none | documented |
| M22 | `load.monitor` | LOAD | `play` | loads the disk | none | documented |
| M23 | `save` | SAVE | `play` | writes the disk | none | documented |
| M24 | `midi.transfer` | ENTER | same | starts the transfer shown | none | documented |
| M25 | `midi.transfer` | A | `play` | any structure key stops a transfer | `F0 41 00 10 4F F7` | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a sound | `play` | insert the disk, LOAD | documented |
| T2 | Sample into a bank | `rec.standby` | choose the clock and trigger, START | documented |
| T3 | Set the MIDI channel | `midi.functions` | first parameter, alpha dial, ENTER | documented |
| T4 | Send a bank to another S-10 family unit | `midi.transfer` | choose the send page, ENTER on the receiver first for handshake | documented |
| T5 | Edit a loop | `wave.params` | choose the bank with ▶ and ◀, step to the loop fields | documented |
| T6 | Read the firmware version | none | send an RQ1 for `00 09 30`, size 16 ([X12](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X12)) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M20 | every MIDI function except the basic channel back to default | documented |
| K2 | M23 | overwrites the side of the disk, after asking unless quick saving (F1 before SAVE) | documented |
| K3 | `rec.standby` | sampling replaces the bank | documented |
| K4 | `modify` | rewrites the sample data; Roland asks for a backup disk first | documented |
| K5 | M24 | on a receive page, the incoming dump replaces the banks and parameters | documented |
| K6 | M22 | loading replaces the bank and, unless F2 is pressed first, the performance parameters | documented |

## Remote navigation

Yes for pressing, largely: the S-220's edit-control block ([midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md#edit-control-00-11-00-s-220))
enters every edit mode, steps through parameters as the keys do and sets values, and the unit answers every change
with a DT1, so a script can follow the value it changed. Yes, partly, for reading: the current edit mode can be
requested at `00 11 00`, the current parameter at `00 11 06`, and the LCD message buffers at `00 11 10` and `00 11 20`;
whether the buffers hold the normal display, or only text a sender wrote, is not stated. Recording, wave modify,
load and save have no remote. The MKS-100 and S-10 manuals document none of this block.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `midi.transfer` waiting for data | in bulk-dump mode only transfer messages are taken; notes and edits are ignored | yes, with M9's message | send RJC (M25), or finish the transfer | documented |
| X2 | `modify` | no sound is made while it is open, and it has no remote | no | a hand on ENTER or a structure key | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Where ENTER leaves each page: the play display or the previous page |
| Q2 | What edit mode 11 (utility) shows; whether it is the wave modify menu |
| Q3 | Whether a requested message buffer returns the normal display text |
| Q4 | The MKS-100's and S-10's own page lists |
