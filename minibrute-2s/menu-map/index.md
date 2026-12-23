# Arturia MiniBrute 2S: menu map

How to get to every mode of the sequencer panel of a MiniBrute 2S, and what its display shows in each, for firmware
**1.0.18.73**. The modes and button combinations come from the manual (version 1.0) and were compared with the
firmware; the display contents, timings and the hidden functions come mostly from the firmware. **Nothing here has been
tried on a unit.** It does not cover the MiniBrute 2 (with keys), which runs the same firmware file but has another
panel, and no display by the code.

There are no menus. Three things are on top of each other: the **transport** (stopped, playing, paused, waiting for a
clock), the **record mode** (off, Step, Real time) and whatever **button you are holding**. The settings behind the
panel are set with Arturia's MIDI Control Center or by [SysEx](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md). The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route minibrute-2s STATE` prints a route.

## Panel

The synthesiser knobs, sliders and switches act on the analogue circuits, have no second function and are left out. No
message presses a button; "Remote" is what does the same job. A button's blue label is its SHIFT function.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | Display | four characters of 14 segments and a dot, left of TEMPO. Rests on the tempo; see D1 to D25 | all segments on or off only (N9) | documented; code |
| C2 | TEMPO | (Tempo/Value) tempo; with SHIFT swing; with a button held, that button's list | none for tempo in this map; MIDI clock | documented; code |
| C3 | TAP | tap tempo, only with SYNC at INT | none | documented; code |
| C4 | SYNC | on release: next clock source, INT, USB, MIDI, CLK; with SHIFT the metronome | none | documented; code (acts on release, and only when stopped) |
| C5 | PADS 1 to 13 | notes C to C; steps 1 to 13 in Step mode; pattern numbers with LOAD, SAVE, COPY, PASTE, ERASE, CHAIN | notes, on the MIDI input channel | documented; code |
| C6 | PADS 14, 15 | octave down, octave up, both together = centre; steps 14 and 15 in Step mode | none | documented; code |
| C7 | PAD 16 | hold = Transpose; step 16 in Step mode | notes on the transpose channel | documented; code |
| C8 | STEP ENCODERS 1 to 16 | value of that step on the selected track; with SHIFT its second value. **The first click only shows the value** | none per step | documented; code |
| C9 | ARP ON | arpeggiator; in Step mode the Looper; with SHIFT Hold | none | documented |
| C10 | LOAD, CHAIN | pattern choice; chain. SHIFT+LOAD: Instant Change on or off | setting 0x23 for Instant Change | documented; code |
| C11 | SAVE, COPY, PASTE, ERASE | hold with a pad, a page or a track. SHIFT+SAVE: revert | none | documented |
| C12 | PITCH, GATE, VELO, PRESS | select the track that pads, encoders and pages work on; with SHIFT mute it | none | documented |
| C13 | REC, STOP, PLAY | transport; PLAY is also pause. SHIFT+REC: Real time; SHIFT+PLAY: restart | STOP: see M27; the others only as a MIDI clock follower | documented; code |
| C14 | LAST STEP | hold with a pad or page: pattern length. With SHIFT: Page Follow | none | documented |
| C15 | 16, 32, 48, 64 | page: steps 1–16, 17–32, 33–48, 49–64. With SHIFT: lengthen and copy | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> power_on_version: switch on
    off --> power_on_reset: 4 edit buttons held
    off --> power_on_calibration: 4 page buttons held
    power_on_reset --> power_on_version: erases all
    power_on_calibration --> power_on_version: erases calibration
    power_on_version --> stopped_pads: about 1 s
    stopped_pads --> stopped_step: REC
    stopped_step --> stopped_pads: REC
    stopped_pads --> playing_pads: PLAY
    stopped_step --> playing_step: PLAY
    playing_pads --> playing_step: REC
    playing_step --> playing_pads: REC
    stopped_pads --> playing_real_time: SHIFT+REC
    playing_pads --> playing_real_time: SHIFT+REC
    playing_real_time --> playing_pads: REC
    playing_real_time --> stopped_pads: STOP
    playing_pads --> paused_pads: PLAY
    paused_pads --> playing_pads: PLAY
    playing_step --> paused_step: PLAY
    stopped_pads --> waiting: PLAY, SYNC not INT
    waiting --> playing_pads: clock arrives
    stopped_pads --> hold: hold a button
    stopped_pads --> layer: ARP ON or CHAIN
    stopped_pads --> locked: SysEx only
```

`hold`, `layer`, `waiting` and `locked` are groups. Buttons can be held, and the arpeggiator and a chain run, in every
transport state, not only in `stopped.pads`.

## States

How to read the LEDs:

| ID | LED | Meaning | Tag |
|---|---|---|---|
| L1 | REC | off = pads play notes; **red = Step; blue = Real time** | documented; code |
| L2 | PLAY | off = stopped; steady = playing; slow blink = paused; **fast blink = waiting for an external clock** | documented; code |
| L3 | INT, USB, MIDI, CLK | the clock source | documented |
| L4 | ARP ON | steady = on; blinking = on with Hold | documented; code |
| L5 | LOAD, LAST STEP, SYNC **while SHIFT is held** | lit = Instant Change, Page Follow, metronome are on. These three can't be read without SHIFT | documented; code |
| L6 | PITCH, GATE, VELO, PRESS LEDs | dark = muted. The button of the selected track is lit | documented; code |
| L7 | Page LEDs | dark = beyond the pattern's length. Red and white: the manual says white is the page being edited and red the others in one place, and red the page in view and white the one with the last step in another; pink is both at once. The page being played blinks red | documented (the manual contradicts itself) |
| L8 | Pads in Step mode | red = step on; purple = where playback is or was paused | documented |
| L9 | Pads with LOAD held | dark = empty, blue = has data, blinking = the one loaded | documented; code |
| L10 | Pads with SAVE held | as L9, and **purple = edited and not saved** | documented; code |

What the display shows. A message stays **2 seconds** after the last change, then the resting text comes back [code].

| ID | Shown when | Text | How long | Tag |
|---|---|---|---|---|
| D1 | nothing is being set | the tempo with one decimal, `128.0` | resting text | documented (tempo); code (format) |
| D2 | power-on | the firmware version, `1.0.18` | about 1 s, while the LEDs run along the pads | code |
| D3 | after SYNC (or a clock type) with the source at CLK and the clock type at Gate | `----`, since there is no tempo to show | resting text, until the tempo is known or the source changes | code |
| D4 | patterns are being sent or read by MIDI | `Load`, with all LEDs dark | resting text, until 2 s after the last message | code |
| D5 | TEMPO turned, SYNC at INT | `30.0` to `240.0`, by 0.1 and faster with speed | changes at once | documented (range); code |
| D6 | SHIFT + TEMPO | swing, `50%` to `75%` | 2 s; changes at once | documented; code |
| D7 | LOAD pressed; LOAD, PASTE or ERASE held + TEMPO | bank, `BnkA` to `BnkD` | 2 s | documented (bank); code (text) |
| D8 | LOAD + pad | pattern, `A-01` to `D-16` | 2 s | code |
| D9 | SAVE + pad | the pattern, **blinking** | 2 s | code |
| D10 | a chain changes pattern | the pattern, blinking | 0.8 s | code |
| D11 | a track button pressed; VELO or PRESS held + TEMPO | track type: `Ptch` `Gate`, then `Velo` (track 3) or `Pres` (track 4), `1V` `2V` `5V` `8V` `Env` `Sin` `Tri` `Saw↑` `Saw↓` `Sqr` `SnH`; stops at both ends | 2 s | documented (types); code (texts, order) |
| D12 | encoder, Pitch track | note and octave: `C 3` is note 60, `C#3`; below octave 0 a minus, `C -1` | 2 s | documented; code |
| D13 | encoder, Gate track | gate length, `1%` to `99%`, then `Tie` | 2 s | documented; code |
| D14 | SHIFT + encoder, Gate track | repeats, `1X` to `4X` | 2 s | documented (1 to 4); code (text) |
| D15 | encoder, Velo or Pressure track | `1` to `127`, or `0` to `127` | 2 s | documented; code |
| D16 | encoder, voltage track | volts, `0.00V` to the track's maximum | 2 s | documented; code |
| D17 | encoder, Env track; with SHIFT | decay time; attack time, as `20ms`, `.50s`, `1.5s`, `10s` | 2 s | documented (as 1 to 100); code (shown as time). Documented and code disagree |
| D18 | encoder, LFO track | `Hold`, then a rate in Hz ending in `H`, then `Qnt8` `Qnt4` `Qnt2` `Qnt1` `Q1/2` `Q1/4` `Q1/8` `1/16` `1/32` | 2 s | documented (as Q8 and so on); code (texts) |
| D19 | SHIFT + encoder, LFO track | amplitude, `0%` to `100%` | 2 s | documented; code |
| D20 | SHIFT + encoder, Pitch, Velo, Pressure and voltage tracks | slide, `0` to `100` | 2 s | documented; code |
| D21 | SHIFT and a scale pad held + TEMPO | root note without octave, `C` to `B` | 2 s; changes at once | documented; code |
| D22 | ARP ON held + TEMPO | `Up` `Down` `Inc` `Exc` `Rand` `Ordr` `UpX2` `DnX2` | 2 s | documented (modes); code (texts) |
| D23 | SYNC held + TEMPO | type of the analogue clock, `Gate` `1PPS` `Korg` `24PQ` `48PQ` | 2 s | documented; code |
| D24 | the hidden demo list, after LOAD three times + TEMPO | `None` `Chro` `Funk` `Boya` `Coun` `Blue` `Motu` `Gold` | 2 s | code |
| D25 | the two power-on resets | `Rst ` or `Calb` | while it erases | code |

**The first click of TEMPO in a list (D22, D23, and D7 with PASTE or ERASE) only shows the present value, and so does the first
click of a step encoder; the next one changes it, if it comes while the text is still up** [documented for the encoders;
code]. Pressing LOAD, VELO or PRESS already shows the value (D7, D11, D24), so there the first click within 2 s does change it [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pads` | tempo; REC and PLAY dark | (home) | sound the pads; step values; tempo | documented; code |
| S2 | `stopped.step` | REC red; pads show the steps of the page in view | REC | steps on and off; step values; turning an encoder on the Pitch track sounds the note | documented |
| S3 | `playing.pads` | PLAY steady | PLAY | pads play over the pattern: the Pitch track is silent while one is held | documented |
| S4 | `playing.step` | PLAY steady, REC red; a purple light runs along the pads | REC, PLAY | the same as `stopped.step`, while it plays; no note on turning an encoder | documented |
| S5 | `playing.real-time` | PLAY steady, REC blue | SHIFT+REC | pads are recorded, quantised to the time division | documented; code |
| S6 | `paused.pads` | PLAY blinks slowly | PLAY, PLAY | as stopped, but PLAY goes on from here | documented; code |
| S7 | `paused.step` | PLAY blinks slowly, REC red, purple on the step where it stands | REC, PLAY, PLAY | as `stopped.step` | documented; code |
| S8 | `waiting.pads` | **PLAY blinks fast**; SYNC LED at USB, MIDI or CLK | SYNC, PLAY | nothing plays until a clock arrives. One place in the manual says the unit then runs on its own clock; two others and the code say it waits | documented; code |
| S9 | `waiting.step` | the same, REC red | SYNC, REC, PLAY | steps | code |
| S10 | `waiting.real-time` | the same, REC blue | SYNC, SHIFT+REC | nothing is recorded yet | code |
| S11 | `hold.shift` | LOAD, LAST STEP and SYNC show L5; pads show direction, time division and scale | SHIFT (hold) | pads 1–4 direction, 5–8 time division, 9–16 scale, all for the selected track; TEMPO swing | documented; code |
| S12 | `hold.root` | `C` to `B` once TEMPO is turned | SHIFT (hold), PAD 9 (hold) | root note. Any scale pad will do (the manual's text and the code; its chart names only pad 16). **The pad also selects its scale** | documented; code |
| S13 | `hold.user-scale` | pads 1–12 lit = notes in the User scale; pad 1 always lit | SHIFT (hold), PAD 16 (hold) | pads 2–12 switch a note on or off; SHIFT may be let go | documented; code |
| S14 | `hold.transpose` | the pad of the present transposition is lit | PAD 16 (hold) | pads 1–13 transpose the pattern, 14 and 15 by octaves, both = centre | documented |
| S15 | `hold.last-step` | the pad of the last step is blue | LAST STEP (hold) | a pad: last step within the page in view; a page button: length to the end of that page | documented |
| S16 | `hold.load` | `BnkA` to `BnkD`; pads as L9 | LOAD (hold) | TEMPO: bank; a pad loads. **The bank alone loads nothing**, and goes back to the loaded one when LOAD is let go | documented; code |
| S17 | `hold.save` | pads as L10 | SAVE (hold) | a pad saves that pattern **onto itself**; the pad can be any of the 16 in memory | documented; code |
| S18 | `hold.copy` | pads: patterns, or steps in Step mode | COPY (hold) | a pad: that pattern (edits included), or steps in Step mode; a page button: that page | documented; code |
| S19 | `hold.paste` | the same | PASTE (hold) | where to; TEMPO: another bank, with REC dark only | documented; code |
| S20 | `hold.erase` | the same | ERASE (hold) | what to erase, see H1 to H3; TEMPO: another bank, with REC dark only | documented; code |
| S21 | `hold.chain` | the pads flash in the order of the present chain | CHAIN (hold) | pads, in order, up to 16: a new chain of patterns of the loaded bank | documented |
| S22 | `hold.sync` | nothing until TEMPO is turned | SYNC (hold) | analogue clock type, for input and output | documented; code |
| S23 | `hold.arp` | nothing until TEMPO is turned; the arpeggiator comes on if it was off | ARP ON (hold) | arpeggiator mode | documented; code |
| S24 | `hold.velo` | the track type | VELO (hold) | type of track 3; also selects track 3 | documented; code |
| S25 | `hold.press` | the track type | PRESS (hold) | type of track 4; also selects track 4 | documented; code |
| S26 | `hold.demo-list` | still `BnkA` to `BnkD`; a demo name once TEMPO is turned | LOAD x3 and hold | a hidden list of demo patterns; pressing SHIFT, LOAD still held, writes the one shown into the pattern in memory | code |
| S27 | `layer.arp` | ARP ON steady | ARP ON | held pads or MIDI notes play as an arpeggio, if the sequencer runs or not | documented |
| S28 | `layer.arp-hold` | ARP ON blinks | SHIFT+ARP ON | the arpeggio goes on when the pads are let go | documented |
| S29 | `layer.looper` | ARP ON steady, REC red | REC, ARP ON | while playing: hold two or more pads to loop the steps between them | documented |
| S30 | `layer.chain` | CHAIN lit; at each change the new pattern blinks in the display | CHAIN+PAD | PLAY plays the chain | documented; code |
| S31 | `locked.transfer` | `Load`, all LEDs dark, no button works | unknown | nothing; it ends by itself | code |
| S32 | `locked.frozen` | display and LEDs stay as they were; no button, pad or encoder works | unknown | nothing | code |
| S33 | `locked.factory` | all LEDs dark; no button works | unknown | a factory test | code |
| S34 | `power-on.version` | `1.0.18`; the LEDs run along the pads | power-on: nothing held | nothing | code |
| S35 | `power-on.reset` | `Rst ` | power-on: SAVE+COPY+PASTE+ERASE | erases everything, H5 | code |
| S36 | `power-on.calibration` | `Calb` | power-on: 16+32+48+64 | erases the pad calibration, H6 | code |

The three `locked` states are entered by SysEx only (M28 to M32), so they have no path from the panel.

**After power-on** the unit is stopped, record mode is off, bank A is in memory with pattern A-01 chosen, and the clock
source is INT whatever it was before [code]. Instant Change and the clock type are remembered [documented (Instant
Change); code].

### What each button does in each mode

Same for stopped and playing unless it says otherwise.

| ID | Button | REC dark (pads) | REC red (Step) | REC blue (Real time) | Tag |
|---|---|---|---|---|---|
| B1 | PADS 1–13 | play a note | step on or off | play and record a note | documented |
| B2 | PADS 14, 15 | octave of the pads | **steps 14 and 15** (the manual says the octave can be shifted here; documented and code disagree) | octave of the pads | documented; code |
| B3 | PAD 16 | transpose while held | step 16: no transposing here | transpose while held | documented; code |
| B4 | Step encoder | value of the step, also outside Step mode | the same | the same | documented |
| B5 | SHIFT + step encoder | second value | second value | second value | documented |
| B6 | REC | to Step | REC off | REC off, goes on playing | documented; code |
| B7 | SHIFT+REC | to Real time, and starts if it wasn't running | the same | **nothing** | documented; code |
| B8 | PLAY | play, pause, go on | the same | **pauses and leaves Real time** | documented (play, pause); code |
| B9 | STOP | stop | stops. REC **stays red** (code); the manual says STOP leaves Step: documented and code disagree | stops and leaves Real time | documented; code |
| B10 | ARP ON | arpeggiator | Looper; entering Step lets a held arpeggio go | arpeggiator, recorded | documented; code |
| B11 | ERASE alone | nothing | nothing | **erases the steps that pass while it is held** | documented |
| B12 | ERASE + pad | erases that pattern, in the flash too | erases that step | code: only B11 happens; the manual's chart says it erases a pattern: documented and code disagree | documented; code |
| B13 | ERASE + page, ERASE + track | erase the page or track (the manual says only in Step mode) | erases the page or track | only B11 happens | documented (Step); code |
| B14 | COPY, PASTE + pad | patterns | steps | patterns | documented; code |
| B15 | COPY, PASTE + page | pages | pages | pages | documented |
| B16 | REC with COPY, PASTE or ERASE held | nothing | nothing | nothing | code |
| B17 | LOAD + pad | loads: at once when stopped; when playing at the pattern's end, or at the next step with Instant Change | the same | the same; recording goes on into the new pattern | documented |
| B18 | Page button | shows that page; turns Page Follow off | the same | the same | documented |
| B19 | SYNC | when stopped: next source. When playing: nothing | the same | nothing | documented; code |
| B20 | Track button | selects the track, shows its type | the same | the same; Real time records Pitch and Gate, and tracks 3 and 4 only as Velo and Press | documented; code |
| B21 | STOP x3 within half a second | All Notes Off on all 16 channels, USB and MIDI OUT (not with SHIFT held) | the same | the same | documented; code |

## Moves

`REC+PLAY` means hold REC, press PLAY. REC acts when it goes down, so from REC dark you pass through Step.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: nothing held | `power-on.version` | | none | code |
| M2 | `power-on.version` | wait | `stopped.pads` | about 1 s | none | code |
| M3 | `stopped.pads`, `stopped.step` | PLAY | `playing.=` | SYNC at INT, as it always is after power-on | none | documented; code |
| M4 | `stopped.pads`, `stopped.step`, `paused.pads`, `paused.step` | PLAY | `waiting.=` | SYNC at USB, MIDI or CLK: press SYNC first, while stopped | MIDI Start (FA) on that port does the same | documented; code |
| M5 | `waiting.pads`, `waiting.step`, `waiting.real-time` | wait | `playing.=` | the first clock pulse arrives | MIDI clock (F8), or MIDI Continue (FB), on the port SYNC is set to | documented; code |
| M6 | `playing.pads`, `playing.step` | PLAY | `paused.=` | | MIDI Stop (FC) **pauses**, if SYNC is at that port | documented; code |
| M7 | `playing.real-time` | PLAY | `paused.pads` | | as M6 | code |
| M8 | `paused.pads`, `paused.step` | PLAY | `playing.=` | SYNC at INT; goes on from where it stood | MIDI Continue (FB), if SYNC is at that port | documented; code |
| M9 | `playing.pads`, `playing.step`, `paused.pads`, `paused.step`, `waiting.pads`, `waiting.step` | STOP | `stopped.=` | back to the first step | see M27 | documented; code (Step stays, see B9) |
| M10 | `playing.real-time`, `waiting.real-time` | STOP | `stopped.pads` | | none | documented; code |
| M11 | `playing.pads`, `playing.step`, `playing.real-time` | SHIFT+PLAY | same | starts again from the top at the next step | MIDI Start (FA), if SYNC is at that port | documented; code |
| M12 | `stopped.pads`, `playing.pads`, `paused.pads`, `waiting.pads` | SYNC | same | stopped only: next of INT, USB, MIDI, CLK, round and round | none | documented; code |
| M13 | `stopped.pads` | REC | `stopped.step` | | none | documented |
| M14 | `playing.pads` | REC | `playing.step` | so from Real time press REC twice | none | documented |
| M15 | `paused.pads` | REC | `paused.step` | | none | documented |
| M16 | `waiting.pads` | REC | `waiting.step` | | none | code |
| M17 | `stopped.step` | REC | `stopped.pads` | | none | documented |
| M18 | `playing.step`, `playing.real-time` | REC | `playing.pads` | | none | documented |
| M19 | `paused.step` | REC | `paused.pads` | | none | code |
| M20 | `waiting.step`, `waiting.real-time` | REC | `waiting.pads` | | none | code |
| M21 | `stopped.pads`, `stopped.step`, `playing.pads`, `playing.step`, `paused.pads`, `paused.step` | SHIFT+REC | `playing.real-time` | SYNC at INT, or already playing; starts playback | none | documented; code |
| M22 | `stopped.pads`, `stopped.step`, `paused.pads`, `paused.step`, `waiting.pads`, `waiting.step` | SHIFT+REC | `waiting.real-time` | SYNC not at INT | none | code |
| M60 | `stopped.pads`, `stopped.step`, `waiting.pads`, `waiting.step` | REC+PLAY | `waiting.real-time` | SYNC not at INT | none | code |
| M61 | `paused.step` | REC+PLAY | `playing.pads` | – | none | code |
| M23 | `stopped.pads`, `stopped.step`, `playing.pads`, `playing.step` | REC+PLAY | `playing.real-time` | SYNC at INT, or already playing (it does not pause) | none | documented; code |
| M24 | `paused.pads` | REC+PLAY | `playing.step` | by the code it does not reach Real time from a pause; the manual makes no exception | none | code |
| M25 | `power-on.reset`, `power-on.calibration` | wait | `power-on.version` | when the erasing is done | none | code |
| M26 | `off` | power-on: SAVE+COPY+PASTE+ERASE | `power-on.reset` | no question is asked | none | code |
| M33 | `off` | power-on: 16+32+48+64 | `power-on.calibration` | no question is asked | none | code |
| M27 | `playing.pads`, `playing.step`, `paused.pads`, `paused.step`, `waiting.pads`, `waiting.step` | remote: write the clock type | `stopped.=` | a write to setting 0x20 stops the sequencer whatever SYNC says. **The message writes 1PPS, the factory value**; send the value the unit has | `F0 00 20 6B 7F 42 02 00 41 20 01 F7` | code |
| M34 | `playing.real-time`, `waiting.real-time` | remote: write the clock type | `stopped.pads` | as M27 | `F0 00 20 6B 7F 42 02 00 41 20 01 F7` | code |
| M28 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | remote: send or read patterns | `locked.transfer` | stops playback, leaves record mode, see H7 | any pattern message (commands 0x0B, 0x0C), as the MIDI Control Center sends | code |
| M29 | `locked.transfer` | wait | `stopped.pads` | 2 s after the last pattern message; loads pattern 1 of the bank last used from the panel | none | code |
| M30 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | remote: set the panel lock | `locked.frozen` | the sequencer goes on as it was | `F0 00 20 6B 7F 42 02 00 41 7D 01 F7` | code |
| M31 | `locked.frozen` | remote: clear the panel lock | back | | `F0 00 20 6B 7F 42 02 00 41 7D 00 F7` | code |
| M32 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | remote: factory test | `locked.factory` | see N10 | not given here as a step, see N10 | code |
| M35 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | SHIFT (hold) | `hold.shift` | | none | documented |
| M36 | `hold.shift` | PAD 9 (hold) | `hold.root` | any of pads 9 to 16 | none | documented; code |
| M37 | `hold.shift` | PAD 16 (hold) | `hold.user-scale` | | none | documented |
| M38 | `stopped.pads`, `playing.pads`, `paused.pads`, `waiting.pads`, `playing.real-time` | PAD 16 (hold) | `hold.transpose` | not in Step mode | none | documented; code |
| M39 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | LAST STEP (hold) | `hold.last-step` | | none | documented |
| M40 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | LOAD (hold) | `hold.load` | | none | documented |
| M41 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | SAVE (hold) | `hold.save` | | none | documented |
| M42 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | COPY (hold) | `hold.copy` | | none | documented |
| M43 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | PASTE (hold) | `hold.paste` | | none | documented |
| M44 | `stopped.*`, `playing.pads`, `playing.step`, `paused.*`, `waiting.*` | ERASE (hold) | `hold.erase` | in `playing.real-time` holding it erases steps, see B11 | none | documented; code |
| M45 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | CHAIN (hold) | `hold.chain` | | none | documented |
| M46 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | SYNC (hold) | `hold.sync` | letting go after TEMPO was turned does not change the source | none | documented; code |
| M47 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | ARP ON (hold) | `hold.arp` | letting go after TEMPO was turned leaves the arpeggiator on | none | documented; code |
| M48 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | VELO (hold) | `hold.velo` | | none | documented |
| M49 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | PRESS (hold) | `hold.press` | | none | documented |
| M50 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | LOAD x3 and hold | `hold.demo-list` | all three within half a second of the first; keep the third down. With `None` showing SHIFT does nothing | none | code |
| M51 | `hold.demo-list` | SHIFT | same | LOAD still held: overwrites the pattern in memory, H8 | none | code |
| M52 | `hold.*` | let go | back | | none | documented; code |
| M53 | `stopped.pads`, `playing.pads`, `playing.real-time`, `paused.pads`, `waiting.pads` | ARP ON | `layer.arp` | the arpeggiator is off | none | documented; code |
| M54 | `stopped.pads`, `playing.pads`, `playing.real-time`, `paused.pads`, `waiting.pads`, `layer.arp` | SHIFT+ARP ON | `layer.arp-hold` | | none | documented; code |
| M55 | `layer.arp-hold` | SHIFT+ARP ON | `layer.arp` | | none | code |
| M56 | `stopped.step`, `playing.step`, `paused.step`, `waiting.step` | ARP ON | `layer.looper` | | none | documented |
| M57 | `layer.arp`, `layer.arp-hold`, `layer.looper` | ARP ON | back | goes off when you let go; **Hold is remembered** for the next time | none | documented; code |
| M58 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | CHAIN+PAD | `layer.chain` | one pad for each pattern, in order | none | documented |
| M62 | `stopped.*`, `playing.*`, `paused.*`, `waiting.*` | CHAIN | `layer.chain` | pressed and let go alone: the last chain comes on again, also after power-off | none | code |
| M59 | `layer.chain` | CHAIN | back | LOAD with a pad ends the chain too | none | documented; code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a pattern | `hold.load` | TEMPO for the bank, then a pad. Read H4 first if the bank changes | documented |
| T2 | Save the pattern you edited | `hold.save` | the blinking pad; then any purple ones | documented |
| T3 | Save it in another place | `hold.copy` | its pad; let go; `hold.paste`, TEMPO for the bank, the pad to overwrite. Pasting writes the flash at once | documented; code |
| T4 | Go back to the saved version | `stopped.pads` | SHIFT+SAVE. Loading the same pattern again does not do it | documented |
| T5 | See which patterns are not saved | `hold.save` | purple pads | documented |
| T6 | Read a step's value without changing it | `stopped.step` | one click of its encoder (with SHIFT for the second value), then wait 2 s before the next click | documented; code |
| T7 | Program a step | `stopped.step` | track button, page button, pad on, encoder | documented |
| T8 | Record by playing | `playing.real-time` | play; REC to stop recording, STOP to stop both | documented |
| T9 | Correct while recording | `playing.real-time` | ERASE for just the moment the wrong step passes | documented |
| T10 | Pattern length, not a multiple of 16 | `hold.last-step` | page button, then the pad. Shortening hides later steps and keeps them | documented |
| T11 | Double a pattern with its notes | `hold.shift` | the 32 button; with LAST STEP instead of SHIFT the new steps are left as they are | documented |
| T12 | Change what track 3 or 4 is | `hold.velo` | TEMPO (`hold.press` for track 4). See H9 | documented |
| T13 | Direction, time division or scale of a track | `hold.shift` | select the track first; then pads 1–4, 5–8 or 9–16 | documented |
| T14 | Mute a track | `hold.shift` | its track button. PITCH and GATE mute together, and so do VELO and PRESS while they are of type Velo and Press | documented |
| T15 | Swing | `hold.shift` | TEMPO, 50 to 75% | documented |
| T16 | Follow an external clock | `stopped.pads` | SYNC until USB, MIDI or CLK is lit; then PLAY, which blinks fast until the clock runs | documented |
| T17 | Analogue clock type | `hold.sync` | TEMPO | documented |
| T18 | Metronome, Page Follow, Instant Change | `hold.shift` | SYNC, LAST STEP, LOAD; lit = on | documented |
| T19 | Stop stuck notes | `stopped.pads` | STOP x3, fast | documented; code |
| T20 | See the firmware version | `power-on.version` | read the display in the first second | code |
| T21 | Load a hidden demo pattern | `hold.demo-list` | TEMPO to a name, SHIFT; let go of LOAD. Choose an empty pattern first | code |
| T22 | MIDI channels, velocity curves, CV scaling, transport CCs | `stopped.pads` | not on the panel: MIDI Control Center, or [SysEx](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md) | documented |

**When lost:** let go of everything and press STOP; if REC is still red, press REC; if CHAIN or ARP ON is lit and not
wanted, press it. That is `stopped.pads` from every state the panel can reach. If the display says `Load`, wait 2
seconds. If no button does anything, send M31 or switch off and on: unsaved patterns are lost [code].

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | ERASE with a pad, REC dark | erases that pattern **from the flash at once**. Reverting can't bring it back. The pad counts in the bank TEMPO chose, not only the loaded one | documented (erases); code (at once) |
| H2 | ERASE with a page or track button, or with a pad in Step mode | erases in memory only; SHIFT+SAVE brings the saved pattern back | documented; code |
| H3 | ERASE held while REC is blue | erases the steps passing by, whatever else you press | documented; code |
| H4 | LOAD with a pad of **another bank** | replaces all 16 patterns in memory: every unsaved (purple) pattern of the old bank is lost. Within a bank, edits are kept | documented |
| H5 | `power-on.reset`, M26 | erases **all 64 patterns**, the chain and the settings, with no question. The settings go to their defaults; the patterns stay empty, the factory ones are not put back | code |
| H6 | `power-on.calibration`, M33 | erases the pad calibration (and the wheel and strip calibration of a MiniBrute 2); pads fall back to one common threshold. No way to calibrate from the panel is known; by SysEx there is one (Q4) | code |
| H7 | M28 | even reading patterns by MIDI changes what is stored: when the transfer ends, edited patterns of the loaded bank are **saved over the old ones**, except the one you are on, whose unsaved edits are lost. Save or revert first | code |
| H8 | M51 | overwrites the pattern in memory; not saved until you save it, so SHIFT+SAVE undoes it | code |
| H9 | Track type of VELO or PRESS | steps of each type are kept only until another pattern is loaded; saving keeps the type last chosen | documented |
| H10 | PASTE with a pad, REC dark | writes the target pattern to the flash at once | code |
| H11 | M32 | the CV outputs stay off and the test goes on until the unit is switched off; the panel lock alone can be cleared (M31); see N10 | code |
| H12 | SysEx sweeps | the factory command 0x02 with page 0x0F **erases pattern D-01**, as a test of the flash; 0x06 and 0x04 write calibration or the USB serial text to the flash (0x08 changes the calibration until power-off). Don't try unknown commands on a unit you care about | code |
| H13 | the update marker message, or SysEx command 0x26 | F0 5A 57 6E 28 3C 4E 44 F7, and command 0x26 of the settings protocol: each erases a page of the program flash and writes a marker there; the next power-on then probably starts the firmware updater. **Don't send** | code; inferred (the updater) |

## Remote navigation

**No message presses a button, changes record mode, page, track or pattern, or moves what is held** [code]. What a
script can do:

| ID | Job | How | Tag |
|---|---|---|---|
| N1 | Set every setting that the MIDI Control Center shows | one message each, page 0x41; see [the published table](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md) | code |
| N2 | Read a setting | `F0 00 20 6B 7F 42 01 00 41 <id> F7`; the answer has command 0x02 and the value, **on USB only**, also when you asked on DIN | code |
| N3 | Stop the sequencer from any state | M27: any write to the clock type (0x20) or to setting 0x36 stops it | code |
| N4 | Start it | only if SYNC is at USB or MIDI, which is set by hand and goes back to INT at power-on. Then Start (FA) waits for the first clock, Continue (FB) starts at once, **Stop (FC) only pauses**, and song position is followed. CLK and INT ignore them | code |
| N5 | Play notes, arpeggios and transpose | notes on the MIDI input channel act as the pads do, including for the arpeggiator and recording; notes on the transpose channel transpose | documented; code |
| N6 | Choose a pattern | **not possible.** Program change is ignored. A pattern transfer loads another bank for its own use, and ends on pattern 1 of the bank last used from the panel | code |
| N7 | Change the contents of patterns | commands 0x0B (read) and 0x0C (write), by bank and pattern, as the MIDI Control Center does | documented (the function); code |
| N8 | Know where it is | **in part, by listening.** With SYNC at INT or CLK, Start (FA) = playing from the top, Continue (FB) = going on, Stop (FC) = stopped or paused. With the factory settings and any SYNC it also sends, on the user channel, CC 50 each time the record mode changes (127 = Step or Real time, 0 = off), and CC 51 for STOP and 54 for PLAY, 127 when pressed and 0 when let go: FC without a CC 51 before it is a pause. Nothing tells Step from Real time, or gives the page, track, pattern or bank, and none of this can be asked for | code |
| N9 | Write to LEDs and display | `F0 00 20 6B 7F 42 02 00 10 <led> <value> F7` sets one LED or group, and 0x6B as `<led>` is **all 60 display segments at once**; `F0 00 20 6B 7F 42 02 7D 7D 0B <value> F7` sets every LED and segment, 0 = off. No message writes a text. The panel goes on writing over them | code |
| N10 | Read the panel | the factory test (command 0x02, page and parameter 0x7D, item 0x09, value above 0x40) makes the unit send each button, encoder and knob as a CC, and the pads as notes, over USB on channel 1. The CV outputs are off until power-off, and so are the panel's normal functions until M31 is sent. Answers and panel events leave on USB only. Not a way to watch normal use | code |

**For a script:** ask for setting 0x7D first (N2 with `7D`): 1 means the panel is locked, M31 clears it. After every
pattern transfer wait 2 seconds or more. The settings are written to the flash one second after the last
change, so wait longer than that before switching off [code]. Two states a script can get
into and must leave itself: `waiting.*` after a Start without a clock (send the clock, Continue, or M27), and
`locked.frozen` (send M31), where the panel looks normal and is dead to whoever stands in front of it.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `locked.transfer` | the panel is dead while a transfer runs | yes, M28 | stop sending and wait 2 s. What happens to unsaved edits: H7 | code |
| X2 | SYNC at INT or CLK | Start, Stop, Continue and clock are ignored; it is like this after every power-on | it always starts there | a hand on SYNC; M27 still stops playback | code |
| X3 | `locked.factory` | the test ends only at power-off | yes, M32 | power off and on. By the code M31 gives the buttons back meanwhile, still sent as CCs | code |

## Open questions

Nothing on this page was checked on a unit. To try first:

| ID | Question |
|---|---|
| Q1 | Does STOP leave Step mode (the manual) or not (the code, B9)? |
| Q2 | Does the hidden demo list (M50) open with three quick presses, and what does each demo hold? |
| Q3 | Do SAVE+COPY+PASTE+ERASE and 16+32+48+64 at power-on do what the code says? **Destructive: read H5 and H6, back up first** |
| Q4 | How hard must each pad be pressed to calibrate it? By the code `F0 00 20 6B 7F 42 08 00 32 <70–7F> F7` takes the present reading of one pad as its threshold, and `F0 00 20 6B 7F 42 06 41 F7` stores all 16: untried, and the right load isn't known |
| Q5 | What do the page LEDs' red and white mean (L7)? |
| Q6 | Does SHIFT+PLAY in a pause start from the top, as the manual says? In the code it takes the same way as PLAY |
| Q7 | Does REC+PLAY in a pause give Step (M24)? |
| Q8 | Do the display and LED messages (N9), the panel lock (M30) and the stop by M27 work as read? |
| Q9 | After the factory test is started, does clearing the panel lock bring the buttons back while they are still sent as CCs? The code says yes, and a script could then watch the panel (with the CV outputs off) |
| Q11 | Do ERASE with a page or a track button work outside Step mode, as the code has it (B13)? |
