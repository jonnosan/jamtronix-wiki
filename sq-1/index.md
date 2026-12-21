# Korg SQ-1 (step sequencer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | SQ-1 (2015): a 2 × 8-step analog-style step sequencer with two CV/gate outputs, sync in and out, MIDI OUT on a 3.5 mm jack and USB-MIDI. Not the SQ-1 mkII announced in Dec 2026, which adds MIDI IN and transpose (reported in the music press) |
| I3 | Firmware studied | **none read.** The firmware is inside the microcontroller's own flash, and Korg has never published an SQ-1 update; this folder has no addresses |
| I4 | Units examined | none yet: everything here comes from Korg's documents and other people's findings. Nothing has been sent to a unit |
| I5 | Findings as of | 22 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Korg's MIDI implementation (rev 1.00), chart and FAQ, restated | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | none found; none looked for in code (no firmware read) | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the CPU family and the boards from a published teardown; no memory map | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | where the firmware lives, the update path the manual names, why no image exists, how the chip could be read | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | none: patterns live on the knobs, settings in internal memory, nothing is stored or dumped | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete at the level of LED pages, from the manual and FAQ; a script can start and stop it and play its CV outputs, but not change pages | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The CPU is a **Cypress/Spansion FM3**, a 32-bit ARM Cortex-M3 microcontroller ([Auxren, "Inside the Korg SQ1"](https://www.auxren.com/2015/08/inside-korg-sq1.html)). The exact part number has not been published | reported |
| F2 | **No SQ-1 firmware update has ever been published**, although the manual names USB as the update path. The "System Updater 1.01" listed under the *MS-20M Kit + SQ-1* bundle updates the MS-20M module only ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) opened it) | documented (download pages, checked 22 Dec 2026); reported (what the bundle file is) |
| F3 | The documented MIDI is small and, as far as anyone has found, complete: notes and clock out only while it is clock master; notes, clock and two CCs in over USB; Identity Request and Korg's Search Device. **No SysEx for patterns or settings**: there is nothing to dump | documented |
| F4 | Notes received over USB drive the CV/gate outputs: the SQ-1 doubles as a **two-voice USB-MIDI-to-CV converter** whenever its own sequence is not running | documented |
| F5 | Pattern data is the knob positions and button states on the panel; nothing to back up, no file format | documented; inferred (no store) |
| F6 | The only documented power-on combination opens the global settings; **no update, test or factory mode is known** | documented; inferred (none reported) |
| F7 | Reading the firmware needs the case open: the FM3's SWD debug port or its serial boot ROM. Whether Korg set the chip's flash security, which would block both short of a full erase, is not known | inferred |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Korg SQ-1: documented MIDI implementation

## Sources

Korg's SQ-1 MIDI Implementation, revision 1.00 (27 Feb 2015), the MIDI implementation chart (dated 7 Oct 2014) and
the FAQ / tips sheet ([sources.md](sources.md) D2–D4). The owner's manual (D1) adds the ports and the global
settings.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI OUT on a 3.5 mm stereo jack (a mini-plug-to-DIN adapter cable comes with the unit; the jack's wiring standard is not stated, so use Korg's cable); USB-MIDI, both directions. **No DIN MIDI IN**: everything received comes over USB | documented |
| N2 | Channels | the global MIDI channel is set at power-on ([menu-map.md](menu-map.md), `global`). Channel A sends on that channel, channel B on the next one up (16 wraps to 1) | documented |
| N3 | Device ID | the SysEx replies carry the global channel as `g` (0–F) | documented |
| N4 | Korg IDs | manufacturer `42`; SQ-1 family `31 01`, member `00 00` (both LSB first) | documented |
| N5 | When it sends | notes, clock, Start and Stop are sent **only while the SQ-1 is the clock master** (running from its own clock). Active Sensing and SysEx replies are sent regardless | documented |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | `9n kk 40` | Note On, fixed velocity 64; `kk` 48–108. Channel A on the global channel, B on the next | D2 | documented |
| T2 | `9n kk 00` | Note Off (as Note On, velocity 0) | D2 | documented |
| T3 | `F8`, `FA`, `FC` | Timing Clock, Start, Stop | D2 | documented |
| T4 | `FE` | Active Sensing | D2 | documented |
| T5 | `F0 7E 0g 06 02 42 31 01 00 00 mm mm MM MM F7` | Identity Reply, answering R6: minor version then major version, two bytes each, LSB first | D2 | documented |
| T6 | `F0 42 50 01 0g dd 31 01 00 00 mm mm MM MM F7` | Korg Search Device Reply, answering R7; `dd` is echoed from the request | D2 | documented |

No controller, pitch bend or program change is sent. The CV-only features (LINEAR behaviour, SLIDE) don't reach MIDI:
over MIDI every channel behaves as if quantised chromatically, and slides are not sent (D4).

### Received (USB only)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | `8n kk vv`; `9n kk 00`; `9n kk vv` | Note Off / On. Drive the **MIDI-to-CV converter**: the note sets the CV and opens the gate of the channel it arrives on (A or B). A running sequence takes priority | D2, D4 | documented |
| R2 | `Bn 78 00` | All Sound Off | D2 | documented |
| R3 | `Bn 7B 00` | All Notes Off | D2 | documented |
| R4 | `F8`, `FA`, `FC` | Timing Clock, Start, Stop; **only while nothing is plugged into SYNC IN** (SYNC IN wins, and carries clock only) | D2, D4 | documented |
| R5 | `FE` | Active Sensing | D2 | documented |
| R6 | `F0 7E gg 06 01 F7` | Identity Request; `gg` = the global channel or `7F` (any) | D2 | documented |
| R7 | `F0 42 50 00 dd F7` | Korg Search Device Request | D2 | documented |

Nothing else is received: no SysEx for settings or patterns, no program change, no Song Position Pointer.

## Where the unit differs from the documents

Nothing tried on a unit yet. Two points worth checking:

| ID | Point | Tag |
|---|---|---|
| U1 | A tutorial reports that the SQ-1 also sends notes when clocked from SYNC IN, though not when it follows USB clock ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md), citing a Cycling '74 tutorial). The document says notes go out only when it is clock master | reported |
| U2 | Whether R1 uses the note's velocity anywhere (the gate output is fixed at about 10 V, so probably not) | inferred |


# Korg SQ-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found, and none looked for in code:** the firmware sits in the microcontroller's own flash and has not been read
([boot-and-firmware.md](boot-and-firmware.md)). What is known about where something could hide:

| ID | Point | Tag |
|---|---|---|
| X1 | The only way in is USB: there is no DIN MIDI IN. The manual names USB as the operating-system update path, so the firmware has *some* receive path for an update that the MIDI implementation doesn't list (a Korg updater's protocol, or a separate USB mode) | documented (USB updates the OS); inferred (an unlisted path exists) |
| X2 | The documented SysEx is identification only (Identity and Search Device). The nearest published Korg updater, the MS-20M Kit's, expects the unit to be started in an update mode by a power-on combination first ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)); no such combination is documented or reported for the SQ-1 | documented; reported; inferred (the SQ-1 would work the same way) |
| X3 | No one has published an undocumented message for the SQ-1 that we could find | inferred (searched 22 Dec 2026) |

## Messages

None.

## How it was found

Korg's documents were read, and other people's work searched: GitHub, the [altstrument](https://github.com/philmillman/altstrument)
firmware directory, forums and [Auxren's teardown](https://www.auxren.com/2015/08/inside-korg-sq1.html).
No unit has been probed and no firmware read.

## Open questions

| ID | Question |
|---|---|
| Q1 | What does a unit answer to the Identity Request (its firmware version)? |
| Q2 | Is there a power-on combination that starts an update mode (the manual names USB as the update path)? |
| Q3 | Once the firmware is read: does the SysEx handler accept anything beyond the two documented requests? |


# Korg SQ-1: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Sequencer | 2 channels (A, B) × 8 steps, a knob and a lit button per step; 8 sequencer modes on a rotary selector; SPEED and DUTY knobs | documented |
| H2 | CV OUT A, B | 3.5 mm mono; range 1 V, 2 V, 5 V (V/oct) or 8 V (Hz/V, three octaves), set per channel | documented |
| H3 | GATE OUT A, B | 3.5 mm mono; about 10 V; polarity + or −, set globally | documented |
| H4 | SYNC IN, SYNC OUT | 3.5 mm mono. In: up to 20 V, advances the steps on each pulse (clock only, no start/stop). Out: a 5 V pulse, 15 ms, at the start of each step. Polarity (rise or fall) set globally | documented |
| H5 | littleBits OUT | 3.5 mm mono, for littleBits modules; works with either gate polarity | documented |
| H6 | MIDI OUT | 3.5 mm stereo (TRS); adapter to DIN included | documented |
| H7 | USB | USB-MIDI device (class compliant on macOS; Korg offers a Windows driver), bus power, and the documented OS update path | documented |
| H8 | Power | 2 × AA (about 5 hours on alkalines) or USB bus power; auto power-off after about 4 hours not running (can be disabled). The FUNCTION button blinks when the batteries are low | documented |
| H9 | Size, weight | 193 × 84 × 63 mm, 641 g without batteries | documented |

## Chips

| ID | Part | What it does | Tag |
|---|---|---|---|
| C1 | Cypress/Spansion **FM3**, 32-bit ARM Cortex-M3; part number not published | the whole sequencer, MIDI and USB; the firmware is in its own flash | reported ([Auxren](https://www.auxren.com/2015/08/inside-korg-sq1.html)) |
| C2 | Main board **KLM-3441**, panel board **KLM-3442A** | silkscreen names | reported ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md), read off Auxren's photo) |
| C3 | An **unpopulated 6-pad header** beside the microcontroller's crystal | possibly the SWD debug port; not traced | reported ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)); inferred (its purpose) |
| C4 | How the CV is made (the microcontroller's DAC, PWM or an external DAC) | not known | — |
| C5 | Supply | an inductor near the microcontroller suggests a boost converter for the 10 V gate and 8 V CV from two AA cells | inferred ([betterfirmware](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)) |

The [Auxren](https://www.auxren.com/2015/08/inside-korg-sq1.html) write-up notes that nearly all the sequencing is done in
the microcontroller, so mods that change sequencing need the firmware, not the board (reported). Board-level mods
that leave the firmware alone are known, such as an external start/stop input made by pulsing the START/STOP button
from a one-shot timer ([Audiostry](https://www.audiostry.com/post/korg-sq-1-mod-start-stop-control)) (reported).

## Memory map

Not known: no firmware has been read, and the part number (which sets the flash and RAM sizes) is not
published.

## Sources

[sources.md](sources.md): Korg's documents D1–D4 for the specifications; [Auxren's teardown](https://www.auxren.com/2015/08/inside-korg-sq1.html) and
[betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) for the chips; Infineon's FM3 documents D5–D6 for the family.


# Korg SQ-1: boot and firmware

## Firmware images

None published. Korg's SQ-1 download page lists the owner's manual, the MIDI implementation, the chart, the FAQ and
a Windows USB-MIDI driver, and no updater (checked 22 Dec 2026) (documented). The "System Updater 1.01"
(10 Mar 2016) on the page of the *MS-20M Kit + SQ-1* bundle is for the MS-20M module: its page says so, and its image
header names the MS-20 kit ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) opened it)
(documented; reported). A unit's version can be read over USB with the Identity Request
([midi-documented.md](midi-documented.md), T5) (documented).

## Boot sequence

| ID | At power-on | Result | Tag |
|---|---|---|---|
| B1 | power button | normal start; settings from the last save | documented |
| B2 | START/STOP held, then power | global settings ([menu-map.md](menu-map.md), `global`); the power button saves them and restarts | documented |
| B3 | anything else | no other combination is documented or reported | inferred |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | The manual names the USB port as the way the operating system is updated | documented |
| U2 | How an update is started on the unit is not documented, and no update was ever released to show it | documented; inferred |
| U3 | The firmware is in the FM3's on-chip flash. Two hardware routes reach it, both with the case open: the **SWD** debug port (perhaps the 6-pad header) and the chip's **serial boot ROM**, chosen by mode pins at reset (MD0 high, MD1 low; on parts that have it, P60 low for UART) | inferred (the board); documented (the FM3 family, [Infineon AN204877](https://www.infineon.com/assets/row/public/documents/30/42/infineon-an204877-fm3-mb9bfxxx-series-hardware-set-up-applicationnotes-en.pdf)) |
| U4 | FM3 parts have a **flash security** setting. With it on, SWD access is refused and the way out is a chip erase through the boot ROM, which destroys the firmware ([Infineon developer forum](https://community.infineon.com/t5/Legacy-microcontrollers/Unlocking-flash-after-security-is-enabled/td-p/239518)) | reported |
| U5 | Korg's volca fm, on an FM4 part of the same vendor and period, was read out whole over a J-Link, so Korg left security off on that model ([Emil's Projects](https://uglyduck.vajn.icu/ep/archive/2018/01/)). Whether the SQ-1 is the same is unknown | reported; inferred |
| U6 | With no published image, a failed write has no official way back to stock firmware | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which FM3 part is it, and is the 6-pad header SWD? |
| Q2 | Is flash security set? (A read-only SWD connection answers this without writing anything.) |
| Q3 | Is there an update mode reachable from the panel, and what protocol does it speak over USB? |


# Korg SQ-1: file and filesystem formats

What user data the device stores and how.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | the panel itself | the pattern: step knob positions, and the step buttons' GATE, ACTIVE STEP and SLIDE states | by hand only | documented |
| M2 | internal memory (most likely the FM3's own flash) | the global settings and the CV settings, kept over power-off | the panel only | documented (kept); inferred (where) |

Whether the step button states (GATE, ACTIVE STEP, SLIDE) survive power-off is not stated (open).

## Formats

None: there is no card, no file and no SysEx dump (documented).


# Korg SQ-1: menu map

The front panel's pages, shown by which lit button and LED pattern is active; there is no display. Rows come from
the owner's manual and Korg's FAQ; **nothing was watched on a unit and no firmware was read.** The map is complete at
the level of pages. The sequencer runs or stops on any page, so running is not a state of its own here.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route sq-1 STATE` prints a
route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | power button | on; held about 1 s, off; in `global`, save and restart | none | documented |
| C2 | START/STOP | start and stop the sequence; held at power-on, opens `global`; in `global`, the auto power-off setting (lit = on) | `FA` / `FC` over USB, when SYNC IN is unplugged | documented |
| C3 | 16 step knobs (A 1–8, B 1–8) | each step's value (pitch or other CV) | none; notes over USB set the CV only while the sequence is stopped | documented |
| C4 | 16 step buttons | edit the parameter chosen with MODE, step by step; with FUNCTION held, the CV settings; in `global`, the MIDI channel (one button per channel 1–16) | none | documented |
| C5 | MODE/CLEAR | step to the next edit page; FUNCTION+MODE clears the pattern's step settings; in `global`, the gate polarity (lit = +) | none | documented |
| C6 | FUNCTION | held, opens `cv-settings`; blinks when the batteries are low | none | documented |
| C7 | SEQUENCER MODE selector (8 positions) | how A and B run: alternate, in order A→B, in parallel back and forth, in parallel, A only with B as gate length, A only with B as slide, A at random with B as gate length, A and B at random; in `global`, the step resolution | none | documented |
| C8 | SPEED knob | tempo (ignored when SYNC IN has a cable, or when following USB clock) | `F8` clock over USB | documented |
| C9 | DUTY knob | gate length (ignored in the two modes where channel B sets it) | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> edit: power button
    off --> global: START/STOP held at power-on
    global --> edit: power button (saves, restarts)
    edit --> cv_settings: FUNCTION held
    cv_settings --> edit: FUNCTION released
    edit --> off: power button held
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `edit.gate` | MODE's GATE ON/OFF indicator; step buttons lit for steps whose gate is on | (home) | each step's gate on or off | documented; inferred (that this is the page at power-on) |
| S2 | `edit.active-step` | the ACTIVE STEP indicator; lit = the step is part of the sequence | MODE | which steps play | documented |
| S3 | `edit.slide` | the SLIDE indicator; lit = slide into that step | MODE x2 | per-step slide (channel B's in the slide mode) | documented |
| S4 | `edit.step-jump` | the STEP JUMP indicator | MODE x3 | nothing stored: a step button jumps there (running) or starts from there (stopped) | documented |
| S5 | `cv-settings` | FUNCTION lit; the step buttons show each channel's CV range (1 V, 2 V, 5 V, 8 V) and behaviour (LINEAR, MINOR, MAJOR, CHROMA) | FUNCTION held | CV A and B range and behaviour | documented |
| S6 | `global` | the buttons show the stored settings | power-on: START/STOP | auto power-off (START/STOP), MIDI channel A (step buttons; B = A + 1), gate polarity (MODE/CLEAR), sync in/out polarity, step resolution (selector) | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power button | `edit.gate` | | none | documented; inferred (the page) |
| M2 | `off` | power-on: START/STOP | `global` | | none | documented |
| M3 | `global` | power button | `edit.gate` | saves the settings and restarts | none | documented; inferred (the page) |
| M4 | `edit.gate` | MODE | `edit.active-step` | | none | documented |
| M5 | `edit.active-step` | MODE | `edit.slide` | | none | documented |
| M6 | `edit.slide` | MODE | `edit.step-jump` | | none | documented |
| M7 | `edit.step-jump` | MODE | `edit.gate` | | none | documented; inferred (it wraps) |
| M8 | `edit.*` | FUNCTION held | `cv-settings` | | none | documented |
| M9 | `cv-settings` | FUNCTION released | back | | none | inferred |
| M10 | `edit.*` | FUNCTION+MODE/CLEAR | same | all gates on, all steps active, all slides off | none | documented |
| M11 | `edit.*` | START/STOP | same | starts or stops the sequence | `FA` / `FC` | documented |
| M12 | any | power button held about 1 s | `off` | | none | documented |
| M13 | `edit.*`, `cv-settings` | no running for about 4 hours | `off` | auto power-off on | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `global` | press the step button of the channel for A (B is the next one); power button | documented |
| T2 | Set the gate polarity for a synth that wants − | `global` | MODE/CLEAR unlit; power button. Leave the selector on one of the two random positions to keep the step resolution as it was | documented |
| T3 | Use V/oct or Hz/V | `cv-settings` | the range button of each channel: 1 V, 2 V, 5 V (V/oct) or 8 V (Hz/V) | documented |
| T4 | Quantise to a scale | `cv-settings` | the behaviour button: MINOR, MAJOR or CHROMA (root fixed at C) | documented |
| T5 | Turn auto power-off off | `global` | START/STOP unlit; power button | documented |
| T6 | Clear the step settings | `edit.gate` | FUNCTION+MODE/CLEAR | documented |
| T7 | Use it as a MIDI-to-CV converter | `edit.gate` | sequence stopped; send notes over USB on channel A or B | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M10 | clears every step's gate, active and slide setting | documented |
| K2 | `global` | the power button saves *all* global settings, the step resolution included, from wherever the buttons and selector are | documented |

## Remote navigation

No. Over USB a script can start and stop the sequence, clock it and play the CV outputs with notes, and read the
firmware version, but no message presses a button or changes a page, and nothing reports which page is showing.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which page the unit starts on, and whether MODE wraps from STEP JUMP to GATE |
| Q2 | Which button sets the sync polarity in `global`: the manual names MODE for both gate and sync polarity |
| Q3 | Whether the step button settings survive power-off |
| Q4 | Which selector positions give which resolution and sync ratio in `global`: this manual edition shows three resolutions; [betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) reports six combinations of resolution and SYNC ×1 or ×2 from another source |
| Q5 | Any hidden page: no firmware was read |


# Korg SQ-1: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | SQ-1 Owner's Manual (English, French, German, Spanish, Japanese) | edition EFGSJ 2, published 03/2024; 1,008,731 bytes, SHA-256 `7018977276724f1efc1d083de1ab078204d39937fecf1b19ced0eea520831aaa` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2017/) | controls, modes, global settings, specifications, the update path |
| D2 | SQ-1 MIDI Implementation | revision 1.00, 27 Feb 2015; 7,259 bytes, SHA-256 `b8862b6a057b79ef0a7d24e2b23e7233a747eb07e57280b4a58f3ab2c0b2fd95` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2726/) | every MIDI message |
| D3 | SQ-1 MIDI Implementation Chart | dated 7 Oct 2014; 998,387 bytes, SHA-256 `943bda43c58272091e6dacc8536a3553a14cac4abba652216750a56a1615bb14` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2018/) | cross-check of D2 |
| D4 | SQ-1 FAQ / tips | 103,847 bytes, SHA-256 `97d3039b1bbba99bf433dd2d21a3b7ac1b8fa070da873d7762524187731ab0b3` | [Korg](https://www.korg.com/us/support/download/manual/0/436/2303/) | sync, MIDI-to-CV, gate polarity, factory settings |
| D5 | FM3 MB9BFxxx series hardware set-up (application note AN204877) | — | [Infineon](https://www.infineon.com/assets/row/public/documents/30/42/infineon-an204877-fm3-mb9bfxxx-series-hardware-set-up-applicationnotes-en.pdf) | the FM3's mode pins and serial programming mode |
| D6 | OpenOCD's FM3 flash driver | — | [openocd.org](https://openocd.org/doc/doxygen/html/fm3_8c_source.html) | SWD tool support for the family |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No SQ-1 firmware image is published, and none has been read from a unit.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading D1, D3 and D4 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Auxren, "Inside the Korg SQ1"](https://www.auxren.com/2015/08/inside-korg-sq1.html) (Aug 2015) | teardown photos; the FM3 microcontroller |
| A2 | [betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) (Dec 2026) | board names and the 6-pad header from A1's photo; that no SQ-1 updater exists and what the MS-20M Kit updater is; the MIDI and global settings |
| A3 | [Markus Fuller's SQ-1 teardown video (MF#67)](https://www.youtube.com/watch?v=UHRWX-sRAhk) | a video teardown; not used for any fact here |
| A4 | [Audiostry, "Korg SQ-1 mod - Start/Stop control"](https://www.audiostry.com/post/korg-sq-1-mod-start-stop-control) | an external start/stop input wired to the START/STOP button |
| A5 | [ModWiggler thread on SQ-1 trigger outputs](https://www.modwiggler.com/forum/viewtopic.php?t=168368) | hardware mods for per-step triggers |
| A6 | [Infineon developer forum, unlocking FM3 flash security](https://community.infineon.com/t5/Legacy-microcontrollers/Unlocking-flash-after-security-is-enabled/td-p/239518) | what flash security blocks and how it is cleared |
| A7 | [Emil's Projects, volca fm firmware](https://uglyduck.vajn.icu/ep/archive/2018/01/) | a Korg FM4 unit read out over J-Link |
| A8 | [okyeron/simpleseq](https://github.com/okyeron/simpleseq), [zetof/web-zq1](https://github.com/zetof/web-zq1) | software sequencers modelled on the SQ-1; nothing on its internals |

No custom firmware, firmware dump or undocumented-MIDI study of the SQ-1 was found, and
[altstrument](https://github.com/philmillman/altstrument) lists none (searched 22 Dec 2026).
