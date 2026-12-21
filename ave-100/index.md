# AVE-100

A desktop vocal processor: pitch correction, harmony, delay and reverb, a looper, Vocal Erase and a key detector.
Sold by Shenzhen Audota Technology; the firmware is built by Mooer and shares its container and updater with Mooer's
guitar pedals.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Audota (Shenzhen Audota Technology Co., Ltd.); firmware by Mooer Audio |
| I2 | Model(s) covered | AVE-100 |
| I3 | Firmware studied | V1.2.0, from Audota's updater V1.2.0 for macOS (`AVE_100.mr`); addresses in this folder are for V1.2.0 |
| I4 | Units examined | none: everything here is read from the firmware and the updater, some of it run in an emulator |
| I5 | Findings as of | 22 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: the unit has no MIDI | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | none; no hidden control channel over USB either | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU family, memory map, audio path, pitch-correction chain (code) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | update file format, update protocol, a hidden power-on test mode | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | settings slots located, not decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete from the manual and the code; no script can navigate it | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| H1 | **A hidden test mode**: hold the C and B key buttons while powering on. All LEDs light in one colour, audio passes straight through, and it **rewrites the two pads' calibration** in flash. Details in [boot-and-firmware.md](boot-and-firmware.md) | code |
| H2 | **No remote control of any kind** in normal running: USB is a class-compliant audio device only (44.1 kHz, 24-bit, stereo each way), with no MIDI, no HID and no vendor requests | code |
| H3 | **Nine scales are in the firmware**, the major and minor reachable from the panel and seven more (harmonic and melodic minor, and the dorian, phrygian, lydian, mixolydian and locrian modes) that no code path selects | code |
| H4 | **The correction is limited to about ±1.15 semitones** from the sung pitch, whatever the knob: a note further from the target is moved only that far | code; run in an emulator |
| H5 | **USB playback is mixed into both outputs and the headphones, and KeyLearn hears it**, but it is left out of the USB recording; AUX is in all of them | code |
| H6 | **No checksum or signature** on the update image in the file, the updater or the application; the boot loader that receives it is not in the file and is unread | code |
| H7 | The pitch detector updates every 21.8 ms from a 43.5 ms window and reads 73.5 to 919 Hz; above about 840 Hz it misreads | code; run in an emulator |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# AVE-100: documented MIDI implementation

## Sources

The user manual (English, V1.0.0) and the quick guide (Chinese/English, V1.0.0); details in [sources.md](sources.md).

## Conventions

None: the documents describe no MIDI, and the unit has no MIDI sockets.

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | none | the documents mention no MIDI, Bluetooth or editor app | manual, quick guide, Audota's product page | documented |

## Where the unit differs from the documents

| ID | Point | Tag |
|---|---|---|
| X1 | Its USB port is a class-compliant audio interface in normal running, not just the "OTG recording" link the manual describes: the computer or phone also plays into it (see [hardware.md](hardware.md)) | code |
| X2 | The manual's KeyLearn listens to "AUX IN or the mic"; the code feeds it the mic, AUX and USB playback together, left side | code |


# AVE-100: undocumented MIDI

## Summary

There is no MIDI, and **no hidden control channel**: in normal running the only link to a computer is USB audio.
The firmware's USB device code accepts the standard and audio-class requests and nothing else. Mooer's own guitar
pedals on the same platform add a HID control interface (described by
[maarthome/mooer-ge100pro](https://github.com/maarthome/mooer-ge100pro)); the AVE-100's firmware has none.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB audio, host to unit | 44.1 kHz, 24-bit, stereo, into a speaker terminal; mixed into the outputs (see [hardware.md](hardware.md)) | code |
| U2 | USB audio, unit to host | 44.1 kHz, 24-bit, stereo, from a microphone terminal: processed voice plus AUX | code |
| U3 | USB audio-class feature units | mute and volume, each way | code |
| U4 | Vendor requests | none: the USB device callback (0x12528) has no vendor-request case | code |

## How it was found

The USB descriptors were read from the initialised data in the image (device "Mooer" / "AVE-100", VID 0x0483,
PID 0x0001), and the USB device callback and audio path from the code. The update mode is a different USB device,
run by the boot loader: see [boot-and-firmware.md](boot-and-firmware.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | How the unit enumerates on a real computer, in normal running and in update mode |


# AVE-100: hardware

No schematic or service manual has been seen. Everything below is read from the V1.2.0 firmware image, unless tagged
otherwise.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NXP i.MX RT1050 / 1060 / 1064 class, Arm Cortex-M7. The start-up code is NXP's, and it configures 16 FlexRAM banks, which only those parts have | code; the part family inferred |
| H2 | Clock | not set by the application (the boot loader does it) | code |
| H3 | On-chip RAM | FlexRAM split as 224 KB ITCM, 256 KB DTCM, 32 KB OCRAM | code |
| H4 | External memory | SDRAM at 0x80000000, about 26 MB of it zeroed at start-up (probably the looper's buffer); FlexSPI flash at 0x60000000, probably 8 MB | code; inferred (looper, flash size) |
| H5 | Audio | 44.1 kHz, blocks of 16 frames, through SAI1: two stereo converter pairs in, one stereo pair out, plus USB playback | code |
| H6 | Inputs and outputs | XLR/6.35 mm combo (the 6.35 mm side bypasses the mic preamp), 48 V switch, two mono 6.35 mm outputs, 3.5 mm stereo headphones, 3.5 mm AUX IN, USB, 9 V DC centre-negative | documented |
| H7 | Load | the vocal chain runs about 117 to 120 million instructions per second whatever the settings, as harmony and effects are computed even when turned down: about a fifth of a 528 to 600 MHz Cortex-M7 at one instruction per cycle. Cycles not measured | code; run in an emulator, 22 Dec 2026 |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | i.MX RT10xx | everything | | code; inferred (exact part) |
| C2 | SDRAM | looper and data tables | 0x80000000 | code |
| C3 | QSPI flash on FlexSPI | boot loader, application, settings, pad calibration | 0x60000000 | code |

## Memory map

From the start-up code and the image's scatter-load table.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | 0x60000000–0x6000FFFF | boot loader (update mode); not in the update file | inferred |
| M2 | 0x60010000 | the application: vector table first. Most code is copied to ITCM at 0x400 at start-up | code |
| M3 | 0x00000400 | ITCM: most of the code, stored uncompressed in the image | code |
| M4 | 0x20000000 | DTCM: initialised data (compressed in the image), including the USB descriptors and the scale table at 0x200021B0; zeroed RAM from 0x20002800 | code |
| M5 | 0x80000000 | SDRAM: data tables, then about 26 MB zeroed | code |
| M6 | flash 0x100000 | settings: 128 slots of 0x200 bytes, first byte 0xA5 | code |
| M7 | flash 0x111000 | the two pads' calibration values | code |

## Audio path

| ID | Point | Tag |
|---|---|---|
| A1 | The SAI1 interrupt (0xE808) moves 16 frames at a time. Three stereo inputs reach the processing: AUX IN, the mic/line input (summed to mono), and USB playback | code; which converter pair is which inferred from the processing |
| A2 | **Everything is summed into one stereo output**, sent to both output jacks and the headphones alike: processed voice, AUX and USB playback | code |
| A3 | The USB recording carries processed voice plus AUX, **not** USB playback | code |
| A4 | AUX and USB playback share a ducker that lowers them under the voice when it is enabled | code |
| A5 | Vocal Erase works on AUX only: left minus right | code |
| A6 | KeyLearn listens to the mic, AUX and USB playback summed, left side | code |
| A7 | Just before the per-sample call at 0x15594 the inputs sit as floats: voice 0x20002D00, AUX left/right 0x20002D08 / 0x20002D0C, USB playback left/right 0x20002D10 / 0x20002D14 | code |

## Pitch correction

| ID | Point | Tag |
|---|---|---|
| P1 | **Detector** (0x5308): the voice is filtered and taken every 8th sample (5512.5 Hz), in blocks of 120; each new pitch comes from two blocks (43.5 ms), every 21.8 ms. Lags 6 to 75, about 73.5 to 919 Hz; a YIN-like difference function. It runs in a low-priority timer interrupt (GPT1, 0x9740) | code |
| P2 | Above about 840 Hz the detector reads low (an 880 Hz tone reads about 848); within 82 to 350 Hz a steady tone reads within 3 cents | code; run in an emulator, 22 Dec 2026 |
| P3 | **Target** (0x98B0): the pitch in semitones from the key root (0–11); Natural snaps to the nearest of the mode's 7 degrees, Chromatic to the nearest semitone. The result is one ratio, target ÷ detected | code |
| P4 | **Nine modes** in a table at 0x200021B0: major, natural minor, harmonic minor, melodic minor, dorian, phrygian, lydian, mixolydian, locrian. Only major and natural minor can be selected | code |
| P5 | **The ratio is clamped to 0.9357–1.0687** (about ±1.15 semitones; constants at ITCM 0x2D10 / 0x2D14) | code; confirmed in an emulator, 22 Dec 2026 |
| P6 | With the Auto-Tune knob full up the ratio changes within a fraction of a millisecond, but vibrato on a held note is not flattened: it comes out about as deep as it went in, because the detector lags the voice | code; run in an emulator, 22 Dec 2026 |
| P7 | KeyLearn (0x16828) scores 24 keys (12 major, 12 minor), shows the best as a root and major/minor, then clears: a one-off key estimate, not a note follower | code |
| P8 | Harmony (+3rd, unison, +6th) is computed all the time; its knob sets only its level | code; run in an emulator, 22 Dec 2026 |

## Sources

No schematic or service manual. The firmware build and the manual are listed in [sources.md](sources.md).


# AVE-100: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| F1 | Updates come inside Audota's updater (macOS and Windows), a Mooer program (Qt, hidapi, libusb). The firmware is a file `AVE_100.mr` in the application bundle | code |
| F2 | **The `.mr` container**: a 0x80-byte header (`Mooer_TAG`, then a model name, here Mooer's `GE200Pro`; the byte at 0x2F is the number of sections, 1), then a 0x200-byte section header per section (`Mooer_TAG` again, total length at +0x0D, data length at +0x11, a type byte at +0x15 and a word at +0x1B sent to the loader), the data at 0x280 | code (updater) |
| F3 | The data is the application image, loaded at 0x60010000: a Cortex-M vector table, NXP start-up code, then an ARM-compiler scatter-load table at 0x60010614 that copies the code to ITCM, decompresses the DTCM data and zeroes the rest | code |
| F4 | **No checksum or signature**: the header holds names, lengths, a type and an address only; the updater checks only the `Mooer_TAG` text; the application never reads its own flash except to copy its vector table | code |
| F5 | The image carries "Copyright 2016 Mooer Audio Corporation" and CmBacktrace fault reporting | code |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| B1 | The boot loader (0x60000000, not in the update file) starts the application at 0x60010000, which copies its code to ITCM and starts an RTOS with the tasks `start`, `main`, `audio`, `scan` and `test` | code; inferred (the loader) |
| B2 | For the first 500 ms the `start` task scans the panel and checks for held buttons (0x1AAB0) | code |
| B3 | **C + B held at power-on: test mode** (`test task`, 0x1BD60). Not in the manual. It lights all 28 RGB LEDs in one colour, stepping red, green, blue on each button press or switch change; any knob or pad sets the brightness. Audio passes straight through, unprocessed. Power off to leave | code |
| B4 | **Test mode rewrites the pad calibration**: it tracks the highest reading of each of the two pressure pads and, about 2 s after the last new maximum, saves that minus 100 to flash 0x111000. It should do so even when the pads aren't touched, saving a resting value; so in test mode, press both pads firmly, then wait over 2 s | code |
| B5 | At a normal start those two values are the pads' full-press thresholds; blank or out-of-range values fall back to 3500 of 4095. A pad past its threshold at power-on toggles the pads between latching and momentary (the documented combination) | code; documented (the combination) |
| B6 | The application has no other power-on combination. The update mode's combination (Anti-Feedback + Recorder) belongs to the boot loader | code; documented (the combination) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | Hold Anti-Feedback and Recorder while powering on: update mode, red LED flashing | documented |
| U2 | In update mode the unit is a USB HID device, 0x34DB:F000 (from the updater's configuration) | code (updater) |
| U3 | Messages are Mooer frames: `AA 55`, a 16-bit little-endian length, a command, the payload, then a CRC-16 (table-driven, inverted, sent big-endian) that the updater computes for each message | code (updater) |
| U4 | The data goes in 512-byte packets with their address; the update ends with a 9-byte record per section (a byte and two 32-bit words from the section header) | code (updater) |
| U5 | The boot loader is not overwritten by an update, so update mode should stay reachable after a failed one | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the boot loader check the image it receives in any way of its own? |
| Q2 | The exact CPU part and its clock |


# AVE-100: file and filesystem formats

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | Internal flash from 0x100000 | panel settings: 128 slots of 0x200 bytes, a used slot starting with 0xA5 | code |
| S2 | Internal flash at 0x111000 | the two pads' calibration | code |
| S3 | SDRAM | the looper's recording; lost at power-off, and not reachable from outside except as USB audio | documented; code |

## Formats

Not decoded: no stored item can be read or written from outside the unit, so nothing here has a byte table.


# AVE-100: menu map

The AVE-100 has no screen: its states show on the lights of the seven key buttons, the Recorder and Anti-Feedback
buttons and the two pads. Most of the panel is switches and knobs that set a value without changing what you see.
This map covers firmware V1.2.0 and is complete as far as the manual and the code go; **no row has been seen on a
unit**. Rows tagged `code` are read from the firmware.

The format is explained in [the template](../TEMPLATE/menu-map.md).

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
| S11 | `update-mode` | red LED flashing; a USB HID device for the updater | power-on: Anti-Feedback+Recorder | | documented; code (updater) |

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
| Q3 | Everything here is from the manual and the code: none of it has been seen on a unit |


# AVE-100: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | AVE-100 user manual (English) | V1.0.0 | [Audota downloads](https://en.audota.com/downloads) | panel, connections, specifications |
| D2 | AVE-100 quick guide (Chinese/English) | V1.0.0 | [Audota downloads](https://en.audota.com/downloads) | panel |
| D3 | Firmware V1.2.0 notes (Chinese) | 29 May 2026 | inside the Windows updater package | what V1.2.0 changed |
| D4 | [AVE-100 product page](https://en.audota.com/products/ave-100) | | Audota | features; no MIDI or app mentioned |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | Updater V1.2.0 for macOS (zip) | 11,305,493 B | `3375c389280201f7692ce32cf62b20c74dfaf97af4f934e49af1c50ee253ad93` | [Audota downloads](https://en.audota.com/downloads) |
| B2 | `AVE_100.mr` V1.2.0, from B1's application bundle | 467,072 B | `bb66c171519dc0026136fc1630ef0ce9bf934d41085769de4e67d899dad03687` | B1 |
| B3 | The application image (B2 from 0x280) | 466,432 B | `eb998e2f8c145a9a014ca6ff711acc58c143bb29781d734e5d3f67e0f2290f5a` | B2 |

Images are never in this repo.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 | the application image and the macOS updater |
| T2 | [Unicorn](https://github.com/unicorn-engine/unicorn) 2.1 | running the stock vocal chain on recorded audio (Cortex-M7 model) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [maarthome/mooer-ge100pro](https://github.com/maarthome/mooer-ge100pro) | the HID control protocol of Mooer's GE100 Pro, a guitar pedal on the same kind of platform; the AVE-100 has no such interface |
