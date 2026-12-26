# ISLA KordBot: menu map

The top-level pages of the KordBot+ firmware (manual build of 30 Sep 2026), the Setup rows and the sequencer's
views. The rows come from the manual; **the pages and moves were not checked one by one on a unit or traced in the firmware**,
apart from those tagged code or measured. Pages are complete
at the top level; the editing pages inside the sequencer (step editor, lane and track settings) are listed as single
states. F1–F4 jump to the four top-level areas from anywhere.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md); `python3 menumap.py route kordbot STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | USB plug | power (there is no switch) | none | documented |
| C2 | F1 | the play modes; again, the next play mode; from elsewhere, back to the last play mode; stops the sequencer | none | documented |
| C3 | F2 | the sequencer; in the sequencer, Song mode | none | documented |
| C4 | F3 | the track mixer; again, the drum mixer | none | documented |
| C5 | F4 | Setup | none | documented |
| C6 | E1 | turn: choose a row; push: use it (open, toggle, next value or edit) | none | documented |
| C7 | E2–E8 | change the values shown; held for about a second, choose what the encoder controls | the assigned CC is sent, not received | documented |
| C8 | Tick | confirm; start or stop the sequencer | none | documented |
| C9 | X | back, cancel; held with another key, clear | none | documented |
| C10 | SHIFT, ALT | modifiers (select; edit, store, open settings) | none | documented |
| C11 | < and > | octave down/up; previous/next in some pages; with ALT, the Octave page | none | documented |
| C12 | Keys, mod keys, mem pads, touch strip | play; in the sequencer, mod keys are patterns and steps, mem pads are tracks | notes from an external keyboard play the pads and keys (Ext. MIDI Control) | documented |
| C13 | Pinhole button (underneath) | held while plugging in USB: firmware update mode | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: USB power
    off --> dfu: pinhole held
    play --> sequencer: F2
    sequencer --> song: F2
    play --> mixer: F3
    mixer --> mixer_drum: F3
    play --> setup: F4
    setup --> play: F1
    sequencer --> play: F1
```

## States

### Play

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.diatonic` | `DIATONIC` | (home) | four rows each with its own key, octave and scale; Arp, Latch, Arp Settings, Copy, Move rows | documented |
| S2 | `play.key-mod` | `KEY+MOD` | F1 | a mod key picks a chord shape, a key picks the root | documented |
| S3 | `play.poly-keyboard` | `POLY KEYBOARD` | F1 x2 | plain notes for the arpeggiator | documented |
| S4 | `octave` | the Octave page | ALT+> | keys, mods and mem-pad octaves, transpose | documented |
| S5 | `touch-strip` | the Touch Strip page | ALT+touch strip | strip mode and strum settings | documented |

The unit opens in whatever page it was left on (documented); the paths assume Diatonic.

### Sequencer

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S6 | `sequencer.pattern-play` | E1 shows `P.PLAY` | F2 | patterns (mod keys), solo (M1–M6), mute (M7–M12) | documented |
| S7 | `sequencer.pattern-editor` | E1 shows `P.EDIT` | F2, SHIFT+mod key | steps, recording (SHIFT+Tick) | documented |
| S8 | `sequencer.pattern-settings` | the pattern's settings | F2, ALT+mod key | length, step size and the rest | documented |
| S9 | `sequencer.track-settings` | the track's settings | F2, ALT+M1 | type, channel, ports, program/bank/volume sent at start | documented |
| S10 | `song` | Song mode | F2, F2 | the event list (play a pattern 1–99 times, mute, solo, reset; end in Stop or Replay) | documented |

### Mixers

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S11 | `mixer.track` | the track mixer | F3 | track volume (strip, CC 7), solo, mute | documented |
| S12 | `mixer.drum` | the drum mixer | F3, F3 | per-pad level, mute, solo (needs a Drum track) | documented |

### Setup

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S13 | `setup.menu` | `SETUP` and its rows | F4 | nothing: the rows below | documented |
| S14 | `setup.midi` | MIDI Settings | F4, MIDI Settings | Base Octave, F1 Play Channel, Ext. MIDI Control, MIDI In, Clock In, MIDI Out, Clock Out | documented |
| S15 | `setup.metronome` | Metronome Settings | F4, Metronome Settings | channel, notes, velocity, pre-roll | documented |
| S16 | `setup.hardware` | Hardware | F4, Hardware | encoder acceleration and direction, pad sensitivity; **Hardware Test** and **Pad Test** rows | documented |
| S17 | `setup.appearance` | Appearance | F4, Appearance | theme, brightness, magnify values, LCD ghost | documented |
| S18 | `setup.foot` | Foot Control | F4, Foot Control | enable, footswitch CC and invert, expression CC | documented |
| S19 | `setup.midi-tools` | MIDI Tools: the files in `/midi` | F4, MIDI Tools | play a MIDI file, import its chords to pads | documented |
| S20 | `setup.sd-card` | SD Card, status at top right | F4, SD Card | file browser, mount, card info, format, USB mass storage | documented |
| S21 | `setup.about` | the firmware version and credits | F4, About | nothing | documented |
| S22 | `dfu` | a dark screen; a computer sees ST's DFU device | power-on: pinhole button | nothing: the browser updater writes the firmware | documented; measured 25 Dec 2026 |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | USB power | `play.diatonic` | opens where it was left; Diatonic assumed | none | documented |
| M2 | `off` | power-on: pinhole button | `dfu` | | none | documented |
| M3 | `play.diatonic` | F1 | `play.key-mod` | | none | documented |
| M4 | `play.key-mod` | F1 | `play.poly-keyboard` | | none | documented |
| M5 | `play.poly-keyboard` | F1 | `play.diatonic` | | none | documented |
| M6 | any | F1 | `play.*` | from any non-play page: back to the last play mode | none | documented |
| M7 | any | F2 | `sequencer.pattern-play` | from outside the sequencer | none | documented; inferred (that it opens in Pattern Play) |
| M8 | `sequencer.*` | F2 | `song` | | none | documented |
| M9 | `sequencer.pattern-play` | SHIFT+mod key | `sequencer.pattern-editor` | | none | documented |
| M10 | `sequencer.pattern-play` | ALT+mod key | `sequencer.pattern-settings` | | none | documented |
| M11 | `sequencer.pattern-play` | ALT+M1 | `sequencer.track-settings` | M1–M6 choose the track | none | documented |
| M12 | `sequencer.pattern-settings`, `sequencer.track-settings`, `sequencer.pattern-editor` | X | `sequencer.pattern-play` | | none | inferred |
| M13 | any | F3 | `mixer.track` | from outside the mixers | none | documented |
| M14 | `mixer.track` | F3 | `mixer.drum` | needs a Drum track | none | documented |
| M15 | any | F4 | `setup.menu` | | none | documented |
| M16 | `setup.menu` | MIDI Settings | `setup.midi` | turn E1 to the row, push E1 | none | documented |
| M17 | `setup.menu` | Metronome Settings | `setup.metronome` | turn E1 to the row, push E1 | none | documented |
| M18 | `setup.menu` | Hardware | `setup.hardware` | turn E1 to the row, push E1 | none | documented |
| M19 | `setup.menu` | Appearance | `setup.appearance` | turn E1 to the row, push E1 | none | documented |
| M20 | `setup.menu` | Foot Control | `setup.foot` | turn E1 to the row, push E1 | none | documented |
| M21 | `setup.menu` | MIDI Tools | `setup.midi-tools` | turn E1 to the row, push E1 | none | documented |
| M22 | `setup.menu` | SD Card | `setup.sd-card` | turn E1 to the row, push E1 | none | documented |
| M23 | `setup.menu` | About | `setup.about` | turn E1 to the row, push E1 | none | documented |
| M24 | `setup.*` | X | `setup.menu` | from a Setup page | none | documented (X goes back) |
| M25 | `setup.menu` | Reboot | `play.*` | turn E1 to the row, push E1, then Tick; saves first, then restarts | none | documented |
| M26 | `play.*` | ALT+> | `octave` | | none | documented |
| M27 | `play.*` | ALT+touch strip | `touch-strip` | | none | documented |
| M28 | `octave`, `touch-strip` | X | `play.*` | | none | documented |
| M29 | any | Tick | same | starts or stops the sequencer | Start/Stop is sent out, not documented as received | documented |
| M30 | any | SysEx on USB | `dfu` | only a power cycle leaves it; nothing is saved first | `F0 7D 42 4F F7` | code; measured 25 Dec 2026 |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | See the firmware version | `setup.about` | | documented |
| T2 | Set the play channel | `setup.midi` | F1 Play Channel | documented |
| T3 | Follow an external clock | `setup.midi` | MIDI Clock In: DIN or USB | documented |
| T4 | Copy files to or from a computer | `setup.sd-card` | USB Mass Storage; eject, or X | documented |
| T5 | Update the firmware | `dfu` | run the maker's web updater | documented |
| T6 | Run the hardware tests | `setup.hardware` | Hardware Test or Pad Test | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `setup.sd-card` | Format Card deletes everything on the card (asks first) | documented |
| K2 | `sequencer.pattern-play` | X+mod key clears a pattern, X+M1–M6 a track (asks first for the pattern) | documented |
| K3 | `dfu` | the updater overwrites the whole flash from `0x08000000` | code (the updater) |
| K4 | M25 | Reboot (asks first) | documented |

Prompts that delete data flash only X, and their default row is Cancel (documented).

## Remote navigation

No. Notes from an external keyboard play the pads and keys, and pitch bend, CCs and aftertouch are passed on, but
no message in the maker's firmware changes page, presses F1–F4 or reads the screen, and the unit reports nothing about
its state (code). The one hidden message resets it into update mode (M30). Without MIDI, a
[script on the SD card](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md#the-script-runner) can press keys and save pictures of the screen.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the Hardware Test and Pad Test pages show, and how they are left |
| Q2 | Which view the sequencer opens in, and where X goes from its settings pages |
| Q4 | Whether any hidden page exists: the menus have not been traced in the firmware |
