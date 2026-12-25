# Linn LM-1: menu map

The panel's modes, from the instruction manual; no unit was watched and no code read. Complete at the level of modes. The panel has a two-digit
pattern display, a two-digit link display and single lights, so a state is told by which are lit.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | 18 drum buttons | play a drum; the upper row is the softer level | none | documented |
| C2 | 0–9 | two digits choose a pattern | none | documented |
| C3 | PLAY/STOP | start and stop; also ends any tape job or blinking error | the Remote Play/Stop socket | documented |
| C4 | RECORD, ERASE, COPY, LENGTH | held or pressed with another button; see Moves | none | documented |
| C5 | AUTO-CORRECT, ADJUST SHUFFLE | with RECORD held, step through the settings | none | documented |
| C6 | CHAIN ON-OFF, CHAIN #, ←, →, INSERT, DELETE, LAST ENTRY | build a chain | none | documented |
| C7 | STORE, VERIFY, LOAD | tape | none | documented |
| C8 | DISPLAY, TEMPO | show, set the tempo | none | documented |
| C9 | Faders, pan switches, VOLUME; pitch knobs on the back | the mix, each drum's pitch | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern_stopped: power
    pattern_stopped --> pattern_playing: PLAY/STOP
    pattern_playing --> pattern_stopped: PLAY/STOP
    pattern_stopped --> pattern_recording: RECORD+PLAY/STOP
    pattern_recording --> pattern_stopped: PLAY/STOP
    pattern_stopped --> chain_stopped: CHAIN ON-OFF
    chain_stopped --> pattern_stopped: CHAIN ON-OFF
    chain_stopped --> chain_playing: PLAY/STOP
    chain_playing --> chain_stopped: PLAY/STOP
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern.stopped` | the pattern number; link display dark | (home) | pattern, copy, erase; tempo with DISPLAY | documented |
| S2 | `pattern.playing` | PLAY/STOP light | PLAY/STOP | the next pattern | documented |
| S3 | `pattern.recording` | PLAY/STOP blinks on the downbeat; clicks | RECORD+PLAY/STOP | drums; ERASE with a drum rubs it out | documented |
| S4 | `pattern.length` | PLAY/STOP light blinks steadily | RECORD+LENGTH | the pattern's length | documented |
| S5 | `chain.stopped` | the link display is lit | CHAIN ON-OFF | the links | documented |
| S6 | `chain.playing` | link display lit, PLAY/STOP light | CHAIN ON-OFF, PLAY/STOP | nothing | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `pattern.stopped` | | none | documented |
| M2 | `pattern.stopped` | PLAY/STOP | `pattern.playing` | | Remote Play/Stop | documented |
| M3 | `pattern.playing` | PLAY/STOP | `pattern.stopped` | | Remote Play/Stop | documented |
| M4 | `pattern.stopped` | RECORD+PLAY/STOP | `pattern.recording` | | none | documented |
| M5 | `pattern.recording` | PLAY/STOP | `pattern.stopped` | | Remote Play/Stop | documented |
| M6 | `pattern.stopped` | RECORD+LENGTH | `pattern.length` | | none | documented |
| M7 | `pattern.length` | PLAY/STOP | `pattern.stopped` | the time since LENGTH becomes the length | Remote Play/Stop | documented |
| M8 | `pattern.stopped` | CHAIN ON-OFF | `chain.stopped` | | none | documented |
| M9 | `chain.stopped` | CHAIN ON-OFF | `pattern.stopped` | | none | documented |
| M10 | `chain.stopped` | PLAY/STOP | `chain.playing` | | Remote Play/Stop | documented |
| M11 | `chain.playing` | PLAY/STOP | `chain.stopped` | | Remote Play/Stop | documented |
| M12 | `pattern.playing` | CHAIN ON-OFF | `chain.playing` | goes on from the selected link | none | documented |
| M13 | `pattern.stopped` | ERASE+LOAD | same | erases all 100 patterns | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Copy a pattern | `pattern.stopped` | hold COPY, type the target's two digits | documented |
| T2 | Double a pattern's length | `pattern.stopped` | COPY+LENGTH | documented |
| T3 | See the free memory | `pattern.stopped` | hold RECORD: per cent, in the link display | documented |
| T4 | Store everything on tape | `chain.stopped` | RECORD+STORE | documented |
| T5 | Test the memory | `chain.stopped` | RECORD+LAST ENTRY | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M13 | every pattern is erased; no question is asked | documented |
| K2 | `pattern.stopped`, ERASE and two digits | that pattern is erased | documented |
| K3 | LOAD with an "everything" tape | replaces all patterns and chains | documented |

## Remote navigation

No. The only remote control is the Play/Stop socket, and nothing can be read back.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the versions' panels differ in more than the volume knob's place and lights |
