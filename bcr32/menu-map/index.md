# Behringer BCR32: menu map

The front panel's modes and pages for the official firmware as the user manual (Rev1) and the 1.0.5 release notes
describe it, plus the boot loader hold from the maker's open-source repository. **Nothing was watched on a unit and no
firmware was read.** The map is complete at the level of modes and key pages; the values each page sets are listed,
not mapped. Keys are named by their printed ZAQ labels and numbers as in the manual (keys 5–20, encoders 25–56); in
the global settings the same keys pick other settings, as the Panel table says. The sequencer can run on any ZAQ
page, so running is not a state of its own here.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route bcr32 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | ZAQ/CTRL (1) | switch between CTRL (keys amber) and ZAQ (keys pink); held 3 s, the global settings (keys blue); in the settings or CV calibration, leave them | none | documented |
| C2 | keys 5–20: NOTE PITCH, NOTE VELOCITY, NOTE MUTE, NOTE DELAY, NOTE LENGTH, MIDI CTRL α, MIDI CTRL β, WAVE GEN, CHORD, STEP SKIP, SEQ START, SEQ LENGTH, SEQ OFFSET, CLOCK DIVIDER, SHUFFLE, DIRECTION | ZAQ: choose what the step encoders edit for the selected track; with INST SEL, drum voices 1–16 and a 13-note keyboard; in the global settings, keys 5–12 choose DEVICE MODE, DEVICE ID, OPERATION MODE, CV1 MEASURE, FOOTSWITCH 1, FOOTSWITCH 2, FIRMWARE VERSION, FACTORY RESTORE; in the ZAQ settings, keys 5–8 choose GATE OUT (DRUM VEL from 1.0.5), SYNC IN CLOCK, SYNC OUT CLOCK, SYNC IN START; in the CTRL settings, keys 5–6 choose OUTPUT ROUTING and MIDI THROUGH; in STORE and LOAD, the 16 slots of a page; CTRL: assignable | none (CTRL: each sends what it is assigned) | documented |
| C3 | TRACK SELECT T1–T4 (21–24) | choose the track to edit (it flashes); green playing, red muted; held, copy a track onto another; in the mixer, mute; CTRL: assignable | none | documented |
| C4 | encoders 25–56 (turn and push; the panel also prints 1–32 above them) | ZAQ: one per step 1–32; in ZAQ GLOBAL, settings 25–56; CTRL: assignable (turn continuous, push on/off) | none (CTRL: each sends what it is assigned) | documented |
| C5 | SELECT encoder (58), with push | change and confirm a value; held, with STORE, writes permanently; held, with an encoder after STORE, opens erase, export and import | none | documented |
| C6 | GLOBAL/EDIT (59) | ZAQ: ZAQ GLOBAL; held while turning an encoder, every step at once; held with STORE, the ZAQ or CTRL settings; CTRL: held with a control, assign it | none | documented |
| C7 | EXIT (60) | leave STORE, LOAD, GLOBAL, EDIT and the settings | none | documented |
| C8 | STORE (61) | store the pattern or preset (temporary until SELECT+STORE); first step of erase, export and import | none | documented |
| C9 | LOAD (62) / LEARN in CTRL | ZAQ: load a pattern; CTRL: held with a control, learn it from incoming MIDI | none | documented |
| C10 | TAP DELETE / < (63), TAP WRITE / > (64) | page down and up in STORE and LOAD, and in CTRL step through presets (each loads as it is reached); while recording, delete and change the record mode; in the mixer, 64 is note repeat | none | documented |
| C11 | INST SEL (65) | recording and step entry (drum voices); with WAVE GEN, scatter the selected drum voice on random steps | none | documented |
| C12 | MIXER (66) | the mixer, with the sequencer stopped; from 1.0.5, MIXER then T1–T4 mutes that track directly | none | documented |
| C13 | RESET (67) | back to step 1 | none | documented |
| C14 | PLAY/STOP (68) | start and stop the sequencer | not stated (see [midi-documented.md](https://wiki.jamtronix.com/bcr32/midi-documented/index.md) G1) | documented |
| C15 | FOOTSWITCH 1, 2 | ZAQ: start/stop and next pattern; CTRL: assignable | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> zaq: power on (DEVICE MODE = ZQR)
    off --> ctrl: power on (DEVICE MODE = CTRL)
    off --> bootloader: encoders held at power-on
    zaq --> ctrl: ZAQ/CTRL
    ctrl --> zaq: ZAQ/CTRL
    zaq --> settings: ZAQ/CTRL held 3 s
    ctrl --> settings: ZAQ/CTRL held 3 s
    settings --> cv_calibration: NOTE DELAY
    zaq --> zaq_global: GLOBAL/EDIT
    zaq_global --> zaq_settings: GLOBAL/EDIT+STORE
    zaq --> zaq_store: STORE
    zaq --> zaq_load: LOAD
    zaq_store --> zaq_memory: SELECT+encoder
    zaq --> zaq_mixer: MIXER
    zaq --> zaq_rec: INST SEL
    ctrl --> ctrl_memory: STORE, SELECT+encoder
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `zaq.note-pitch` | ZAQ: keys pink; each encoder's ring shows its step's pitch, the display the last step edited | (home) | each step's note (MIDI C2–G8; CV 0–10 V) | documented; inferred (that the unit starts on this page) |
| S2 | `zaq.note-velocity` | as S1, velocity | NOTE VELOCITY | each step's velocity 0–127 | documented |
| S3 | `zaq.note-mute` | step LEDs lit for steps that play | NOTE MUTE | each step played or muted | documented |
| S4 | `zaq.note-delay` | ring centred at no delay | NOTE DELAY | each step's timing, −5 (early) to +5 (late) | documented |
| S5 | `zaq.note-length` | the display shows the step's length | NOTE LENGTH | each step's length, a 96th to four beats | documented |
| S6 | `zaq.ctrl-alpha` | the display names the controller | MIDI CTRL α | each step's α value, off or 1–127 | documented |
| S7 | `zaq.ctrl-beta` | as S6 | MIDI CTRL β | each step's β value | documented |
| S8 | `zaq.wave-gen` | the display shows the generator's settings | WAVE GEN held | waveform, gain, rate, offset (encoders 33–36), and the targets (pitch, velocity, mute, delay, length, α, β keys) it is written onto | documented |
| S9 | `zaq.chord` | | CHORD | each step's chord or interval (MIDI only) | documented |
| S10 | `zaq.step-skip` | step LEDs lit for steps that play | STEP SKIP | each step played or skipped | documented |
| S11 | `zaq.seq-start` | | SEQ START | the track's first step | documented |
| S12 | `zaq.seq-length` | | SEQ LENGTH | the track's length, 1–32 | documented |
| S13 | `zaq.seq-offset` | the display shows the offset | SEQ OFFSET | offset 0–31 steps | documented |
| S14 | `zaq.clock-divider` | | CLOCK DIVIDER | the track's clock division (1, 2, 4, 8, 16, 32, 24, 12, 6, 3) | documented |
| S15 | `zaq.shuffle` | `E` or `O` and the amount | SHUFFLE | even-step and odd-step shuffle (encoders 30, 31) | documented |
| S16 | `zaq.direction` | | DIRECTION | forward, backward, two pendulums, random (SELECT encoder) | documented |
| S17 | `zaq-global` | encoders 25–56 are settings | GLOBAL/EDIT | 25 BPM (30–300), 26 clock source, 27 clock out, 28 MIDI thru, 29 note display, 30 scale, 31 scale root, 32 transpose, 33–34 pattern-switch CC, 35 quantise, 36 quantise on/off, 37–40 track mode (Chord/Drum), 41–48 each track's outputs and channel, 49–56 each track's α and β destinations; with T1–T4 held, encoders 25–40 set a drum track's 16 voice notes | documented |
| S18 | `zaq-settings` | keys 5–8 blue | GLOBAL/EDIT+STORE | gate level 5 or 10 V (DRUM VEL on key 5 from 1.0.5), sync in and out PPQN, how sync in starts (gate on the ring, or clock) | documented |
| S19 | `zaq-store` | page and slot keys; stored slots green, the current one flashing | STORE | where to store (pages 1–12 with < >, slots with keys 5–20); stored only until power-off | documented |
| S20 | `zaq-load` | as S19 | LOAD | which pattern to load; it takes over at the end of the current one. Holding one slot and pressing another makes a chain | documented |
| S21 | `zaq-memory.export` | export choices | STORE, SELECT+encoder 25 | encoder 29 all memory, 30 the twelve pages, 31 the current page, 32 the current pattern | documented |
| S22 | `zaq-memory.erase` | erase choices | STORE, SELECT+encoder 50 | encoder 31 the global settings to factory values, 32 every pattern (each pressed twice) | documented |
| S23 | `zaq-memory.import` | waiting for SysEx | STORE, SELECT+encoder 33 | nothing: incoming dumps are stored to their own slots | documented |
| S24 | `zaq-mixer` | track and voice keys green (playing) or red (muted) | MIXER | mutes of T1–T4 and of the 16 drum voices; note repeat (key 64 held with an encoder) | documented |
| S25 | `zaq-rec.note` | `NOTE` | INST SEL | nothing recorded: play the keyboard or voices; on a drum track, pick a voice and set its steps with the encoders | documented |
| S26 | `zaq-rec.monitor` | `MONITOR` | INST SEL, TAP WRITE | nothing recorded: play along with the running pattern | documented |
| S27 | `zaq-rec.record` | `RECORD` | INST SEL, TAP WRITE x2 | presses and incoming notes land on the nearest step; TAP DELETE with a note erases it | documented |
| S28 | `ctrl.play` | CTRL: keys amber; the controls send their assignments | ZAQ/CTRL | the preset (< > step through 64, each loading as reached) | documented |
| S29 | `ctrl.edit` | the control's type and fields | ZAQ/CTRL, GLOBAL/EDIT+a control | the control's message type (SELECT), then its fields with < > | documented |
| S30 | `ctrl.learn` | | ZAQ/CTRL, LEARN+a control | the control takes the next incoming message | documented |
| S31 | `ctrl.settings` | keys 5–6 blue | ZAQ/CTRL, GLOBAL/EDIT+STORE | output routing; MIDI thru source and destinations | documented |
| S32 | `ctrl.store` | preset slots | ZAQ/CTRL, STORE | where to store (< >); STORE again to confirm, a third time to write until power-off | documented |
| S33 | `ctrl-memory.export` | export choices | ZAQ/CTRL, STORE, SELECT+encoder 25 | encoder 31 all 64 presets, 32 the current preset | documented |
| S34 | `ctrl-memory.erase` | erase choices | ZAQ/CTRL, STORE, SELECT+encoder 50 | encoder 32 every preset (pressed twice) | documented |
| S35 | `ctrl-memory.import` | waiting for SysEx | ZAQ/CTRL, STORE, SELECT+encoder 33 | nothing: incoming dumps are stored to their own slots | documented |
| S36 | `settings` | ZAQ/CTRL and keys 5–12 blue | ZAQ/CTRL held 3 s | DEVICE MODE (NOTE PITCH), DEVICE ID 1–255 (NOTE VELOCITY), OPERATION MODE (NOTE MUTE), FOOTSWITCH 1 and 2 (NOTE LENGTH, MIDI CTRL α), FIRMWARE VERSION shown (MIDI CTRL β), FACTORY RESTORE (WAVE GEN) | documented |
| S37 | `cv-calibration` | `MIN`; keys 5–14 amber as a number pad | ZAQ/CTRL held 3 s, NOTE DELAY | for each CV output, the voltmeter's low and high readings, then a 0 V and +10 V check | documented |
| S38 | `bootloader` | not described | power-on: encoders 17+18+25+26 | nothing: waits for a firmware install over USB | documented ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)); inferred (what it shows) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power on | `zaq.note-pitch` | DEVICE MODE = ZQR | none | documented; inferred (the page) |
| M2 | `off` | power on | `ctrl.play` | DEVICE MODE = CTRL | none | documented |
| M3 | `off` | power-on: encoders 17+18+25+26 | `bootloader` | official firmware 1.0.5 or later | none | documented |
| M4 | any | power removed | `off` | | none | inferred (no power switch is described) |
| M5 | `zaq.*` | NOTE PITCH | `zaq.note-pitch` | | none | documented |
| M6 | `zaq.*` | NOTE VELOCITY | `zaq.note-velocity` | | none | documented |
| M7 | `zaq.*` | NOTE MUTE | `zaq.note-mute` | | none | documented |
| M8 | `zaq.*` | NOTE DELAY | `zaq.note-delay` | | none | documented |
| M9 | `zaq.*` | NOTE LENGTH | `zaq.note-length` | | none | documented |
| M10 | `zaq.*` | MIDI CTRL α | `zaq.ctrl-alpha` | | none | documented |
| M11 | `zaq.*` | MIDI CTRL β | `zaq.ctrl-beta` | | none | documented |
| M12 | `zaq.*` | WAVE GEN held | `zaq.wave-gen` | | none | documented |
| M13 | `zaq.wave-gen` | WAVE GEN released | back | | none | inferred |
| M14 | `zaq.*` | CHORD | `zaq.chord` | | none | documented |
| M15 | `zaq.*` | STEP SKIP | `zaq.step-skip` | | none | documented |
| M16 | `zaq.*` | SEQ START | `zaq.seq-start` | | none | documented |
| M17 | `zaq.*` | SEQ LENGTH | `zaq.seq-length` | | none | documented |
| M18 | `zaq.*` | SEQ OFFSET | `zaq.seq-offset` | | none | documented |
| M19 | `zaq.*` | CLOCK DIVIDER | `zaq.clock-divider` | | none | documented |
| M20 | `zaq.*` | SHUFFLE | `zaq.shuffle` | | none | documented |
| M21 | `zaq.*` | DIRECTION | `zaq.direction` | | none | documented |
| M22 | `zaq.*` | T1, T2, T3 or T4 | same | selects the track the pages edit | none | documented |
| M23 | `zaq.*` | GLOBAL/EDIT+an encoder | same | moves every step of the page at once to its maximum or minimum | none | documented |
| M24 | `zaq.*`, `zaq-rec.*` | PLAY/STOP | same | starts or stops the sequencer | not stated | documented |
| M25 | `zaq.*` | GLOBAL/EDIT | `zaq-global` | | none | documented |
| M26 | `zaq-global` | EXIT | `zaq.*` | | none | documented |
| M27 | `zaq-global` | MIDI CTRL α+MIDI CTRL β | same | with a scale chosen: rewrites the pattern's notes into it, for good | none | documented |
| M28 | `zaq.*`, `zaq-global` | GLOBAL/EDIT+STORE | `zaq-settings` | | none | documented |
| M29 | `zaq-settings` | EXIT | `zaq-global` | | none | documented |
| M30 | `zaq.*` | STORE | `zaq-store` | | none | documented |
| M31 | `zaq.*` | LOAD | `zaq-load` | | none | documented |
| M32 | `zaq-store`, `zaq-load` | EXIT | `zaq.*` | | none | documented |
| M33 | `zaq.*` | SELECT+STORE | same | after a store and EXIT: makes the stored pattern permanent | none | documented |
| M34 | `zaq-store` | SELECT+encoder 25 | `zaq-memory.export` | | none | documented |
| M35 | `zaq-store` | SELECT+encoder 50 | `zaq-memory.erase` | | none | documented |
| M36 | `zaq-store` | SELECT+encoder 33 | `zaq-memory.import` | | none | documented |
| M37 | `zaq-memory.*` | EXIT | `zaq.*` | | none | documented |
| M38 | `zaq.*` | MIXER | `zaq-mixer` | sequencer stopped | none | documented |
| M39 | `zaq-mixer` | MIXER | `zaq.*` | | none | inferred |
| M40 | `zaq.*` | INST SEL | `zaq-rec.note` | | none | documented |
| M41 | `zaq-rec.*` | TAP WRITE | next, wraps | NOTE, MONITOR, RECORD | none | documented; inferred (it wraps) |
| M42 | `zaq-rec.*` | INST SEL | `zaq.*` | | none | documented |
| M43 | `zaq.*` | ZAQ/CTRL | `ctrl.play` | | none | documented |
| M44 | `ctrl.play` | ZAQ/CTRL | `zaq.*` | | none | documented |
| M45 | `ctrl.play` | GLOBAL/EDIT+a control | `ctrl.edit` | | none | documented |
| M46 | `ctrl.play` | LEARN+a control | `ctrl.learn` | | none | documented |
| M47 | `ctrl.learn` | LEARN released | `ctrl.play` | | none | inferred |
| M48 | `ctrl.play` | GLOBAL/EDIT+STORE | `ctrl.settings` | | none | documented |
| M49 | `ctrl.play` | STORE | `ctrl.store` | | none | documented |
| M50 | `ctrl.edit`, `ctrl.settings`, `ctrl.store` | EXIT | `ctrl.play` | | none | documented |
| M51 | `ctrl.play` | SELECT+STORE | same | after a store: makes the stored preset permanent | none | documented |
| M52 | `ctrl.play` | < or > | same | loads the previous or next preset | none | documented |
| M53 | `ctrl.store` | SELECT+encoder 25 | `ctrl-memory.export` | | none | documented |
| M54 | `ctrl.store` | SELECT+encoder 50 | `ctrl-memory.erase` | | none | documented |
| M55 | `ctrl.store` | SELECT+encoder 33 | `ctrl-memory.import` | | none | documented |
| M56 | `ctrl-memory.*` | EXIT | `ctrl.play` | | none | documented |
| M57 | `zaq.*`, `ctrl.play` | ZAQ/CTRL held 3 s | `settings` | | none | documented |
| M58 | `settings` | ZAQ/CTRL | back | | none | documented |
| M59 | `settings` | WAVE GEN | same | then SELECT to OK and pressed: factory restore, over a minute, back to the settings | none | documented |
| M60 | `settings` | NOTE DELAY | `cv-calibration` | | none | documented |
| M61 | `cv-calibration` | ZAQ/CTRL | back | | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Choose which mode the unit starts in | `settings` | NOTE PITCH, SELECT to ZQR or CTRL, press SELECT | documented |
| T2 | Make DIN MIDI, USB and analog sync all work | `settings` | NOTE MUTE, SELECT to MIXED, press SELECT | documented |
| T3 | Follow an external clock | `zaq-global` | encoder 26: MIDI, USB or Sync (the choices depend on the operation mode) | documented |
| T4 | Set a track's MIDI channel and outputs | `zaq-global` | encoders 42, 44, 46, 48 (channel) and 41, 43, 45, 47 (outputs) for tracks 1–4 | documented |
| T5 | Make a track a drum track and set its notes | `zaq-global` | encoders 37–40 to Drum; then hold the track's T key and turn encoders 25–40 | documented |
| T6 | Store a pattern so it survives power-off | `zaq-store` | < > to the page, a slot key, EXIT, then SELECT+STORE | documented |
| T7 | Back up everything over SysEx | `zaq-memory.export` | encoder 29, with a SysEx recorder listening; for presets, `ctrl-memory.export`, encoder 31 | documented |
| T8 | Read the firmware version | `settings` | MIDI CTRL β | documented |
| T9 | Set the sync PPQN | `zaq-settings` | SYNC IN CLOCK or SYNC OUT CLOCK, then SELECT | documented |
| T10 | Switch patterns from another device | `zaq-global` | encoders 33 (channel, or off) and 34 (CC number) | documented |
| T11 | Recover from a failed custom firmware | `bootloader` | install the official firmware again | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `zaq-memory.erase` | resets the global settings or erases every pattern | documented |
| K2 | `ctrl-memory.erase` | erases every controller preset | documented |
| K3 | `zaq-memory.import`, `ctrl-memory.import` | incoming dumps overwrite the slots they came from | documented; inferred (overwrite) |
| K4 | M59 | factory restore: every setting back to factory values | documented |
| K5 | M27 | rewrites the notes into the scale; it cannot be undone | documented |
| K6 | `bootloader` | the application is not running; leaving it needs a firmware install or a power cycle | documented (D3); inferred (the power cycle) |

## Remote navigation

No. In CTRL mode the controls send what they are assigned, and the sequencer follows clock and switches patterns on a
chosen CC, but no documented message presses a key or changes a page, and nothing reports which page is showing. The
maker's Control Tribe app edits many functions over USB in a protocol that is not published
([midi-undocumented.md](https://wiki.jamtronix.com/bcr32/midi-undocumented/index.md), X1–X2).

## Open questions

| ID | Question |
|---|---|
| Q1 | Which ZAQ page the unit starts on, and whether TAP WRITE wraps from RECORD to NOTE |
| Q2 | How the mixer, the learn mode and the generator page are left (M13, M39, M47 are guesses) |
| Q3 | Which encoder opens erase: the manual gives it both as the 25th encoder and as control 50, but by its own numbering (encoders 25–56) the 25th is 49 |
| Q4 | Whether the sequencer keeps running while the panel is in CTRL mode |
| Q5 | Chains: range or list, longest chain, whether it is saved, whether it crosses pages |
| Q6 | Whether the mixer can be opened with the sequencer running (the manual says stopped) |
| Q7 | Where GATE OUT went when 1.0.5 put DRUM VEL on key 5 of the ZAQ settings |
| Q8 | What the display shows in the boot loader (the hold is encoders 41, 42, 49 and 50, printed 17, 18, 25 and 26: [boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#B3)) |
