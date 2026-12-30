# MFB Tanzbär 2: menu map

The unit has an LCD that names the page and two or more values, set with the DATA1 and DATA2 encoders and the DATA3
and DATA4 keys. It is in Manual-Trigger mode (the MAN TRG/RECORD light green) or Record mode (red). Second functions
are the PATTERN SHIFT key (written SHIFT below) with one of the 16 white keys; the display names the function, and
INSTRUMENT/SEL confirms and closes it. Pattern numbers are typed on the ten black keys, marked 0–9. This map is for
OS 1.03, from the two editions of the operating manual ([EN](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf),
[DE](https://cdn.korn.eu/documents/product/265803_m.pdf), Dec 2018); screen texts other than the few the manual names
are not known. Nothing was watched on a unit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MAN TRG/RECORD | switches Manual-Trigger and Record mode; held with an instrument key, Record mode on that track | none | documented |
| C2 | KNOB RECORD | records knob movements for a pattern loop (Step Mode, Record mode) | none | documented |
| C3 | ACCENT | steps through four accent levels (light off, green, red, both) | none | documented |
| C4 | ROLL/FLAM | held with a white key: the flam (or roll) setting | none | documented |
| C5 | LFO | turns on a track's LFO; with SHIFT, Mute LFO | none | documented |
| C6 | MUTE | mute mode: instrument keys mute tracks | none | documented |
| C7 | CHAIN (GLIDE) | with a black key, programs a chain; with SHIFT, glide for the synth | none | documented |
| C8 | White keys 1–16 | instruments (SYNTH, KICK 1, KICK 2, MIDI 1, TOM 1–3, MIDI 2, VOICE 1–3, CLAP, RIMSHOT, RIDE, CRASH 1, CRASH 2), steps, notes; with SHIFT the function printed below (SHUFFLE, LAST STEP, SCALE, COPY, PASTE, STORE, CLEAR, DUMP, MAN/STEP, REAL REC, MIDI LEARN, MIDI CLOCK, MIDI NOTES, MIDI CC, MIDI THRU, MISC) | notes play the instruments | documented |
| C9 | Black keys 0–9 | pattern and chain numbers; the alternate instruments (SN 1, SN 2, CO 1–3, CLHH, OHH, PERC 1–3); sharps when the keys play notes | notes | documented |
| C10 | PATTERN SHIFT | held with black keys: pattern selection; with a white key: its second function | none | documented |
| C11 | INSTRUMENT/SEL | selects an instrument while running; confirms a function; held with a step, edits it | none | documented |
| C12 | SAMPLE | held with a white key: picks one of 16 samples for a sample instrument | none | documented |
| C13 | BAR A, B, C, D | the bar to edit; two held together set the order they play in | none | documented |
| C14 | PLAY | starts and stops; its light red for the internal clock, green for an external one | MIDI start, stop | documented |
| C15 | TEMPO | held with DATA1: the tempo in BPM | none | documented |
| C16 | DATA1, DATA2 | encoders: the two values on the display; pressed at power-on, the update loader by the German edition | none | documented |
| C17 | DATA3, DATA4 | keys: further parameters (an LFO's wave and target, octave, on/off choices); held at power-on, the update loader by the English edition | none | documented |
| C18 | Sound knobs | the analogue and sample sections' parameters | CCs (the chart) | documented |
| C19 | Level faders | a fader per voice group and MASTER | none | documented |
| C20 | Display | the page and its values | none | documented |
| C21 | Power, USB, MIDI and audio sockets | the rear panel | — | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> trig: power-on
    off --> loader: power-on, DATA3+DATA4 (EN) or DATA1+DATA2 (DE)
    trig --> rec: MAN TRG/RECORD+KICK 1
    rec --> trig: MAN TRG/RECORD
    trig --> pattern: PATTERN SHIFT+0
    trig --> shift: SHIFT+white key
    trig --> misc: SHIFT+CRASH 2
    trig --> mute: MUTE
    trig --> chain: CHAIN+0
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `trig` | MAN TRG/RECORD green; white keys play the instruments | (home) | the instrument's two values on DATA1 and DATA2 | documented; home inferred |
| S2 | `rec` | MAN TRG/RECORD red; the instrument and two values on the display; new steps flash red | MAN TRG/RECORD+KICK 1 | steps, accents, flams, samples, per-step values (Step Mode) | documented |
| S3 | `pattern` | LOAD PATTERN | PATTERN SHIFT+0 | the pattern, two digits on the black keys, or DATA1; empty ones can't be chosen | documented |
| S4 | `chain` | No. and Pattern | CHAIN+0 | a chain of patterns | documented |
| S5 | `mute` | MUTE light red | MUTE | mutes, by instrument key | documented |
| S6 | `mutelfo` | the LFO light green | SHIFT+LFO | LFO mutes, by instrument key | documented |
| S7 | `shift.shuffle` | the function's name | SHIFT+SYNTH | shuffle, on white keys 1–16 | documented |
| S8 | `shift.laststep` | | SHIFT+KICK 1 | steps per bar (all tracks in Manual-Trigger, per track in Record mode) | documented |
| S9 | `shift.scale` | | SHIFT+KICK 2 | 32nds, 16th triplets, 16ths, 8th triplets, 8ths (keys 1–5) | documented |
| S10 | `shift.copy` | which bar to copy | SHIFT+MIDI 1 | the bar (A–D) | documented |
| S11 | `shift.paste` | | SHIFT+TOM 1 | the bar to paste to | documented |
| S12 | `shift.store` | | SHIFT+TOM 2 | the location, on the black keys | documented |
| S13 | `shift.clear` | | SHIFT+TOM 3 | the bar to clear | documented |
| S14 | `shift.dump` | | SHIFT+MIDI 2 | USB or MIDI, on DATA3 | documented |
| S15 | `shift.manstep` | | SHIFT+VOICE 1 | Manual or Step Mode, on DATA3 | documented |
| S16 | `shift.realrec` | Real Time Note | SHIFT+VOICE 2 | Yes or No, on DATA3 | documented |
| S17 | `shift.learn` | | SHIFT+VOICE 3 | a note and channel per instrument, from incoming notes; leaves by itself when all are learned | documented |
| S18 | `shift.clock` | | SHIFT+CLAP | clock send and receive | documented |
| S19 | `shift.notes` | | SHIFT+RIMSHOT | note send, on DATA3 | documented |
| S20 | `shift.cc` | | SHIFT+RIDE | CC send (DATA3) and receive (DATA4) | documented |
| S21 | `shift.thru` | | SHIFT+CRASH 1 | MIDI Thru | documented |
| S22 | `misc.menu` | | SHIFT+CRASH 2 | | documented |
| S23 | `misc.contrast` | | SHIFT+CRASH 2, SYNTH | LCD contrast, on DATA1 | documented |
| S24 | `misc.track1` | | SHIFT+CRASH 2, KICK 1 | MIDI track 1's two CC numbers (DATA1, DATA2) and channel (DATA3) | documented |
| S25 | `misc.track2` | | SHIFT+CRASH 2, KICK 2 | the same for MIDI track 2 | documented |
| S26 | `loader` | the display says the unit can be updated; then the step lights fill red; then done | power-on: DATA3+DATA4 | | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `trig` | | none | inferred |
| M2 | `off` | power-on: DATA3+DATA4 | `loader` | by the English edition | none | documented |
| M3 | `off` | power-on: DATA1+DATA2 | `loader` | by the German edition: the encoders pressed | none | documented |
| M4 | `trig` | MAN TRG/RECORD+KICK 1 | `rec` | any instrument key picks its track | none | documented |
| M5 | `rec` | MAN TRG/RECORD | `trig` | | none | documented |
| M6 | `trig`, `rec` | PATTERN SHIFT+0 | `pattern` | the first digit; the second follows | none | documented |
| M7 | `pattern` | 1 | `trig` | the second digit loads the pattern | none | documented; end state inferred |
| M8 | `trig`, `rec` | CHAIN+0 | `chain` | | none | documented |
| M9 | `chain` | INSTRUMENT/SEL | back | confirms | none | documented |
| M10 | `trig`, `rec` | MUTE | `mute` | | none | documented |
| M11 | `mute` | MUTE | back | | none | inferred |
| M12 | `trig`, `rec` | SHIFT+LFO | `mutelfo` | | none | documented |
| M13 | `mutelfo` | LFO | back | | none | inferred |
| M14 | `trig`, `rec` | SHIFT+SYNTH | `shift.shuffle` | | none | documented |
| M15 | `trig`, `rec` | SHIFT+KICK 1 | `shift.laststep` | | none | documented |
| M16 | `trig`, `rec` | SHIFT+KICK 2 | `shift.scale` | | none | documented |
| M17 | `trig`, `rec` | SHIFT+MIDI 1 | `shift.copy` | | none | documented |
| M18 | `trig`, `rec` | SHIFT+TOM 1 | `shift.paste` | | none | documented |
| M19 | `trig`, `rec` | SHIFT+TOM 2 | `shift.store` | | none | documented |
| M20 | `trig`, `rec` | SHIFT+TOM 3 | `shift.clear` | | none | documented |
| M21 | `trig`, `rec` | SHIFT+MIDI 2 | `shift.dump` | | none | documented |
| M22 | `trig`, `rec` | SHIFT+VOICE 1 | `shift.manstep` | | none | documented |
| M23 | `trig`, `rec` | SHIFT+VOICE 2 | `shift.realrec` | | none | documented |
| M24 | `trig`, `rec` | SHIFT+VOICE 3 | `shift.learn` | | none | documented |
| M25 | `trig`, `rec` | SHIFT+CLAP | `shift.clock` | | none | documented |
| M26 | `trig`, `rec` | SHIFT+RIMSHOT | `shift.notes` | | none | documented |
| M27 | `trig`, `rec` | SHIFT+RIDE | `shift.cc` | | none | documented |
| M28 | `trig`, `rec` | SHIFT+CRASH 1 | `shift.thru` | | none | documented |
| M29 | `trig`, `rec` | SHIFT+CRASH 2 | `misc.menu` | | none | documented |
| M30 | `misc.menu` | SYNTH | `misc.contrast` | key 1 | none | documented |
| M31 | `misc.menu` | KICK 1 | `misc.track1` | key 2 | none | documented |
| M32 | `misc.menu` | KICK 2 | `misc.track2` | key 3 | none | documented |
| M33 | `shift.*`, `misc.*` | INSTRUMENT/SEL | back | confirms and closes | none | documented |
| M34 | `shift.clock`, `shift.notes` | SHIFT+INSTRUMENT/SEL | back | confirms for this session only | none | documented |
| M35 | `shift.dump` | INSTRUMENT/SEL | same | starts the dump | none | documented |
| M36 | `shift.learn` | wait | `trig` | after a note for every instrument | notes | documented; end state inferred |
| M37 | `loader` | wait | `loader` | the Bootloader tool sends the `.syx`; the display then says done | the OS `.syx` | documented |
| M38 | `loader` | power-off | `off` | after done; the new version shows at the next start | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Back up patterns | `shift.dump` | DATA3 to USB or MIDI, INSTRUMENT/SEL; record it on the computer | documented |
| T2 | Load a sample | `trig` | MFB's Sample Transfer tool (or [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app)) over MIDI In or USB | documented; the app reported |
| T3 | Update the OS | `loader` | MFB's Bootloader tool, a DIN MIDI interface, the `.syx` | documented |
| T4 | Keep MIDI clock out of a chain | `shift.clock` | send off | documented |
| T5 | Store a pattern | `shift.store` | type the location on the black keys, INSTRUMENT/SEL | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `loader` | the OS is rewritten; one owner was left stuck in the loader after using a generic SysEx tool ([Gearspace](https://gearspace.com/threads/tanzbar-2.1214164/page-14)) | documented; the report reported |
| K2 | `shift.store` | overwrites the chosen location | documented |
| K3 | `shift.clear` | clears the chosen bar | documented |
| K4 | a sample transfer | replaces a sample slot; a full sample memory is not signalled | documented |

## Remote navigation

No. MIDI notes play the instruments and record them in real time, CCs move the knobs' parameters, and clock, start
and stop run the sequencer; nothing presses a key or reads the display.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which power-on pair opens the loader (M2, M3) |
| Q2 | The display's texts on most pages; only LOAD PATTERN, Real Time Note and the update's messages are named |
| Q3 | How mute and Mute LFO modes are left (moves tagged inferred), and the state after power-on |
| Q4 | Whether the loader can be left without an update |
