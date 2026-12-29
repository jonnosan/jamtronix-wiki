# Orbit 9090: menu map

How to get to every screen of an Orbit running **OS V2.00**. Page names, page order and cursor positions were read from
the firmware; names and order agree with the V2 manual, which doesn't give cursor positions. The main screen and all 77
Master and Edit pages were then walked on a unit over SysEx, and agreed. The map is complete for the main screen, the Master and Edit menus and the Beats screen. The diagnostics menu
and the hidden credits are entered here but not walked. The V1 firmware has fewer Master pages and was not read.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route orbit-9090 STATE`
prints a route.

## Panel

Remote messages are complete, with device ID 0 (`dd` = `00`); see
[midi-undocumented.md](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md), R1 and R2.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MASTER | opens or closes the Master menu; its LED shows it is open | `F0 18 0A 00 19 00 F7` | documented; code |
| C2 | EDIT | opens or closes the Edit menu; its LED shows it is open | `F0 18 0A 00 19 01 F7` | documented; code |
| C3 | ENTER | (Home/Enter) while its LED flashes or is lit: does what the page offers. **LED off: puts the cursor back on the page title** (on the main screen, on the preset number) | `F0 18 0A 00 19 02 F7` | documented (the first); code (the second: 0xE784, 0xE6EC) |
| C4 | CURSOR < / CURSOR > | previous / next field. The fields go round; on the Master and Edit pages the title is one of the stops | `F0 18 0A 00 19 04 F7` (CURSOR > only) | documented (next); code (previous: 0x6C66); measured 10 Dec 2026 (remote) |
| C5 | WHEEL | the data wheel. On the page title it changes page; on a field it changes the value. Turning fast skips values | `F0 18 0A 00 19 05 F7` up, `F0 18 0A 00 19 03 F7` down, one step each | documented; code |
| C6 | CURSOR >+WHEEL | moves the cursor both ways | none | documented |
| C7 | ENTER+WHEEL | on the main screen: changes the preset bank, 128 presets a step | none | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> main: power-on
    off --> diagnostics: hold both cursors
    main --> master: MASTER
    master --> main: MASTER
    main --> edit: EDIT
    edit --> main: EDIT
    master --> edit: EDIT
    edit --> master: MASTER
    main --> beats: MASTER+EDIT
    beats --> main: MASTER+EDIT
    master --> demo: ENTER on DEMO SEQUENCE
    demo --> master: ENTER
    credits --> main: ENTER
    main --> credits: MASTER+CURSOR >+EDIT
```

## States

"You see" gives the fixed text of the two 16-character lines, with the values left out; `→` is the LCD's arrow
(character `7E` in a screen dump). "Cursor stops" are the positions the cursor takes, 0–31 (0–15 is the top line), as
the last-but-one byte of a screen dump reports them. Every Master and Edit page also has stop 0, the page title [code; measured 17 Dec 2026].

| ID | State | You see | Path | Set here | Cursor stops | Tag |
|---|---|---|---|---|---|---|
| S1 | `main` | `C   Vol    Pan` / the preset's number and name; both menu LEDs off | (home) | MIDI channel; its volume, pan and preset | 1, 7, 15, 16 | documented; code; measured 10 Dec 2026 |
| S2 | `master.master-tune` | `MASTER TUNE` | MASTER, WHEEL to page | master tuning, ±1 semitone in 64ths | 17 | code; documented; measured 17 Dec 2026 |
| S3 | `master.transpose` | `TRANSPOSE` / `semitones` | MASTER, WHEEL to page | transpose everything, ±12 semitones | 17 | code; documented; measured 17 Dec 2026 |
| S4 | `master.global-bend` | `GLOBAL BEND` / `+/- semitones` | MASTER, WHEEL to page | pitch bend range for presets set to "global" | 20 | code; documented; measured 17 Dec 2026 |
| S5 | `master.global-vel-curve` | `GLOBAL VEL CURVE` | MASTER, WHEEL to page | velocity curve for presets set to "global" (off or 1–8) | 16 | code; documented; measured 17 Dec 2026 |
| S6 | `master.mix-output` | `MIX OUTPUT` / `channel :` | MASTER, WHEEL to page | MIDI channel; its output: from the preset, Main, Sub 1 or Sub 2 | 24, 28 | code; documented; measured 17 Dec 2026 |
| S7 | `master.midi-mode` | `MIDI MODE ID` | MASTER, WHEEL to page | MIDI mode (Omni, Poly, Multi, Mono); SysEx device ID 0–15 | 16, 29 | code; documented; measured 17 Dec 2026 |
| S8 | `master.midi-mode-change` | `MIDI MODE CHANGE` | MASTER, WHEEL to page | whether MIDI mode messages are obeyed | 16 | code; documented; measured 17 Dec 2026 |
| S9 | `master.midi-overflow` | `MIDI OVERFLOW` | MASTER, WHEEL to page | pass notes beyond the voice limit on to MIDI OUT | 16 | code; documented; measured 17 Dec 2026 |
| S10 | `master.midi-enable` | `MIDI ENABLE` / `channel :` | MASTER, WHEEL to page | MIDI channel; receive on or off | 24, 28 | code; documented; measured 17 Dec 2026 |
| S11 | `master.midi-bank` | `MIDI BANK` / `channel :` | MASTER, WHEEL to page | MIDI channel; its preset bank 0–4 | 24, 28 | code; documented; measured 17 Dec 2026 |
| S12 | `master.midi-program-map` | `MIDI PROG→PRESET` / `→` | MASTER, WHEEL to page | incoming program number; the preset it selects | 21, 27 | code; documented; measured 17 Dec 2026 |
| S13 | `master.preset-change` | `PRESET CHANGE` / `channel :` | MASTER, WHEEL to page | MIDI channel; program changes obeyed or not | 24, 28 | code; documented; measured 17 Dec 2026 |
| S14 | `master.controller-numbers` | `CONTROLLER# ABCD` | MASTER, WHEEL to page | the CC numbers of realtime controllers A, B, C and D | 16, 20, 24, 28 | code; documented; measured 17 Dec 2026 |
| S15 | `master.x-factor-control` | `X FACTOR CONTROL` / `up: down:` | MASTER, WHEEL to page | which controllers shift the X-Factor up and down while they are raised (CC 0–31, mono pressure, pitch wheel or off) | 19, 29 | code; documented; measured 17 Dec 2026 |
| S16 | `master.tempo-control` | `TEMPO CONTROL` / `up: down:` | MASTER, WHEEL to page | which controllers shift the tempo up and down while they are raised (CC 0–31, mono pressure, pitch wheel or off) | 19, 29 | code; documented; measured 17 Dec 2026 |
| S17 | `master.retrigger` | `RETRIGGER` / `ch: rate:` | MASTER, WHEEL to page | retrigger: MIDI channel; rate, a controller, or off | 19, 27 | code; documented; measured 17 Dec 2026 |
| S18 | `master.pitch-wheel-scratch` | `PITCH WH→SCRATCH` / `ch: amt:` | MASTER, WHEEL to page | pitch-wheel scratch: MIDI channel, all or none; amount | 19, 28 | code; documented; measured 17 Dec 2026 |
| S19 | `master.footswitch-numbers` | `FOOTSWITCH #` / `1: 2: 3:` | MASTER, WHEEL to page | the CC numbers of footswitches 1, 2 and 3 | 18, 24, 30 | code; documented; measured 17 Dec 2026 |
| S20 | `master.send-midi-data` | `SEND MIDI DATA` | MASTER, WHEEL to page | what to dump; **ENTER sends it** from MIDI OUT as SysEx | 16 | code; documented; measured 17 Dec 2026 |
| S21 | `master.beats-midi-out` | `BEATS MIDI OUT` | MASTER, WHEEL to page | whether Beats play out of MIDI OUT: no, yes, or yes with the Orbit itself silent | 16 | code; documented; measured 17 Dec 2026 |
| S22 | `master.user-key-tuning` | `USER KEY TUNING` / `Key: -` | MASTER, WHEEL to page | the user tuning table: key; semitone; fine tune in 64ths | 20, 25, 29 | code; documented; measured 17 Dec 2026 |
| S23 | `master.song-start-stop` | `SONG START/STOP` | MASTER, WHEEL to page | whether MIDI Start and Stop run Beats | 16 | code; documented; measured 17 Dec 2026 |
| S24 | `master.global-tempo` | `GLOBAL TEMPO` / `bpm` | MASTER, WHEEL to page | tempo in BPM, or external clock below the lowest value | 16 | code; documented; measured 17 Dec 2026 |
| S25 | `master.beats-control` | `BEATS CONTROL` | MASTER, WHEEL to page | which Beats key (start, stop, mute); its note number | 16, 26 | code; documented; measured 17 Dec 2026 |
| S26 | `master.beats-mode` | `BEATS MODE` | MASTER, WHEEL to page | how tempo, X-Factor and preset follow a new beat number | 16 | code; documented; measured 17 Dec 2026 |
| S27 | `master.demo-sequence` | `DEMO SEQUENCE` / `Start` | MASTER, WHEEL to page | ENTER on "Start" plays the demo | 16 | code; documented; measured 17 Dec 2026 |
| S28 | `master.viewing-angle` | `VIEWING ANGLE` | MASTER, WHEEL to page | LCD viewing angle, −8 to +7 | 17 | code; documented; measured 17 Dec 2026 |
| S29 | `edit.preset-name` | `PRESET NAME` | EDIT, WHEEL to page | the preset's name, 12 characters | 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31 | code; documented; measured 17 Dec 2026 |
| S30 | `edit.instrument-pri` | `INSTRUMENT pri` | EDIT, WHEEL to page | primary instrument | 17 | code; documented; measured 17 Dec 2026 |
| S31 | `edit.instrument-sec` | `INSTRUMENT sec` | EDIT, WHEEL to page | secondary instrument | 17 | code; documented; measured 17 Dec 2026 |
| S32 | `edit.key-range` | `KEY RANGE` / `→` | EDIT, WHEEL to page | key range of the whole preset | 16, 22 | code; documented; measured 17 Dec 2026 |
| S33 | `edit.key-range-pri` | `KEY RANGE pri` / `→` | EDIT, WHEEL to page | key range of the primary layer | 16, 22 | code; documented; measured 17 Dec 2026 |
| S34 | `edit.key-range-sec` | `KEY RANGE sec` / `→` | EDIT, WHEEL to page | key range of the secondary layer | 16, 22 | code; documented; measured 17 Dec 2026 |
| S35 | `edit.tuning-coarse` | `TUNING coarse` / `pri: sec:` | EDIT, WHEEL to page | coarse tuning of each layer, ±36 semitones | 21, 30 | code; documented; measured 17 Dec 2026 |
| S36 | `edit.tuning-fine` | `TUNING fine` / `pri: sec:` | EDIT, WHEEL to page | fine tuning of each layer, ±1 semitone in 64ths | 21, 30 | code; documented; measured 17 Dec 2026 |
| S37 | `edit.volume` | `VOLUME` / `pri: sec:` | EDIT, WHEEL to page | volume of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S38 | `edit.pan` | `PAN` / `pri: sec:` | EDIT, WHEEL to page | pan of each layer, −7 to +7 | 21, 30 | code; documented; measured 17 Dec 2026 |
| S39 | `edit.alt-vol-envelope` | `ALT VOL ENVELOPE` / `pri: sec:` | EDIT, WHEEL to page | whether each layer uses its own envelope instead of the instrument's | 20, 29 | code; documented; measured 17 Dec 2026 |
| S40 | `edit.pri-vol-envelope` | `P: A H D S R` | EDIT, WHEEL to page | primary volume envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S41 | `edit.sec-vol-envelope` | `S: A H D S R` | EDIT, WHEEL to page | secondary volume envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S42 | `edit.delay` | `DELAY` / `pri: sec:` | EDIT, WHEEL to page | delay before each layer sounds | 20, 29 | code; documented; measured 17 Dec 2026 |
| S43 | `edit.sound-start` | `SOUND START` / `pri: sec:` | EDIT, WHEEL to page | how far into the sample each layer starts | 20, 29 | code; documented; measured 17 Dec 2026 |
| S44 | `edit.reverse-sound` | `REVERSE SOUND` / `pri: sec:` | EDIT, WHEEL to page | play each layer backwards | 20, 29 | code; documented; measured 17 Dec 2026 |
| S45 | `edit.solo-mode-pri` | `SOLO MODE pri` | EDIT, WHEEL to page | solo mode of the primary layer | 16 | code; documented; measured 17 Dec 2026 |
| S46 | `edit.solo-mode-sec` | `SOLO MODE sec` | EDIT, WHEEL to page | solo mode of the secondary layer | 16 | code; measured 17 Dec 2026 |
| S47 | `edit.portamento-rate` | `PORTAMENTO RATE` / `pri: sec:` | EDIT, WHEEL to page | portamento rate of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S48 | `edit.chorus` | `CHORUS` / `pri: sec:` | EDIT, WHEEL to page | chorus amount of each layer | 20, 29 | code; documented; measured 17 Dec 2026 |
| S49 | `edit.xfade-mode` | `XFADE MODE` | EDIT, WHEEL to page | how the layers share the keyboard: off, crossfade or switch | 16 | code; documented; measured 17 Dec 2026 |
| S50 | `edit.xfade-direction` | `XFADE DIRECTION` | EDIT, WHEEL to page | crossfade direction | 16 | code; documented; measured 17 Dec 2026 |
| S51 | `edit.xfade-balance` | `XFADE BALANCE` | EDIT, WHEEL to page | crossfade balance point | 16 | code; documented; measured 17 Dec 2026 |
| S52 | `edit.xfade-amount` | `XFADE AMOUNT` | EDIT, WHEEL to page | crossfade width | 16 | code; documented; measured 17 Dec 2026 |
| S53 | `edit.switch-point` | `SWITCH POINT` | EDIT, WHEEL to page | the key or value where the layers switch | 16 | code; documented; measured 17 Dec 2026 |
| S54 | `edit.filter-type-pri` | `FILTER TYPE pri` | EDIT, WHEEL to page | primary filter type | 16 | code; documented; measured 17 Dec 2026 |
| S55 | `edit.filter-pri` | `FILTER pri` / `Fc: Q:` | EDIT, WHEEL to page | primary filter cutoff and Q | 19, 30 | code; documented; measured 17 Dec 2026 |
| S56 | `edit.filter-type-sec` | `FILTER TYPE sec` | EDIT, WHEEL to page | secondary filter type | 16 | code; documented; measured 17 Dec 2026 |
| S57 | `edit.filter-sec` | `FILTER sec` / `Fc: Q:` | EDIT, WHEEL to page | secondary filter cutoff and Q | 19, 30 | code; documented; measured 17 Dec 2026 |
| S58 | `edit.aux-envelope-amount` | `AUX ENV AMT DLY` | EDIT, WHEEL to page | auxiliary envelope: amount; delay | 25, 29 | code; documented; measured 17 Dec 2026 |
| S59 | `edit.aux-envelope-shape` | `A: A H D S R` | EDIT, WHEEL to page | auxiliary envelope: attack, hold, decay, sustain, release | 18, 21, 24, 27, 30 | code; documented; measured 17 Dec 2026 |
| S60 | `edit.lfo1-shape` | `LFO1 SHAPE AMT` | EDIT, WHEEL to page | LFO 1 waveform; amount | 21, 29 | code; documented; measured 17 Dec 2026 |
| S61 | `edit.lfo1-rate` | `LFO1 RT DLY VAR` | EDIT, WHEEL to page | LFO 1 rate; delay; variation | 21, 25, 29 | code; documented; measured 17 Dec 2026 |
| S62 | `edit.lfo2-shape` | `LFO2 SHAPE AMT` | EDIT, WHEEL to page | LFO 2 waveform; amount | 21, 29 | code; documented; measured 17 Dec 2026 |
| S63 | `edit.lfo2-rate` | `LFO2 RT DLY VAR` | EDIT, WHEEL to page | LFO 2 rate; delay; variation | 21, 25, 29 | code; documented; measured 17 Dec 2026 |
| S64 | `edit.key-velocity-ctl` | `KEY/VELOCITY CTL` / `→` | EDIT, WHEEL to page | key and velocity patches: which of six; source; destination; amount | 16, 18, 20, 29 | code; documented; measured 17 Dec 2026 |
| S65 | `edit.realtime-ctl` | `REALTIME CTL` / `→` | EDIT, WHEEL to page | realtime patches: which of eight; source; destination | 16, 18, 25 | code; documented; measured 17 Dec 2026 |
| S66 | `edit.footswitch-ctl` | `FOOTSWITCH CTL` / `→` | EDIT, WHEEL to page | footswitch routing: which of three; destination | 16, 20 | code; documented; measured 17 Dec 2026 |
| S67 | `edit.pitch-bend-range` | `PITCH BEND RANGE` / `+/- semitones` | EDIT, WHEEL to page | pitch bend range, or "global" | 20 | code; documented; measured 17 Dec 2026 |
| S68 | `edit.pressure-amount` | `PRESSURE AMOUNT` | EDIT, WHEEL to page | amount of mono or poly key pressure | 17 | code; documented; measured 17 Dec 2026 |
| S69 | `edit.controller-amt-ab` | `CONTROLLER AMT` / `A: B:` | EDIT, WHEEL to page | amounts of controllers A and B | 19, 29 | code; documented; measured 17 Dec 2026 |
| S70 | `edit.controller-amt-cd` | `CONTROLLER AMT` / `C: D:` | EDIT, WHEEL to page | amounts of controllers C and D | 19, 29 | code; documented; measured 17 Dec 2026 |
| S71 | `edit.velocity-curve` | `VELOCITY CURVE` | EDIT, WHEEL to page | velocity curve, or "global" | 16 | code; documented; measured 17 Dec 2026 |
| S72 | `edit.keyboard-center` | `KEYBOARD CENTER` | EDIT, WHEEL to page | the key treated as the centre for keyboard modulation | 16 | code; documented; measured 17 Dec 2026 |
| S73 | `edit.keyboard-tuning` | `KEYBOARD TUNING` | EDIT, WHEEL to page | tuning table, including the user table | 16 | code; documented; measured 17 Dec 2026 |
| S74 | `edit.mix-output` | `MIX OUTPUT` | EDIT, WHEEL to page | output: Main, Sub 1 or Sub 2 | 16 | code; documented; measured 17 Dec 2026 |
| S75 | `edit.link-1` | `LINK 1 →` | EDIT, WHEEL to page | first linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S76 | `edit.link-2` | `LINK 2 →` | EDIT, WHEEL to page | second linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S77 | `edit.link-3` | `LINK 3 →` | EDIT, WHEEL to page | third linked preset: its key range; the preset, or off | 9, 13, 16 | code; documented; measured 17 Dec 2026 |
| S78 | `edit.save-preset` | `SAVE PRESET to` | EDIT, WHEEL to page | the user preset to write to; **ENTER overwrites it** | 16 | code; documented; measured 17 Dec 2026 |
| S79 | `beats.beat` | `B:   T:    X:` / the preset; MASTER and EDIT LEDs both on, ENTER flashing (steady while playing) | MASTER+EDIT | beat 00–99; tempo; X-Factor; preset (it is MIDI channel 16's) | 2, 7, 14, 16 | code; documented |
| S80 | `beats.song` | `S:   T:    X:` / `E:` and the Song event | MASTER+EDIT | Song 00–27; tempo; X-Factor; event number, what it does, how often | 2, 7, 14, 18, 24, 29 | code; documented |
| S81 | `demo` | `DEMO SEQ  1  2` / `ENTER=Stop >=Nxt` | MASTER, WHEEL to page, ENTER | which of the two demos plays (CURSOR < and >) | 10, 13 | documented; code |
| S82 | `credits` | `ORBIT V2` / `Development Team`, then one name or line to a screen, 23 in all; menu LEDs off, ENTER lit | MASTER+CURSOR >+EDIT | nothing | 0 | code |
| S83 | `diagnostics` | `DIAGNOSTICS` / a numbered test | power-on: CURSOR <+CURSOR > | the 13 tests, listed in [boot-and-firmware.md](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md) | 16 | code |

## Moves

"On the title" is where the cursor is when a menu opens, and where it stays while the wheel changes pages.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `main` | | none | documented; code |
| M2 | `main`, `edit.*` | MASTER | `master.*` | opens the page last used; MASTER TUNE after power-on | `F0 18 0A 00 19 00 F7` | documented; code (0x6C18); measured 17 Dec 2026 (remote) |
| M3 | `master.*` | MASTER | `main` | | `F0 18 0A 00 19 00 F7` | documented; code (0x6C18) |
| M4 | `main`, `master.*` | EDIT | `edit.*` | opens the page last used; PRESET NAME after power-on | `F0 18 0A 00 19 01 F7` | documented; code (0x6C18); measured 17 Dec 2026 (remote) |
| M5 | `edit.*` | EDIT | `main` | | `F0 18 0A 00 19 01 F7` | documented; code (0x6C18) |
| M6 | `master.*`, `edit.*` | WHEEL up | next | on the title; stops at the last page | `F0 18 0A 00 19 05 F7` | documented; code; measured 17 Dec 2026 (remote) |
| M7 | `master.*`, `edit.*` | WHEEL down | prev | on the title; stops at the first page | `F0 18 0A 00 19 03 F7` | documented; code; measured 17 Dec 2026 (remote) |
| M8 | `master.*` | WHEEL down x26 | `master.master-tune` | on the title; from any page, because it stops at the first | `F0 18 0A 00 19 03 F7` | code |
| M9 | `edit.*` | WHEEL down x49 | `edit.preset-name` | on the title; from any page, because it stops at the first | `F0 18 0A 00 19 03 F7` | code |
| M10 | `main`, `master.*`, `edit.*` | MASTER+EDIT | `beats.*` | either button first; shows the beat or Song last chosen | none | documented; code (0x6B60) |
| M11 | `beats.*` | MASTER+EDIT | `main` | a playing beat goes on playing | none | documented; code (0x6C7E) |
| M12 | `beats.*` | WHEEL up | `beats.song` | on the beat number, turned past 99 | `F0 18 0A 00 19 05 F7` | documented; code |
| M13 | `beats.*` | WHEEL down | `beats.beat` | on the Song number, turned below 00 | `F0 18 0A 00 19 03 F7` | documented; code |
| M14 | `beats.*` | ENTER | same | starts or stops the beat or Song | `F0 18 0A 00 19 02 F7` | documented; code |
| M15 | `master.demo-sequence` | ENTER | `demo` | cursor on "Start" (stop 16) | `F0 18 0A 00 19 02 F7` | documented; code |
| M16 | `demo` | ENTER | `master.demo-sequence` | on the panel only: the demo doesn't listen to MIDI | none | documented; code (0x2270) |
| M17 | `master.send-midi-data` | ENTER | same | cursor on the data type (stop 16); sends the dump, and the cursor goes back to the title | `F0 18 0A 00 19 02 F7` | documented; code |
| M18 | `edit.save-preset` | ENTER | same | cursor on the destination (stop 16); **writes the preset**, and the cursor goes back to the title | `F0 18 0A 00 19 02 F7` | documented; code |
| M19 | `main`, `master.*`, `edit.*` | MASTER+CURSOR >+EDIT | `credits` | hold the first two, press EDIT last; only with Beats stopped | none | code (0x6B60, 0x6AEA) |
| M20 | `credits` | ENTER | `main` | | `F0 18 0A 00 19 02 F7` | code (0xE710) |
| M21 | `credits` | EDIT | `edit.*` | | `F0 18 0A 00 19 01 F7` | code (0x6C18) |
| M22 | `credits` | MASTER | `master.*` | | `F0 18 0A 00 19 00 F7` | code (0x6C18) |
| M23 | `off` | power-on: CURSOR <+CURSOR > | `diagnostics` | | none | code (0x2980, 0x6C66) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Change a channel's preset | `main` | CURSOR to the channel, WHEEL to it; CURSOR to the preset number, WHEEL | documented |
| T2 | Change the MIDI mode or device ID | `master.midi-mode` | CURSOR to the mode (stop 16) or the ID (stop 29), WHEEL | documented; code |
| T3 | Send a part to another output, whatever its preset says | `master.mix-output` | pick the channel, then the output | documented |
| T4 | Dump presets or settings over SysEx | `master.send-midi-data` | pick the data, ENTER | documented |
| T5 | Follow an external clock | `master.global-tempo` | WHEEL down past 1 BPM to the external setting | documented |
| T6 | Let MIDI Start and Stop run Beats | `master.song-start-stop` | switch it on, **then open `beats.beat`**: Start and Stop work only while that screen shows | documented; code |
| T7 | Keep an edited preset | `edit.save-preset` | CURSOR to the destination, WHEEL to it, ENTER. Edits that aren't saved are temporary | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M18 | overwrites the user preset shown, with no second question | documented; code |
| H2 | `diagnostics` | some tests wipe user memory (NV RAM, Auto Cycle, Auto Test, Initialize); leave by switching off | code |
| H3 | The Edit menu, while open | incoming program changes are ignored | documented; code |
| H4 | `demo` | **can be started over MIDI but not stopped**: while it plays the Orbit reads no MIDI at all, and the demos repeat until someone presses ENTER on the panel | code (0x2270–0x2298); documented (that they repeat) |
| H5 | Key-range, switch-point, keyboard-center, link, user-tuning, Beats-control and preset-name fields | a MIDI note played while the cursor is on one **changes its value** | code (0x8444); documented (for the name) |
| H6 | Changing the device ID (the MIDI MODE page) by remote | the next message must use the new ID | code (0x79EE) |

## Remote navigation

**Yes, for the main screen and both menus.** Press with `F0 18 0A dd 19 0s F7`, read with `F0 18 0A dd 17 F7`: the
answer carries the 32 characters, the cursor position and the LEDs, in about 16 ms [measured 10 and 17 Dec 2026: the read and
the MASTER, EDIT, Cursor and wheel presses; code: ENTER].

| ID | Rule for a script | Tag |
|---|---|---|
| N1 | **Know the mode from the LED byte**: MASTER only = Master menu, EDIT only = Edit menu, both = Beats, neither = main screen (or the credits, if ENTER is lit) | code (0x6E3A) |
| N2 | **Read it twice while a beat plays.** At each repeat of the pattern the two LEDs blink for about 75 ms (both on at the main screen, both off elsewhere), and a read in that moment gives the wrong mode | code (0x27EA–0x2818; the time is worked out, not measured) |
| N3 | **Read the cursor before every wheel step.** At 0 the wheel turns pages; anywhere else it changes a value | documented; code |
| N4 | Back to a page's title: press Cursor until the read shows 0. ENTER does it in one press, but only send it when the LED byte shows ENTER off; on the fields of SEND MIDI DATA, SAVE PRESET and DEMO SEQUENCE it acts instead. The main and Beats screens have no stop 0 | measured 10 Dec 2026 (the cursor goes round); code (the rest) |
| N5 | To reach page n from anywhere in a menu: wheel down past the first page, then up n − 1 | code |
| N6 | **When lost**: if one menu LED is lit, press that menu's button; if neither is and ENTER is lit, press ENTER. You are then on the main screen. Both lit on two reads means Beats, which needs hands. **No answer to the read** may mean a demo is playing | code |
| N7 | The Beats screen can't be opened or closed remotely, since a chord can't be sent. Once it is open, Cursor, the wheel and ENTER work on it | code |
| N8 | After a save or a preset dump, wait until the screen reads again before sending more: messages that arrive during it are thrown away | code (0x58A8) |
| N9 | **The Edit menu reopens on the page it last showed**, and the wheel stops at its last page, SAVE PRESET, without wrapping. So step back to PRESET NAME first (60 wheel steps down is enough), then count: from there the filter type is page 25, LFO 1 shape 31, key and velocity 35, realtime 36, footswitch 37 | measured 24 Dec 2026 |
| N10 | EDIT pressed on SAVE PRESET leaves for the main screen without saving; only ENTER saves. A preset rewritten by dump shows its new values the next time the Edit menu opens | measured 24 Dec 2026 |

### Traps for a script

States and conditions that a script can't leave by itself. Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `demo` | the unit reads no MIDI while a demo plays, and the demos repeat | **yes**: ENTER on the field of DEMO SEQUENCE (M15) | ENTER on the panel | code (0x2270) |
| X2 | `beats.*` | leaving takes MASTER+EDIT together, and a message carries one press | no, for the same reason | MASTER+EDIT on the panel | code (0x6C7E) |
| X3 | `diagnostics` | the tests run before normal operation; whether they read MIDI wasn't followed | no: buttons held at power-on | unknown; switch off | code; inferred (the way out) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The main screen and all 77 Master and Edit pages have been seen on a unit, by remote. ENTER as "home", Beats, the demo, the credits and the diagnostics are from the code |
| Q2 | How the 13 diagnostics tests are stepped through and left has not been followed in the code |
| Q3 | How the V1 firmware's menus differ |
