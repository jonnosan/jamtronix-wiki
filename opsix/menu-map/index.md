# Korg opsix: menu map

How to get to every page of the opsix, opsix SE and opsix module. The pages, their order and what they set come from the
Owner's Manual (edition E6) and were checked against the code of **OS 3.1.2**, which also gave the hidden pages. No row
has been seen on a unit. The map is complete for the home page, the twelve page groups, the dialogs and the factory
reset. The buttons for the service modes were read from the code; their pages are listed only briefly. The opsix mk II and
opsix native are not covered.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route opsix STATE` prints a
route.

## Panel

Button names are written with both labels, the upper first. Nothing on the panel has a remote message of its own; the
Remote column gives the MIDI message with the same effect, where there is one.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM | knob: opens the program list and moves through it; changes the character or the program number on the Write pages, and **the selected setting on the GLOBAL pages** | none | documented; code (GLOBAL) |
| C2 | PAGE < / PAGE > | previous / next page of the group; they act when the page guide shows in the display. The pages go round, except in GLOBAL, where they stop at the ends | none | documented (that they change page); code (going round, the stops) |
| C3 | OP SELECT − / NO and OP SELECT + / YES | on the operator pages: choose operator 1–6, going round; both together: operator 1. In lists and questions: NO and YES (they blink while a question waits) | none | documented; code (going round) |
| C4 | ALGO | (the house symbol) the home page. **On the home page: All Sound Off** | `B0 78 00` on channel 1 has much the same effect; the page: none | documented; code |
| C5 | ANALYZER | spectrum, then oscilloscope, then the page you came from | none | documented; code |
| C6 | DATA ENTRY A–F | the six parameters on the display, in two rows of three: A B C over D E F; with SHIFT, fine steps | none | documented |
| C7 | MODE/ARP, PITCH/SEQ, LEVEL/EG/VOICE, MOD/V.PATCH, FILTER/MISC, EFFECT/GLOBAL | the page groups: the upper name alone, the lower name with SHIFT. Pressed again, the next page of the group | none | documented (the groups); code (pressed again) |
| C8 | DICE | (the dice symbol, INITIALIZE below it) randomise; with SHIFT, initialise | none | documented |
| C9 | WRITE/RECALL | save; with SHIFT, go back to the saved program. WRITE acts when you let go | none | documented; code (on release) |
| C10 | SHIFT | the second function of a control, and shows the values on the page for a while. **Double-click locks it**; one more press unlocks it | none | documented |
| C11 | RATIO OP 1–6 | operator ratio; with SHIFT, operator mode. The LED shows red for a carrier, blue for a modulator, purple for both | ratio: CC 108–113 | documented |
| C12 | LEVEL OP 1–6 | operator level; with SHIFT, waveform | level: CC 102–107 | documented |
| C13 | TAP TEMPO | tempo, by tapping | none | documented |
| C14 | ARPEGGIATOR | arpeggiator on or off; held, latch | none | documented |
| C15 | SEQUENCER/FAVORITES | what the STEP buttons do: sequencer steps or favourite programs. On the module a third choice, with both LEDs lit: play notes | none | documented |
| C16 | PLAY, REC, CLEAR, DUP. | the sequencer; see the second table under "States" | PLAY: `FA` starts, `FC` stops, if Rx Transport is on | documented |
| C17 | STEP 1–16 | steps, favourites or (module) notes; with SHIFT, step jump or, for 1–4, FAVORITE BANKS A–D | none | documented |
| C18 | Power | (rear panel; on the module, the front) on; hold until `Shutting down...` for off | none | documented |
| C19 | VOLUME, OCTAVE −/+, pitch and modulation wheels | sound and range; no effect on the page. Not on the module, but for VOLUME | none | documented |

## Overview

Every box marked "edit" opens from every other one by its button; only the way from the home page is drawn.

```mermaid
stateDiagram-v2
    off --> home: power-on
    off --> factory_reset: hold SHIFT and WRITE
    home --> analyzer: ANALYZER
    home --> program_list: PROGRAM knob
    program_list --> home: YES or NO
    home --> edit_mode: MODE
    home --> edit_pitch: PITCH
    home --> edit_level: LEVEL
    home --> edit_mod: MOD
    home --> edit_filter: FILTER
    home --> edit_effect: EFFECT
    home --> edit_arp: SHIFT+ARP
    home --> edit_seq: SHIFT+SEQ
    home --> edit_voice: SHIFT+VOICE
    home --> edit_v_patch: SHIFT+V.PATCH
    home --> edit_misc: SHIFT+MISC
    home --> edit_global: SHIFT+GLOBAL
    edit_misc --> user_alg: YES on USER ALG
    home --> randomize: DICE
    home --> initialize: SHIFT+DICE
    home --> recall: SHIFT+RECALL
    home --> write: WRITE
    home --> utility: both PAGE buttons and ALGO
    edit_global --> life: SHIFT+NO+YES
    home --> snake: STEP 1, 4, 6 and 9
```

## States

Pages are in the order PAGE > steps through them. A group opens at the page last used in it, so a path ends with "PAGE >
to page": step until the title shows.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `home` | the program number and name, the algorithm as a drawing, `ALGO ATK DECAY` and the names of the three effects | (home) | algorithm, attack, decay/release, the first parameter of FX 1, 2 and 3 | documented |
| S2 | `analyzer.spectrum` | a spectrum | ANALYZER | nothing | documented; code |
| S3 | `analyzer.oscilloscope` | a waveform | ANALYZER x2 | nothing | documented; code |
| S4 | `program-list` | `Change Program?`, a list, `NO` and `YES` | PROGRAM | the program; it sounds as soon as it is highlighted | documented; code |
| S5 | `edit.mode` | `MODE: OP1` (the operator number follows OP SELECT) | MODE/ARP | operator mode (FM, ring mod, filter, filter FM, wave folder, effect, bypass, mute), waveform; **the other fields depend on the mode**, and in Effect mode on the effect | documented; code |
| S6 | `edit.pitch.pitch` | `PITCH: OP1` | PITCH/SEQ, PAGE > to page | FREQ: RATIO or FIXED; transpose. With RATIO: COARSE, FINE, DETUNE; with FIXED: x100, x1, x0.01 | documented; code |
| S7 | `edit.pitch.p-mod` | `P MOD: OP1` | PITCH/SEQ, PAGE > to page | EG1 and LFO1 to pitch, velocity, their control sources and the velocity destination | documented; code |
| S8 | `edit.level.eg` | `EG:OP1` | LEVEL/EG/VOICE, PAGE > to page | ATK, DECAY, REL, LEVEL, SUS, CURVE | documented; code |
| S9 | `edit.level.ktrk` | `KTRK:OP1` | LEVEL/EG/VOICE, PAGE > to page | level key tracking: low and high slope, centre key, low and high curve | documented; code |
| S10 | `edit.level.lmod` | `LMOD:OP1` | LEVEL/EG/VOICE, PAGE > to page | LFO1 and velocity to level, control source | documented; code |
| S11 | `edit.mod.eg1` | `EG1 PITCH` | MOD/V.PATCH, PAGE > to page | ATK, DECAY, REL, SUS, CURVE | documented; code |
| S12 | `edit.mod.eg2` | `EG2 FLTR` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S13 | `edit.mod.eg3` | `EG3` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S14 | `edit.mod.lfo1` | `LFO1 OP` | MOD/V.PATCH, PAGE > to page | WAVE, SPEED, KSYNC, PHASE, TEMPO (sync), FADE | documented; code |
| S15 | `edit.mod.lfo2` | `LFO2 FLTR` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S16 | `edit.mod.lfo3` | `LFO3` | MOD/V.PATCH, PAGE > to page | the same | documented; code |
| S17 | `edit.filter.filter` | `FILTER` | FILTER/MISC, PAGE > to page | TYPE, CUTOFF, EG2, ENABLE, RESO, CTRL | documented; code |
| S18 | `edit.filter.fltr-mod` | `FLTR MOD` | FILTER/MISC, PAGE > to page | cutoff key tracking (LOW, HIGH, CENTER), LFO2, CTRL | documented; code |
| S19 | `edit.effect.fx1` | `FX1` | EFFECT/GLOBAL, PAGE > to page | effect type, ENABLE, and four parameters that depend on the type | documented; code |
| S20 | `edit.effect.fx2` | `FX2` | EFFECT/GLOBAL, PAGE > to page | the same | documented; code |
| S21 | `edit.effect.fx3` | `FX3` | EFFECT/GLOBAL, PAGE > to page | the same | documented; code |
| S22 | `edit.arp` | `ARPEGGIATOR` | SHIFT+MODE/ARP | RUN (off, on, latch), PTRN, RESO, GATE, OCT | documented; code |
| S23 | `edit.seq.sequencer` | `SEQUENCER` | SHIFT+PITCH/SEQ, PAGE > to page | TEMPO, RESO, SWING, MODE (direction), LENGTH (1–16 steps), ACTIVE (notes, motion or both) | documented; code |
| S24 | `edit.seq.seq-note` | `SEQ NOTE`; the selected step blinks | SHIFT+PITCH/SEQ, PAGE > to page | for the step chosen with STEP 1–16: LANE (which of six notes), NOTE, START, ACTIVE, VEL, GATE | documented; code |
| S25 | `edit.seq.motion` | `MOTION`; the selected step blinks | SHIFT+PITCH/SEQ, PAGE > to page | LANE 1–6, what it moves (scope and destination), VALUE at the chosen step, SYNC, CURVE | documented; code |
| S26 | `edit.seq.seq-util` | `SEQ UTIL` | SHIFT+PITCH/SEQ, PAGE > to page | TARGET (notes or a motion lane), FUNC and its arguments. **YES does it** | documented; code |
| S27 | `edit.voice` | `VOICE` | SHIFT+LEVEL/EG/VOICE | ASSIGN (poly, mono, mono legato), GLIDE, TIME, UNISON, DETUNE, SPREAD | documented; code |
| S28 | `edit.v-patch` | `V.PATCH` and the numbers 1–12, the current one highlighted | SHIFT+MOD/V.PATCH | for each of 12 connections: source, intensity, control source, destination | documented; code |
| S29 | `edit.misc.prog-pitch` | `PROG PITCH` | SHIFT+FILTER/MISC, PAGE > to page | transpose, octave, bend up and down, LFO1 to pitch | documented; code |
| S30 | `edit.misc.prog-misc` | `PROG MISC` | SHIFT+FILTER/MISC, PAGE > to page | program level, algorithm feedback, oscillator phase, lo-fi | documented; code |
| S31 | `edit.misc.user-alg` | `USER ALG`, `Press 'YES' to edit user algorithm` | SHIFT+FILTER/MISC, PAGE > to page | nothing; the way into `user-alg.*` | documented; code |
| S32 | `edit.misc.op-util` | `OP UTIL`, `PRESS 'YES' TO EXECUTE` | SHIFT+FILTER/MISC, PAGE > to page | COPY OP, COPY EG or COPY KTRK; FROM and TO. `SELECT DIFFERENT OPs` if they are the same | documented; code |
| S33 | `user-alg.fm-matrix` | `FM MATRIX`: a grid of dots, operators across and down | SHIFT+FILTER/MISC, PAGE > to page, YES, PAGE > to page | for the operator chosen with OP SELECT: its own feedback, its level into each other operator | documented; code |
| S34 | `user-alg.direct-out` | `DIRECT OUT` | SHIFT+FILTER/MISC, PAGE > to page, YES, PAGE > to page | which operators are heard directly | documented; code |
| S35 | `edit.global.tune` | `Global Parameters`, Cat. `TUNE` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Master Tune, Transpose | documented; code |
| S36 | `edit.global.midi` | `Global Parameters`, Cat. `MIDI` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Global Channel, Local Control, Clock, Convert Position, Rx and Tx switches, Aftertouch Src | documented; code |
| S37 | `edit.global.ctrl` | `Global Parameters`, Cat. `CTRL` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Velocity Curve, Aftertouch Curve, Prog Chg Lock, Knob Mode, SST Hold Time; on the module also Note Trigger Vel | documented; code |
| S38 | `edit.global.seq` | `Global Parameters`, Cat. `SEQ` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Trigger Quantize, Record Quantize, Metronome, Metronome Level, High Click, Key Trig Velocity | documented; code |
| S39 | `edit.global.sys` | `Global Parameters`, Cat. `SYS` | SHIFT+EFFECT/GLOBAL, PAGE > to page | Auto Power Off, Screen Bright, LED Bright, System ID, USB Network (`RESTART REQUIRED` after changing it) | documented; code |
| S40 | `value-list` | `Change Wave?` or `Change Effect?`, a list, `NO` and `YES` | EFFECT/GLOBAL, DATA ENTRY A | the waveform or effect type. Closes by itself after a short time, keeping the choice | code |
| S41 | `randomize.settings` | `Randomize`, `PRESS 'YES' TO RANDOMIZE` | DICE | SCOPE (the program or a part of it), TYPE (RND, SHFFL, NOISE), AMT | documented; code |
| S42 | `randomize.confirm` | `Randomize Program?` (or the scope chosen), over the page | DICE, YES | nothing | documented; code |
| S43 | `initialize` | `Initialize all param values?` | SHIFT+DICE | nothing | documented; code |
| S44 | `recall` | `Revert current changes?` | SHIFT+WRITE/RECALL | nothing | documented; code |
| S45 | `write.name` | `Write Program` and the name, YES and NO blinking | WRITE/RECALL | the name: PROGRAM changes the character, SHIFT the kind of character, PAGE or DATA ENTRY moves the cursor, SHIFT+PAGE < deletes, SHIFT+PAGE > inserts a space | documented; code |
| S46 | `write.destination` | `Write destination`, the program it goes to | WRITE/RECALL, YES | the program number to write to: PROGRAM or a DATA ENTRY knob | documented; code |
| S47 | `import-sysex` | `Import SysEx?`, `Overwrite programs` and the range of 32 | receive a DX7 bank | the first of the 32 programs: PROGRAM or PAGE | documented; code |
| S48 | `power-off-countdown` | a notice that auto power-off is on, with the minutes left | wait | nothing | code |
| S49 | `factory-reset.choice` | `Factory Reset`, `WHAT DO YOU WANT TO RESET?` | power-on: SHIFT+WRITE/RECALL | Preset, Global or All: PROGRAM or PAGE | documented; code |
| S50 | `factory-reset.confirm` | `Reset all preset programs?`, `Reset global settings?` or `Reset all data?` | power-on: SHIFT+WRITE/RECALL, WRITE/RECALL | nothing | documented; code |
| S51 | `utility.diagnostics` | `Diagnostics` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | `Show Controller Values`; `Turn On All Leds` (off, on, animated, flashing steps) with `Begin` and `End` | code |
| S52 | `utility.test-signal` | `Test Signal` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | a test tone: Enable, Frequency, Level, Channel | code |
| S53 | `utility.stats` | `Stats` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | nothing; CPU use, voices sounding, voices stolen, temperature | code |
| S54 | `utility.build-info` | `Build Info` | PAGE <+PAGE >+ALGO, SHIFT+PAGE > to page | nothing; the version | code |
| S55 | `life` | a grid of cells that plays notes; `A:Mutate B:Rate C:Auto`, `D:Tone E:Root F:Rhythm` | SHIFT+EFFECT/GLOBAL, SHIFT+NO+YES | DATA ENTRY A–F, as labelled; NO and YES move a value from −3 to 0 (the octave, inferred). PLAY does nothing here | code; inferred (the octave) |
| S56 | `snake` | a snake game: `Speed:`, `Points:` | STEP 1+STEP 4+STEP 6+STEP 9 | PAGE < or NO turns left, PAGE > or YES right | code |
| S57 | `service.factory-test` | `Factory Test`, then entry, all LEDs, switches/LEDs, knobs, rotary encoder, calibration, OLED, pedal, keyboard, end | power-on: REC+DUP.+STEP 1 | STEP 16 goes on (YES on the encoder page), and on the last page **switches the unit off**; the calibration page sets the wheels and aftertouch. Pages for parts a model lacks are left out | code |
| S58 | `service.kis-test` | `KIS Test`: four pages, `Internal` (with a MIDI loop-back check), `Model And Version`, `Audio`, `Auto Power Off` | power-on: REC+DUP.+STEP 2 | STEP 16 goes on, and on the last page **switches the unit off** | code |
| S59 | `service.validation` | `Service Validation`, then a page titled `Validation`: entry, MIDI loop-back, all LEDs, switches/LEDs, knobs, rotary encoder, wheels, OLED, pedal, keyboard, aftertouch, audio | power-on: REC+DUP.+STEP 3 | STEP 16 goes on; there is no end page | code |
| S60 | `service.oled-test` | `OLED Test`, and nothing more: the synth program adds no test pages | power-on: PAGE <+OP SELECT + | nothing | code |
| S61 | `service.usb-boot` | `USB Boot Mode` | power-on: REC+DUP.+SEQUENCER/FAVORITES | nothing; Korg's USB Boot Utility also shows the buttons | documented (the mode); code (the buttons) |

These lie over any of the pages. They are told apart by the LEDs, and most of them can be on together with a page
change.

| ID | Overlay | You see | How it starts and ends | Tag |
|---|---|---|---|---|
| O1 | Sequencer playing | PLAY lit; the steps run | PLAY; again to stop. It always starts from step 1 | documented |
| O2 | Key trigger | each key starts the sequence, transposed to the key | SHIFT+PLAY; held long, with latch | documented |
| O3 | Step recording | REC lit, STEP 1 blinking, the display on `SEQ NOTE` | REC while stopped. Ends by itself after the last step, or with REC. A held key + STEP records a tie | documented |
| O4 | Real-time recording | REC and PLAY lit | REC while playing, or PLAY then REC. Records notes and up to six knob, slider or wheel movements (`Motion Full` after six). REC ends it; recording a movement also ends by itself after the set number of steps | documented |
| O5 | Mute while CLEAR is held |  | CLEAR held while playing; in real-time recording it deletes the notes instead | documented |
| O6 | Choosing steps to erase | `Select step(s) to clear`, `Release to erase steps` | CLEAR held while stopped, then STEP 1–16; **erases when you let go** | documented; code |
| O7 | Choosing steps to copy | `Select step(s) to duplicate`, `Select destination` | DUP. held, STEP for the source (two for a range), then for each destination; copies when you let go | documented; code |
| O8 | STEP buttons mute steps | SEQUENCER lit, no SEQ page on the display, REC dark | STEP turns a step off or on. Motion goes on through a muted step | documented |
| O9 | STEP buttons choose a step | SEQUENCER lit, a SEQ page on the display or REC lit | STEP selects the step and shows `SEQ NOTE`; SHIFT+STEP on the selected step lengthens its gate by 25 % | documented |
| O10 | STEP buttons jump | the sequencer playing | SHIFT+STEP jumps to that step and shortens the pattern while it lasts | documented |
| O11 | STEP buttons recall favourites | FAVORITES lit | SEQUENCER/FAVORITES. STEP recalls, SHIFT+STEP 1–4 changes bank, WRITE held + STEP stores the current program there | documented |
| O12 | STEP buttons play notes (module) | both LEDs lit | SEQUENCER/FAVORITES. 1–13 an octave, 14 velocity, 15 and 16 octave down and up | documented |
| O13 | Arpeggiator | `Arpeggiator Run = On`, `Latch` or `Off`, for a moment | ARPEGGIATOR; held, latch | documented |
| O14 | SHIFT locked | every control does its second function | SHIFT twice quickly; SHIFT once to end | documented |

## Moves

YES is OP SELECT +, NO is OP SELECT −. `back` is the page that was showing before the dialog.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `home` | if auto power-off is on, a notice comes first: YES opens GLOBAL SYS, anything else closes it | none | documented; code (the notice) |
| M2 | `analyzer.*`, `edit.*`, `user-alg.*` | ALGO | `home` |  | none | documented; code |
| M3 | `home` | ALGO | same | All Sound Off | `B0 78 00` | documented; code |
| M4 | `home` | SHIFT+ALGO | same | the display stays; the opsix sends a MIDI-CI Discovery message | none | code |
| M5 | `home`, `edit.*`, `user-alg.*` | ANALYZER | `analyzer.spectrum` |  | none | documented; code |
| M6 | `analyzer.spectrum` | ANALYZER | `analyzer.oscilloscope` |  | none | documented; code |
| M7 | `analyzer.oscilloscope` | ANALYZER | back | to the page before the analyzer | none | documented; code |
| M8 | `home`, `analyzer.*`, `edit.mode`, `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.arp`, `edit.seq.*`, `edit.voice`, `edit.v-patch`, `edit.misc.*`, `user-alg.*` | PROGRAM | `program-list` | Prog Chg Lock can limit this to the home page, or to SHIFT+PROGRAM: `Locked: Use on the Home page`, `Locked: Use Shift+Program`. **Not from GLOBAL (M95)** | none | documented; code (the messages, GLOBAL) |
| M9 | `program-list` | PROGRAM | same | the highlighted program sounds at once | none | documented |
| M10 | `program-list` | PAGE > | same | one program on; PAGE < one back; stops at the ends | none | documented; code (one at a time) |
| M11 | `program-list` | YES | back | keeps the new program; **unsaved edits to the old one are lost** | none | documented; code |
| M12 | `program-list` | NO | back | returns to the previous program | none | documented; code |
| M13 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | MODE/ARP | `edit.mode` |  | none | documented; code |
| M14 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | PITCH/SEQ | `edit.pitch.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M15 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | LEVEL/EG/VOICE | `edit.level.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M16 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | MOD/V.PATCH | `edit.mod.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M17 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | FILTER/MISC | `edit.filter.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M18 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | EFFECT/GLOBAL | `edit.effect.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M19 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+MODE/ARP | `edit.arp` |  | none | documented; code |
| M20 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+PITCH/SEQ | `edit.seq.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M21 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+LEVEL/EG/VOICE | `edit.voice` |  | none | documented; code |
| M22 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+MOD/V.PATCH | `edit.v-patch` | shows the connection last used | none | documented |
| M23 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+FILTER/MISC | `edit.misc.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M24 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+EFFECT/GLOBAL | `edit.global.*` | from any other group: opens the page last used | none | documented (the group); code (the last page) |
| M25 | `edit.pitch.*` | PITCH/SEQ | next, wraps | already in the group | none | code |
| M26 | `edit.level.*` | LEVEL/EG/VOICE | next, wraps | already in the group | none | code |
| M27 | `edit.mod.*` | MOD/V.PATCH | next, wraps | already in the group | none | code |
| M28 | `edit.filter.*` | FILTER/MISC | next, wraps | already in the group | none | code |
| M29 | `edit.effect.*` | EFFECT/GLOBAL | next, wraps | already in the group | none | code |
| M30 | `edit.seq.*` | SHIFT+PITCH/SEQ | next, wraps | already in the group | none | code |
| M31 | `edit.misc.*` | SHIFT+FILTER/MISC | next, wraps | already in the group | none | code |
| M32 | `edit.global.*` | SHIFT+EFFECT/GLOBAL | next, wraps | already in the group | none | code |
| M33 | `edit.v-patch` | SHIFT+MOD/V.PATCH | same | already there: the next of the 12 connections; PAGE does it too | none | documented (PAGE); code (the button) |
| M34 | `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.seq.*`, `edit.misc.*`, `user-alg.*` | PAGE > | next, wraps |  | none | documented; code (going round) |
| M35 | `edit.pitch.*`, `edit.level.*`, `edit.mod.*`, `edit.filter.*`, `edit.effect.*`, `edit.seq.*`, `edit.misc.*`, `user-alg.*` | PAGE < | prev, wraps |  | none | documented; code (going round) |
| M36 | `edit.global.*` | PAGE > | next | stops at SYS; DATA ENTRY A or D does the same | none | documented; code (the stop) |
| M37 | `edit.global.*` | PAGE < | prev | stops at TUNE | none | documented; code (the stop) |
| M38 | `edit.global.*` | PAGE < x4 | `edit.global.tune` | from any category, because it stops at the first | none | code |
| M39 | `edit.pitch.*` | PAGE > to page | `edit.pitch.pitch` | until the title reads `PITCH`; from there count | none | documented; code |
| M40 | `edit.level.*` | PAGE > to page | `edit.level.eg` | until the title reads `EG`; from there count | none | documented; code |
| M41 | `edit.mod.*` | PAGE > to page | `edit.mod.eg1` | until the title reads `EG1 PITCH`; from there count | none | documented; code |
| M42 | `edit.filter.*` | PAGE > to page | `edit.filter.filter` | until the title reads `FILTER`; from there count | none | documented; code |
| M43 | `edit.effect.*` | PAGE > to page | `edit.effect.fx1` | until the title reads `FX1`; from there count | none | documented; code |
| M44 | `edit.seq.*` | PAGE > to page | `edit.seq.sequencer` | until the title reads `SEQUENCER`; from there count | none | documented; code |
| M45 | `edit.misc.*` | PAGE > to page | `edit.misc.prog-pitch` | until the title reads `PROG PITCH`; from there count | none | documented; code |
| M46 | `user-alg.*` | PAGE > to page | `user-alg.fm-matrix` | until the title reads `FM MATRIX`; from there count | none | documented; code |
| M47 | `edit.mode`, `edit.pitch.*`, `edit.level.*`, `user-alg.*` | OP SELECT + | same | the next operator; OP SELECT − the one before | none | documented |
| M48 | `edit.global.*` | OP SELECT + | same | the next parameter; OP SELECT − the one before. DATA ENTRY B or E too; C or F sets the value | none | documented; code |
| M49 | `edit.misc.user-alg` | YES | `user-alg.*` | leave it by opening any other page | none | documented; code |
| M50 | `edit.misc.op-util` | YES | same | **copies over the TO operator** | none | documented; code |
| M51 | `edit.seq.seq-util` | YES | same | **does the chosen function**, CLEAR included, to the steps | none | documented; code |
| M52 | `edit.seq.sequencer`, `edit.seq.seq-note` | STEP 1–16 | `edit.seq.seq-note` | SEQUENCER lit; selects that step | none | documented |
| M53 | `edit.seq.motion` | STEP 1–16 | same | selects the step whose value is edited | none | documented |
| M54 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | REC | `edit.seq.*` | the `SEQ NOTE` page; sequencer stopped: **step recording starts**, so it is not a way to get about | none | documented |
| M55 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | PLAY | same | starts or stops the sequencer | `FA` to start, `FC` to stop | documented |
| M56 | `edit.effect.*` | DATA ENTRY A | `value-list` | the effect type | none | code |
| M57 | `edit.mode` | DATA ENTRY D | `value-list` | the waveform | none | code |
| M93 | `edit.mod.lfo1`, `edit.mod.lfo2`, `edit.mod.lfo3` | DATA ENTRY A | `value-list` | the LFO's waveform | none | code |
| M94 | `value-list` | wait | back | after a short time, keeping the choice. Any other button or knob does the same, and then its normal job. PAGE only moves one entry along the list | none | code |
| M95 | `edit.global.*` | PROGRAM | same | **changes the selected global setting at once** (H14) | none | code |
| M58 | `value-list` | YES | back | keeps the choice | none | code |
| M59 | `value-list` | NO | back | goes back to the old value | none | code |
| M60 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | DICE | `randomize.settings` | lies over the page you were on | none | documented; code |
| M61 | `randomize.settings` | YES | `randomize.confirm` |  | none | documented; code |
| M62 | `randomize.settings` | DICE | `randomize.confirm` |  | none | code |
| M63 | `randomize.settings` | NO | back | closes the page | none | code |
| M64 | `randomize.confirm` | YES | `randomize.settings` | **randomises** | none | documented; code |
| M65 | `randomize.confirm` | DICE | `randomize.settings` | **randomises; each further DICE does it again without asking**, until YES or NO is pressed | none | code |
| M66 | `randomize.confirm` | NO | `randomize.settings` |  | none | code |
| M67 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+DICE | `initialize` |  | none | documented; code |
| M68 | `initialize` | YES | back | **sets every parameter of the program in use to the INIT values**; `Program Initialized` | none | documented; code |
| M69 | `initialize` | NO | back |  | none | documented; code |
| M70 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | SHIFT+WRITE/RECALL | `recall` |  | none | documented; code |
| M71 | `recall` | YES | back | **drops all unsaved edits**; `Program Recalled` | none | documented; code |
| M72 | `recall` | NO | back |  | none | documented; code |
| M73 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | WRITE/RECALL | `write.name` | when you let go, unless a STEP was pressed meanwhile (that stores a favourite) | none | documented; code (on release) |
| M74 | `write.name` | YES | `write.destination` | WRITE does the same | none | documented; code (WRITE) |
| M75 | `write.destination` | YES | back | **overwrites the program shown**; `Write Completed`. WRITE does the same | none | documented; code (WRITE) |
| M76 | `write.name`, `write.destination` | NO | back | `Write Cancelled`; the typed name is not kept | none | documented (NO cancels); code (the message); inferred (the name) |
| M77 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | receive a DX7 bank | `import-sysex` | a 32-voice DX7 bank dump arrives over MIDI or USB; judged half a second after its last block. A bad one gives `No readable data` or `Unsupported data` | the bank dump itself, 4,104 bytes | documented; code (the half second, the length) |
| M78 | `import-sysex` | YES | back | **overwrites 32 programs**, from the number shown. If the program in use is one of them it is loaded again, without its unsaved edits | none | documented; code |
| M79 | `import-sysex` | NO | back |  | none | documented; code |
| M80 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | wait | `power-off-countdown` | Auto Power Off on, and no panel, key or MIDI use for most of the four hours | none | documented (the time); code (the notice) |
| M81 | `power-off-countdown` | YES | `edit.global.*` | the SYS page | none | code |
| M82 | `power-off-countdown` | NO | back | any other button does what it normally does | none | code |
| M83 | `off` | power-on: SHIFT+WRITE/RECALL | `factory-reset.choice` |  | none | documented; code |
| M84 | `factory-reset.choice` | WRITE/RECALL | `factory-reset.confirm` |  | none | documented; code |
| M85 | `factory-reset.confirm` | YES | same | **resets what was chosen**; `Factory Reset Completed`, then switch off and on | none | documented; code |
| M86 | `factory-reset.confirm` | NO | `factory-reset.choice` | the choice page itself has no way out: to leave without a reset, switch off there | none | documented; code (no way out) |
| M87 | `home` | PAGE <+PAGE >+ALGO | `utility.diagnostics` | hold both PAGE buttons, press ALGO, on the home page | none | code |
| M88 | `utility.*` | SHIFT+PAGE > | next, wraps | plain PAGE > steps through the fields first, then to the next page | none | code |
| M89 | `utility.*` | SHIFT+PAGE < | prev, wraps | the other way | none | code |
| M90 | `utility.*`, `life`, `snake` | ALGO | `home` | any page-group button leaves too. Not while `Show Controller Values` is on: switch that off first | none | code; inferred (leaving) |
| M91 | `edit.global.*` | SHIFT+NO+YES | `life` | hold SHIFT and NO, press YES, on any GLOBAL page | none | code |
| M92 | `home`, `analyzer.*`, `edit.*`, `user-alg.*` | STEP 1+STEP 4+STEP 6+STEP 9 | `snake` | all four held at once, sequencer stopped, STEP buttons on SEQUENCER or FAVORITES. **The presses also do their normal job** | none | code |
| M96 | `off` | power-on: REC+DUP.+STEP 1 | `service.factory-test` | all held before switching on (H15) | none | code |
| M97 | `off` | power-on: REC+DUP.+STEP 2 | `service.kis-test` | as M96 | none | code |
| M98 | `off` | power-on: REC+DUP.+STEP 3 | `service.validation` | as M96 | none | code |
| M99 | `off` | power-on: PAGE <+OP SELECT + | `service.oled-test` | as M96 | none | code |
| M100 | `off` | power-on: REC+DUP.+SEQUENCER/FAVORITES | `service.usb-boot` | H6 | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Change the algorithm | `home` | DATA ENTRY A; past 40 is the user algorithm | documented |
| T2 | Make a user algorithm | `user-alg.fm-matrix` | OP SELECT for the operator, DATA ENTRY for its level into each other one; then `user-alg.direct-out`. Choose "User" as the algorithm on `home` | documented; inferred (the order) |
| T3 | Save a program | `write.destination` | PROGRAM to the number, YES | documented |
| T4 | Try an edit against the saved program | `recall` | YES gives the saved one back. There is no undo: the edit is gone | documented |
| T5 | Copy one operator to another | `edit.misc.op-util` | COPY OP, FROM, TO, YES | documented |
| T6 | Route a controller to a parameter | `edit.v-patch` | pick one of the 12 connections; source, intensity, destination | documented |
| T7 | Set the MIDI channel or the clock source | `edit.global.midi` | OP SELECT to Global Channel or Clock, DATA ENTRY C or F. Saved at once, for all programs | documented |
| T8 | Stop it switching itself off | `edit.global.sys` | Auto Power Off to Off | documented |
| T9 | Guard against changing the program by accident | `edit.global.ctrl` | Prog Chg Lock: Shift or Home | documented |
| T10 | Record a sequence step by step | `edit.seq.seq-note` | stop the sequencer, SEQUENCER lit, REC, play each note or chord; save the program to keep it | documented |
| T11 | Erase one step | any page | hold CLEAR, press the STEP, let go of CLEAR | documented |
| T12 | Clear a motion lane | `edit.seq.seq-util` | TARGET to the lane, FUNC to CLEAR, YES | documented |
| T13 | Store a favourite | any page | FAVORITES lit; hold WRITE, press a STEP | documented |
| T14 | Load a DX7 bank | `import-sysex` | choose the first program *before* sending; check the range shown; YES | documented |
| T15 | See the version and the CPU load | `utility.build-info`, `utility.stats` | nothing to set | code |

## Take care

The rows with a state or a move number erase or replace something; the others only need knowing.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M75 | overwrites the program shown, after the two questions of the Write pages | documented |
| H2 | M78 | overwrites 32 programs at once, and drops the unsaved edits of the one in use if it is among them | documented; code (the edits) |
| H3 | M85, `factory-reset.confirm` | Preset restores the factory programs, Global the settings; **All also erases every user program**. Never switch off during it | documented |
| H4 | M68, M71, M64, M65 | the edit in use is replaced and there is no undo. The saved program isn't touched until you write | documented; code (no undo) |
| H5 | M50, M51 | copy over an operator, or change or clear steps, at once and without a question. Only M71 gets the old state back, with the rest of the edits | documented; inferred (no question, no undo) |
| H6 | `service.usb-boot` | the unit becomes a USB disk holding its own system; it is for Korg's recovery tool. To get out, pull the power plug | documented; code |
| H7 | `service.factory-test` | its calibration page stores new wheel and aftertouch calibration | code; inferred (that it is stored) |
| H8 | Choosing another program, by knob, favourite or MIDI | unsaved edits are lost, the recorded sequence with them | documented |
| H9 | Auto power-off, on by default | after about four hours without use the unit switches off; unsaved edits are lost | documented |
| H10 | The snake buttons | with FAVORITES lit, each of the four presses also recalls a favourite, which drops unsaved edits; with SEQUENCER lit they switch steps off and on | code; documented (what STEP does) |
| H11 | Show Controller Values on the Diagnostics page (no buttons work as usual) | while it is on, button and knob movements are shown instead of acting. The PROGRAM knob still works: use it to switch this off | code |
| H12 | The Test Signal page | a continuous tone while Enable is on: turn the volume down first | code |
| H13 | USB Network on the SYS page | needs a restart, and the wrong choice cuts Korg's software off from the unit; MIDI over USB is separate | documented; inferred (MIDI) |
| H14 | M95 | someone expecting the program list alters a global setting instead, and it is kept at once | code |
| H15 | `service.kis-test`, `service.validation`, `service.oled-test` | no way back to normal running was found but switching off. The combinations differ by one button, so a slip can give USB Boot Mode (H6) | code |

## Remote navigation

**No.** A script can't press the opsix's buttons or learn which page shows. It can change the sound and the program
behind the page.

| ID | Fact | Tag |
|---|---|---|
| N1 | **Pages can't be opened over MIDI.** No CC, SysEx or Property Exchange message for a page or a button is documented or was found in the OS 3.1.2 code | documented; code |
| N2 | **One dialog can be opened**: a 32-voice DX7 bank dump brings up the import question. It can't be answered over MIDI, so it waits for a hand | documented; code (no remote buttons) |
| N3 | **The display can't be read.** Nothing sends its text, the page or the LEDs | documented; code |
| N4 | What can be read: the current program and channel (the ChannelList resource), the program names (ProgramList) and the values of 22 parameters (X-ProgramEdit), over MIDI-CI Property Exchange; see [midi-documented.md](https://wiki.jamtronix.com/opsix/midi-documented/index.md) | documented |
| N5 | What can be changed without a page: the parameters with a CC, the program (bank select and program change, if Rx Prog Chg is on), and start and stop (`FA`, `FC`, if Rx Transport is on). These change the sound, not the page | documented |
| N6 | The USB network API ([midi-undocumented.md](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md)) reads and sets every parameter, and has calls for randomise and undo. Its message definitions have no call for a page, a button or the display; the nearest thing is an event that carries a panel layer number. It hasn't been tried on a unit | code |
| N7 | **To get to a known page by hand**: ALGO. From the Write, Initialize, Recall and import questions press NO first. Don't press ALGO twice: on the home page it silences the sound | documented; code |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `import-sysex` | the question can't be answered over MIDI | **yes**: a DX7 bank dump opens it | NO on the panel; YES overwrites 32 programs | documented; code |

## Open questions

| ID | Question |
|---|---|
| Q1 | None of this has been seen on a unit. The page names and what each page sets are from the manual (edition E6, 2023, older than OS 3.1) and agree with the code; going round, "pressed again", the hidden pages and the notices are from the code alone |
| Q2 | Documented and code disagree on one small thing: the manual says PAGE steps through the GLOBAL pages like any other; the code stops at TUNE and SYS |
| Q3 | The manual's own picture of the `SEQUENCER` page shows a field KEYTRG where its parameter list has ACTIVE. ACTIVE is taken to be the newer one |
| Q4 | The service-mode buttons (M96–M100) are from the code and haven't been tried. The factory reset's, read in the same way, agree with the manual |
| Q5 | Whether any service page erases user data, and whether the normal power button works there |
| Q6 | What the Life page does to the program in use: whether its notes or its scale are kept anywhere |
| Q7 | Whether STEP opens `SEQ NOTE` from the `SEQ UTIL` page as it does from `SEQUENCER` |
| Q8 | The code also holds a page for editing colours, with load and save. Nothing was found that opens it |
| Q9 | Whether SHIFT + a LEVEL slider opens the waveform list, as DATA ENTRY does |
| Q10 | The value list for Auto Power Off in OS 3.1.2 holds `20m` beside the documented Off and 4 hours; whether it can be chosen isn't known |
