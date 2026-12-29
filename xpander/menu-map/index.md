# Oberheim Xpander and Matrix-12: menu map

The Xpander's page system as its owner's manual (first edition, 1984) and service manual describe it; the Matrix-12
has the same pages with more zones, a MISC master page and a voice-board key. Complete at the level of pages, master
sub-pages and service tests; the controls on each page are not listed. Nothing was watched on a unit. Remote moves use
Oberheim's documented page select (`0B`) and programmer-switch (`0D`) messages for device number 2; the sub-page byte
`00` sent with each page select is our assumption, as the specification does not list sub-page numbers.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Page buttons: VCO 1, VCO 2, VCF/VCA, FM/LAG, ENV X, LFO X, TRACK X, RAMP X, MISC | select a single-patch page; ENV, LFO, TRACK and RAMP take a number from the X SELECT keys | page select `0B` ([X8](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X8)) | documented |
| C2 | Multi-patch page buttons (right side): VOLUME, PAN, TRANSPOSE, VIB, CV/MIDI, ZONES, MISC | select a multi-patch page, in multi mode | page select `0B` | documented |
| C3 | TUNE PAGE, MASTER PAGE | the tune and master pages; TUNE PAGE also silences sustaining envelopes | page select `0B` | documented |
| C4 | PAGE 2 | second page of the current page; back from a modulation page; aborts a cassette transfer | none documented | documented |
| C5 | Six buttons above and six below the displays | switches and choices shown on the page; a button under a modulatable control opens its modulation page | page edit `0A`, ids `00`–`05` and `08`–`0D` ([X7](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X7)) | documented |
| C6 | Six step encoders | change the value above each | page edit `0A`, ids `18`–`1D` | documented |
| C7 | Programmer: SINGLE, MULTI, keypad 0–9, + and −, STORE | patch mode, patch number, store | `0D` ([X10](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X10)), `0E` ([X11](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X11)), program change, `07` ([X6](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X6)) | documented |
| C8 | Patch edit keys, voices 1–6 | select which voices a multi patch's edits apply to | `0D` | documented |
| C9 | Modulation source and X SELECT keys, VALUE X, CLEAR | choose a modulation source or a numbered generator; type a value; clear an amount or a modulation | modulation edit `0F` ([X12](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X12)) | documented |
| C10 | Master volume | output level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> single: power
    off --> reset: power-on with CLEAR
    reset --> single: YES or NO
    single --> multi: MULTI
    multi --> single: SINGLE
    single --> tune: TUNE PAGE
    single --> master: MASTER PAGE
    multi --> master: MASTER PAGE
    master --> midi: MIDI
    master --> cass: CASS
    master --> service: PAGE 2 then SERVICE
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `single.vco1` | VCO 1 page of the selected single patch | (home) | frequency, detune, pulse width, volume; waveforms and sync on Page 2 | documented |
| S2 | `single.vco2` | VCO 2 page | VCO 2 | the same for VCO 2 | documented |
| S3 | `single.vcf` | VCF/VCA page | VCF/VCA | cutoff, resonance, VCA 1 and 2, filter mode | documented |
| S4 | `single.fmlag` | FM/LAG page | FM/LAG | FM amount and destination, lag | documented |
| S5 | `single.env` | envelope page, the one chosen by X SELECT | ENV X | delay, attack, decay, sustain, release, modes | documented |
| S6 | `single.lfo` | LFO page | LFO X | speed, shape, retrigger, sampling | documented |
| S7 | `single.track` | tracking generator page | TRACK X | input and five points | documented |
| S8 | `single.ramp` | ramp page | RAMP X | rate and trigger | documented |
| S9 | `single.misc` | MISC page | MISC | patch name | documented |
| S10 | `multi.volume` | multi-patch volume page | MULTI, VOLUME | volume per voice | documented |
| S11 | `multi.pan` | pan page | MULTI, PAN | pan per voice | documented |
| S12 | `multi.transpose` | transpose page | MULTI, TRANSPOSE | transpose per voice | documented |
| S13 | `multi.vib` | vibrato page | MULTI, VIB | the multi-patch vibrato | documented |
| S14 | `multi.cvmidi` | voice assignment | MULTI, CV/MIDI | each voice's control source: a CV, a MIDI channel or a zone | documented |
| S15 | `multi.zones` | zones | MULTI, ZONES | zone inputs, limits and assignment modes | documented |
| S16 | `tune` | tune page | TUNE PAGE | master tune (±31, a quarter-tone), master transpose, auto-tune ALL or one function | documented |
| S17 | `master.main` | master page | MASTER PAGE | chooses CHAIN, MIDI, GATE, CASS and the master multi pages | documented |
| S18 | `master.chain` | program chain | MASTER PAGE, CHAIN | the chain | documented |
| S19 | `master.gate` | gate and trigger polarity; CV debounce on Page 2 | MASTER PAGE, GATE | polarities | documented |
| S20 | `master.page2` | voices on/off, service, version | MASTER PAGE, PAGE 2 | — | documented |
| S21 | `master.voices` | voices on/off | MASTER PAGE, PAGE 2, VOICES | voices enabled, and those failed by tuning | documented |
| S22 | `master.version` | software versions | MASTER PAGE, PAGE 2, VERSION | — | documented |
| S23 | `midi.main` | MIDI page | MASTER PAGE, MIDI | basic channel | documented |
| S24 | `midi.ctrls` | controller assignment | MASTER PAGE, MIDI, CTRLS | lever, pedal and pressure sources | documented |
| S25 | `midi.enables` | MIDI enables | MASTER PAGE, MIDI, ENABLES | SYSTEMX, XMITCV, ECHO, CONTROL, PATCH, velocity, CV mode, defaults | documented |
| S26 | `midi.send` | send patch | MASTER PAGE, MIDI, SEND | destination number | documented |
| S27 | `midi.reset` | MIDI reset, asking YES or NO | MASTER PAGE, MIDI, RESET | — | documented |
| S28 | `cass.main` | cassette page | MASTER PAGE, CASS | TO CASS, CHECK CASS, FROM TAPE | documented |
| S29 | `cass.save` | displays dark, Page 2 LED blinking per patch | MASTER PAGE, CASS, TO CASS | — | documented |
| S30 | `cass.check` | the same, while checking a tape | MASTER PAGE, CASS, CHECK CASS | — | documented |
| S31 | `cass.load` | load choices: ALL, ONE, SINGLE, MULTI, CHAIN, GLOBAL | MASTER PAGE, CASS, FROM TAPE | which data | documented |
| S32 | `service.menu` | service items | MASTER PAGE, PAGE 2, SERVICE | the test | documented |
| S33 | `service.mem` | main memory test results | MASTER PAGE, PAGE 2, SERVICE, MEM | — | documented |
| S34 | `service.vmem` | voice memory test, about 20 s | MASTER PAGE, PAGE 2, SERVICE, VMEM | — | documented |
| S35 | `service.led` | LED test | MASTER PAGE, PAGE 2, SERVICE, LED | — | documented |
| S36 | `service.disp` | display test | MASTER PAGE, PAGE 2, SERVICE, DISP | — | documented |
| S37 | `service.dac` | DAC offset or monotonicity test | MASTER PAGE, PAGE 2, SERVICE, DAC OFFSET | — | documented |
| S38 | `service.untune` | auto-tune corrections cleared | MASTER PAGE, PAGE 2, SERVICE, UNTUNE | — | documented |
| S39 | `reset.prompt` | asks whether to reset memory, patches unaffected | power-on: CLEAR | YES or NO | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `single.*` | the page and mode in use at switch-off | none | documented (Matrix-12 manual) |
| M2 | `off` | power-on: CLEAR | `reset.prompt` | | none | documented |
| M3 | `reset.prompt` | YES | `single.vco1` | resets settings, single patch 00 with OBERHEIM | none | documented (patch); inferred (the page) |
| M4 | `reset.prompt` | NO | `single.*` | cancels | none | documented |
| M5 | `single.*`, `tune`, `master.*` | VCO 1 | `single.vco1` | single mode | `F0 10 02 0B 20 00 F7` | documented |
| M6 | `single.*`, `tune`, `master.*` | VCO 2 | `single.vco2` | single mode | `F0 10 02 0B 21 00 F7` | documented |
| M7 | `single.*`, `tune`, `master.*` | VCF/VCA | `single.vcf` | single mode | `F0 10 02 0B 22 00 F7` | documented |
| M8 | `single.*`, `tune`, `master.*` | FM/LAG | `single.fmlag` | single mode | `F0 10 02 0B 23 00 F7` | documented |
| M9 | `single.*`, `tune`, `master.*` | ENV X | `single.env` | single mode | `F0 10 02 0B 28 00 F7` | documented (envelope 1's page number) |
| M10 | `single.*`, `tune`, `master.*` | LFO X | `single.lfo` | single mode | `F0 10 02 0B 30 00 F7` | documented (LFO 1's page number) |
| M11 | `single.*`, `tune`, `master.*` | TRACK X | `single.track` | single mode | `F0 10 02 0B 38 00 F7` | documented (tracking 1's page number) |
| M12 | `single.*`, `tune`, `master.*` | RAMP X | `single.ramp` | single mode | `F0 10 02 0B 40 00 F7` | documented (ramp 1's page number) |
| M13 | `single.*`, `tune`, `master.*` | MISC | `single.misc` | single mode | `F0 10 02 0B 59 00 F7` | documented (the Xpander name page) |
| M14 | `single.*`, `tune`, `master.*` | MULTI | `multi.*` | | `F0 10 02 0D 02 00 F7` | documented |
| M15 | `multi.*`, `master.*` | SINGLE | `single.*` | | `F0 10 02 0D 01 00 F7` | documented |
| M16 | `multi.*` | VOLUME | `multi.volume` | multi mode | `F0 10 02 0B 67 00 F7` | documented |
| M17 | `multi.*` | PAN | `multi.pan` | multi mode | `F0 10 02 0B 61 00 F7` | documented |
| M18 | `multi.*` | TRANSPOSE | `multi.transpose` | multi mode | `F0 10 02 0B 60 00 F7` | documented |
| M19 | `multi.*` | VIB | `multi.vib` | multi mode | `F0 10 02 0B 68 00 F7` | documented |
| M20 | `multi.*` | CV/MIDI | `multi.cvmidi` | multi mode | `F0 10 02 0B 62 00 F7` | documented |
| M21 | `multi.*` | ZONES | `multi.zones` | multi mode | `F0 10 02 0B 63 00 F7` | documented |
| M22 | any | TUNE PAGE | `tune` | | `F0 10 02 0B 01 00 F7` | documented |
| M23 | any | MASTER PAGE | `master.main` | | `F0 10 02 0B 00 00 F7` | documented |
| M24 | `master.main` | CHAIN | `master.chain` | | `F0 10 02 0B 02 00 F7` | documented |
| M25 | `master.main` | GATE | `master.gate` | Xpander | `F0 10 02 0B 03 00 F7` | documented |
| M26 | `master.main` | PAGE 2 | `master.page2` | | none | documented |
| M27 | `master.page2` | VOICES | `master.voices` | | `F0 10 02 0B 04 00 F7` | documented |
| M28 | `master.page2` | VERSION | `master.version` | | `F0 10 02 0B 1D 00 F7` | documented |
| M29 | `master.main` | MIDI | `midi.main` | | `F0 10 02 0B 05 00 F7` | documented |
| M30 | `midi.*` | CTRLS | `midi.ctrls` | | `F0 10 02 0B 17 00 F7` | documented |
| M31 | `midi.*` | ENABLES | `midi.enables` | | `F0 10 02 0B 18 00 F7` | documented |
| M32 | `midi.*` | SEND | `midi.send` | | none | documented (not reachable by MIDI) |
| M33 | `midi.*` | RESET | `midi.reset` | | `F0 10 02 0B 1A 00 F7` | documented |
| M34 | `midi.reset` | YES | `midi.main` | all notes off, MIDI settings to default | none | documented (action); inferred (the page after) |
| M35 | `master.main` | CASS | `cass.main` | | `F0 10 02 0B 06 00 F7` | documented |
| M36 | `cass.main` | TO CASS | `cass.save` | | `F0 10 02 0B 07 00 F7` | documented (button); inferred (that page `07` starts it) |
| M37 | `cass.main` | CHECK CASS | `cass.check` | | `F0 10 02 0B 08 00 F7` | documented (button); inferred (remote) |
| M38 | `cass.main` | FROM TAPE | `cass.load` | | `F0 10 02 0B 09 00 F7` | documented (button); inferred (remote) |
| M39 | `cass.save`, `cass.check`, `cass.load` | PAGE 2 | `cass.main` | aborts; also needed after DATA COMPLETE | none | documented |
| M40 | `master.page2` | SERVICE | `service.menu` | | none | documented |
| M41 | `service.*` | MEM | `service.mem` | Memory Protect off | none | documented |
| M42 | `service.*` | VMEM | `service.vmem` | | none | documented |
| M43 | `service.*` | LED | `service.led` | | none | documented |
| M44 | `service.*` | DISP | `service.disp` | | none | documented |
| M45 | `service.*` | DAC OFFSET | `service.dac` | | none | documented |
| M46 | `service.*` | UNTUNE | `service.untune` | | none | documented |
| M47 | `tune` | ALL | same | tunes everything, about a minute | `F6` (tune request, [C8](https://wiki.jamtronix.com/xpander/midi-documented/index.md#C8)) | documented |
| M48 | `single.*`, `multi.*` | STORE+digits | same | stores the edit buffer | `F0 10 02 07 pp F7` | documented |
| M49 | `single.*`, `multi.*` | STORE+CLEAR | `single.vco1` | the OBERHEIM basic patch | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Turn on SysEx | `midi.enables` | underline SYSTEMX | documented |
| T2 | Tune | `tune` | ALL, or one function | documented |
| T3 | Back up to tape | `cass.save` | record; the Page 2 LED blinks per patch | documented |
| T4 | Read the software versions | `master.version` | — | documented |
| T5 | Test the memories | `service.mem`, `service.vmem` | read the result | documented |
| T6 | Show text on the displays | none | send `F0 10 02 05 01` and up to 80 characters ([X5](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X5)) | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M3 | resets every setting except the patches | documented |
| K2 | M34 | MIDI settings back to default; SYSTEMX goes off, so further SysEx is ignored | documented |
| K3 | `service.untune` | clears all auto-tune corrections until the next tune all | documented |
| K4 | `cass.load` | loading replaces patches, chain or globals | documented |
| K5 | M48 | overwrites the patch at that number | documented |
| K6 | M49 | replaces the edit buffer with the basic patch | documented |

## Remote navigation

Yes for pressing: with SYSTEMX on, page select reaches every page that has a number, the page-edit message presses
the twelve page buttons and turns the six encoders, and the programmer, store, copy and modulation messages cover the
rest ([midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md#sysex)). PAGE 2, the service items and SEND have no documented message.
No for reading: no message returns the displays or the current page; a script knows where it is only from the last
page it selected, and the unit's own echo of panel actions when someone presses keys. The display-control message can
put text on the middle displays, which is a way to tell a person what a script is doing.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `cass.save`, `cass.check`, `cass.load` | the displays go dark and the unit waits on tape; only PAGE 2 aborts | perhaps, if page select with `07`–`09` starts them (untried) | PAGE 2 by hand | documented (the wait); inferred (remote entry) |
| X2 | `midi.reset` after YES | SYSTEMX is off afterwards, so the script loses control | yes, page `1A` then a page-edit press on YES (untried) | a hand on the MIDI enables page | inferred |

`service.vmem` and `tune` are slow (about 20 seconds and a minute) but end by themselves.

## Open questions

| ID | Question |
|---|---|
| Q1 | The sub-page numbers for page select, and whether `00` is always valid |
| Q2 | The physical labels of the multi-patch page buttons, shared or separate from the single-patch ones |
| Q3 | Which page the unit shows after a memory reset and after a MIDI reset |
| Q4 | The Matrix-12's extra pages (zones 4 to 6, MISC master page) and its seven service routines |
