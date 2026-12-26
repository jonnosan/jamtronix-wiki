# AVE-100: menu map

The AVE-100 has no screen: its states show on the lights of the seven key buttons, the Recorder and Anti-Feedback
buttons and the two pads. Most of the panel is switches and knobs that set a value without changing what you see.
This map covers firmware V1.2.0 and is complete as far as the manual and the code go; **only update mode and the pads' power-on
combination have been watched on a unit**. Rows tagged `code` are read from the firmware.

The format is explained in [the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

Nothing on the panel can be worked remotely: USB carries audio only.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | C, D, E, F, G, A, B | key buttons: the key's root. In KeyLearn, any of them starts a detection. Their lights show the key: orange major, blue minor, two neighbours lit for a sharp or flat | none | documented |
| C2 | Key switch | three positions: MAJOR, KEYLEARN, MINOR | none | documented |
| C3 | Sharp/flat switch | three positions: sharp, natural, flat | none | documented |
| C4 | Scale switch | NATURAL (correct to the key's 7 notes) or CHROMATIC (to the nearest semitone) | none | documented |
| C5 | Doubling switch | the harmony interval: +3rd, unison, +6th | none | documented |
| C6 | Vocal Erase switch | on: AUX's left minus right, which removes a centred vocal from a backing track | none | documented; code |
| C7 | PITCH pad | pitch correction and harmony on or off (latching, or momentary if so set at power-on) | none | documented |
| C8 | EFFECTS pad | delay and reverb on or off, as C7 | none | documented |
| C9 | Anti-Feedback | feedback suppression: each press steps through three strengths, shown by the button's colour, and off | none | documented |
| C10 | Recorder | the looper: record, play, overdub; two quick presses stop; a long press clears | none | documented |
| C11 | Gain knob | mic preamp gain (XLR only); the ring shows the level, red when clipping | none | documented |
| C12 | Auto-Tune knob and the other effect knobs | how strongly each effect works; no effect on the state | none | documented |
| C13 | 48 V switch | phantom power for the XLR input | none | documented |
| C14 | Power switch (back) | on and off | none | measured 24 Dec 2026 |

## Overview

```mermaid
stateDiagram-v2
    off --> normal: power on
    off --> test_mode: power on, C and B held
    off --> update_mode: power on, Anti-Feedback and Recorder held
    normal --> keylearn_waiting: Key switch to KEYLEARN
    keylearn_waiting --> keylearn_analysing: a key button
    keylearn_analysing --> keylearn_result: done
    keylearn_result --> normal: Key switch to MAJOR or MINOR
    normal --> recorder_recording: Recorder
    recorder_recording --> recorder_playing: Recorder
    recorder_playing --> recorder_overdubbing: Recorder
    recorder_overdubbing --> recorder_playing: Recorder
    recorder_playing --> recorder_stopped: Recorder twice
```

The looper runs alongside the key states: the two groups don't affect each other.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `off` | nothing | unknown | | documented |
| S2 | `normal` | the key buttons show the chosen key: orange major, blue minor | (home) | every switch and knob; the key root with C1 | documented |
| S3 | `keylearn.waiting` | the key buttons flash | Key=KEYLEARN | | documented |
| S4 | `keylearn.analysing` | the key buttons light up one by one as it listens | Key=KEYLEARN, C | | documented; code |
| S5 | `keylearn.result` | one button (or two, for a sharp or flat) lit steadily, orange major or blue minor: the key it found, now in use | Key=KEYLEARN, C, wait | | documented; code |
| S6 | `recorder.recording` | Recorder red | Recorder | | documented |
| S7 | `recorder.playing` | not described | Recorder, Recorder | | documented |
| S8 | `recorder.overdubbing` | not described | Recorder, Recorder, Recorder | | documented |
| S9 | `recorder.stopped` | Recorder flashes blue | Recorder, Recorder, Recorder x2 | | documented |
| S10 | `test-mode` | all 28 LEDs in one colour; audio passes through unprocessed | power-on: C+B | the LED colour and brightness; **the pads' calibration is saved** | code |
| S11 | `update-mode` | Anti-Feedback and Recorder flashing red; a USB HID device for the updater | power-on: Anti-Feedback+Recorder | | documented; measured 24 Dec 2026 |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `normal` | | none | documented |
| M2 | `off` | power-on: C+B | `test-mode` | both held during the first 500 ms | none | code |
| M3 | `off` | power-on: Anti-Feedback+Recorder | `update-mode` | | none | documented |
| M4 | `off` | power-on: PITCH | `normal` | toggles both pads between latching and momentary; the EFFECTS pad works too | none | documented; code |
| M5 | `normal` | Key=KEYLEARN | `keylearn.waiting` | | none | documented |
| M6 | `keylearn.waiting` | C | `keylearn.analysing` | any key button; play audio into AUX or the mic | none | documented |
| M7 | `keylearn.analysing` | wait | `keylearn.result` | when the detection ends | none | documented; code |
| M8 | `keylearn.result` | C | `keylearn.analysing` | any key button starts a new detection | none | inferred |
| M9 | `keylearn.*` | Key=MAJOR | `normal` | the key buttons choose the key again | none | documented |
| M10 | `keylearn.*` | Key=MINOR | `normal` | | none | documented |
| M11 | `normal` | Recorder | `recorder.recording` | | none | documented |
| M12 | `recorder.recording` | Recorder | `recorder.playing` | | none | documented |
| M13 | `recorder.playing` | Recorder | `recorder.overdubbing` | | none | documented |
| M14 | `recorder.overdubbing` | Recorder | `recorder.playing` | | none | inferred |
| M15 | `recorder.playing` | Recorder x2 | `recorder.stopped` | two quick presses | none | documented |
| M16 | `recorder.*` | hold Recorder | `normal` | clears the recording | none | documented |
| M17 | `test-mode` | power off | `off` | the only way out | none | code |
| M18 | `normal` | Anti-Feedback | `same` | next strength, then off | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Correct to a key | `normal` | Scale=NATURAL, Key=MAJOR or MINOR, the sharp/flat switch, press the root; turn up Auto-Tune | documented |
| T2 | Correct to the nearest semitone | `normal` | Scale=CHROMATIC; the key doesn't matter | documented; code |
| T3 | Find a song's key | `keylearn.waiting` | play the song into AUX, press a key button, wait for the steady light | documented |
| T4 | Remove the vocal from a backing track | `normal` | backing track into AUX, Vocal Erase on | documented |
| T5 | Make the pads momentary | `off` | hold a pad while switching on; again to go back | documented |
| T6 | Install firmware | `update-mode` | run Audota's updater on a computer | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `test-mode` | **rewrites the pads' calibration** about 2 s after the highest pad reading it has seen; untouched pads save a resting value, which could leave the pads too sensitive. Press both pads firmly in it, then wait over 2 s | code; inferred (the effect of a resting value) |
| H2 | M16 | clears the looper with no undo; it is lost at power-off anyway | documented |
| H3 | `update-mode` | replaces the application; what an interrupted update leaves is not known | inferred |

## Remote navigation

No: there is no MIDI, and the USB link carries only audio (and, in `update-mode`, the updater's protocol). A script
can neither press a control nor read a light.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the lights show while the looper plays and overdubs |
| Q2 | Whether a key button in `keylearn.result` starts a new detection (M8) |
| Q3 | Apart from update mode and the latching pads, nothing here has been watched on a unit |
