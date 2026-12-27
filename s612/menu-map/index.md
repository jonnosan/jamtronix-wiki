# Akai S612: menu map

The S612's modes, from the owner's manual ([Internet Archive](https://archive.org/details/synthmanual-akai-S612ownersmanual)),
for either firmware version. There is no screen: one digit (MIDI CH) and the buttons' LEDs show the state.
Complete at the level of modes; **nothing was watched on a unit** (there is no screen, so the firmware read adds no menu text).

## Panel

Buttons and LEDs (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) for the list);
knobs and sliders read by a converter.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | NEW, OVERDUB | sample afresh, or onto the sample in memory | none | documented |
| C2 | REC TRIGGER | start sampling at once, without waiting for sound | the ext trigger socket | documented |
| C3 | ONE SHOT, LOOPING, ALTERNATING | replay mode | none | documented |
| C4 | MANUAL SPLICE | loop points from the START and END sliders instead of the automatic splice | none | documented |
| C5 | KEY TRANSPOSE | the next key played becomes the sample's own pitch; pressed twice, cancels | none | documented |
| C6 | MONO/POLY, CHANNEL DOWN, CHANNEL UP | MIDI mode and channel 1–9, or 0 for omni | mode messages | documented |
| C7 | SAVE, VERIFY, LOAD | the MD280 or cassette | none | documented |
| C8 | TUNE, START, END, LFO SPEED, DEPTH, DELAY, FILTER, DECAY | sound and edit points, read continuously | none on stock units; MIDI controllers with the [Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info) | documented; the board reported |
| C9 | MONITOR, REC LEVEL, OUTPUT | levels | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    play --> sampling: NEW or OVERDUB
    sampling --> play: when full
    play --> save: SAVE
    save --> play: after the save, or a few seconds
    play --> verify: VERIFY
    verify --> play: G or E shown
    play --> load: LOAD
    load --> play: when loaded
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the channel digit, the replay-mode LED | (home) | replay mode, splice, transpose, MIDI channel and mode, all knobs | documented |
| S2 | `sampling.new` | NEW LED; it goes out when the sample is full | NEW | nothing: the key played before sets the rate | documented |
| S3 | `sampling.overdub` | OVERDUB LED | OVERDUB | nothing: the new sound is mixed in | documented |
| S4 | `save.confirm` | `d` blinking on the digit | SAVE | SAVE again within a few seconds to save | documented |
| S5 | `save.running` | `d` lit, SAVE LED on | SAVE, SAVE | nothing | documented |
| S6 | `verify` | `d`, then `G` (good) or `E` (error) blinking | VERIFY | nothing | documented |
| S7 | `load` | `d`, LOAD LED; `E` if it fails | LOAD | nothing | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play` | | none | documented |
| M2 | `play` | NEW | `sampling.new` | | none | documented |
| M3 | `play` | OVERDUB | `sampling.overdub` | | none | documented |
| M4 | `sampling.*` | wait | `play` | the memory is full | none | documented |
| M5 | `play` | SAVE | `save.confirm` | | none | documented |
| M6 | `save.confirm` | SAVE | `save.running` | within a few seconds | none | documented |
| M7 | `save.confirm` | wait | `play` | a few seconds: cancelled | none | documented |
| M8 | `save.running` | wait | `play` | about 8 s with the MD280 | none | documented |
| M9 | `play` | VERIFY | `verify` | | none | documented |
| M10 | `verify` | wait | `play` | after `G` or `E` | none | documented |
| M11 | `play` | LOAD | `load` | | none | documented |
| M12 | `load` | wait | `play` | about 8 s with the MD280 | none | documented |
| M13 | `play` | CHANNEL DOWN, CHANNEL UP, MONO/POLY | same | channel or mode | mode messages | documented |
| M14 | `play` | KEY TRANSPOSE, then a key | same | the transposition | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Sample at 32 kHz | `play` | play C5 on the keyboard, then NEW | documented |
| T2 | Save and check | `save.confirm` | SAVE, then VERIFY | documented |
| T3 | Listen on one channel only | `play` | CHANNEL UP to the channel | documented |
| T4 | Loop by hand | `play` | LOOPING, MANUAL SPLICE, set START and END | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `sampling.new` | replaces the sample in memory | documented |
| K2 | `sampling.overdub` | mixes into the sample; it can't be undone | documented |
| K3 | `load` | replaces the sample in memory | documented |
| K4 | connecting or removing the MD280 with the power on | the sample can be lost | documented |

## Remote navigation

No. MIDI changes only the mode; nothing reads the state back. With the Front Panel Animator, MIDI moves the edit
controls, not the modes (reported: [Soundgas](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a SysEx message starts a load, save or sample transfer |
| Q2 | How REC TRIGGER and the audio level start a recording, step by step |
