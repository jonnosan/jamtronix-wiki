# Yamaha SU200 (Sampling Unit)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | SU200 (1999–2000): a 24-pad loop and phrase sampler with a ribbon controller, SmartMedia storage and MIDI IN only |
| I3 | Firmware studied | **none read.** The firmware is inside the CPU's own flash, and no image or update is published anywhere we could find; this folder has no addresses |
| I4 | Units examined | one unit opened on 20 Dec 2026: both main boards photographed and the markings of the main chips read, including under the two Yamaha labels. Nothing sent to it over MIDI |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the owner's manual's chart and MIDI pages, restated | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | none found; no firmware read. The receive-only hardware and the missing update path are explained there | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the boards and every large chip identified from a unit; no memory map | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | where the firmware lives and why it can't be updated or read from outside; power-on memory initialise | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the media described; no format decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete at the level of pages, from the owner's manual; no script can navigate it | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The CPU is a **Hitachi HD64F2357F20** (H8S/2357 F-ZTAT: H8S/2600 core with on-chip flash, 20 MHz), under a Yamaha label reading `XY095E` | measured (marking read on a unit, 20 Dec 2026) |
| F2 | The firmware is **inside that CPU's flash**: there is no separate program ROM on the board | inferred (the board's other memories are a 1 MB data flash and a DRAM; see [hardware.md](hardware.md)) |
| F3 | The other memories are an **Intel 28F800B5 (1 MB flash)**, under a Yamaha label reading `XY321C0`, and an **OKI MSM5118160D (2 MB DRAM)** | measured (markings, 20 Dec 2026) |
| F4 | The 1 MB flash most likely keeps the samples over power-off: the user wave memory is 896 KB, and 896 KB + 128 KB = 1 MB | inferred |
| F5 | **No firmware update over MIDI, or any other owner route.** The unit has no MIDI OUT and accepts no SysEx; the CPU's flash can only be rewritten by code already in the firmware or by the chip's serial boot mode, which wipes the flash first and needs a two-way serial link | documented (chart); inferred (the rest) |
| F6 | No firmware image, update or service note on updating has been published that we could find | inferred (searched 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Yamaha SU200: documented MIDI implementation

What the owner's manual says, restated in our own words. Nothing here has been tried on a unit yet.

## Sources

The SU200 owner's manual (English, 2000): the MIDI pages and the MIDI implementation chart (version 1.0, dated
6 Oct 1999). Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Ports | MIDI IN only | documented |
| V2 | Transmitted | nothing: every Transmitted cell of the chart is ✕ | documented |
| V3 | Channel | one receive channel, 1–16, or Off (ignores every channel message); set in Job mode, MIDI page; kept over power-off | documented |
| V4 | Mode | Mode 3 (Omni off, Poly) | documented |
| V5 | MIDI Sync | INT or EXT, on the same Job page. Clock and Start/Stop are received only with EXT | documented |

## Messages

### Notes

The 24 pads answer the 24 white keys from note 36 to note 76; black keys and notes outside the range do nothing.
The chart gives the range as 36–76; the pad numbers below follow from counting white keys up from 36 (inferred).

| ID | Bank | Pads 1–8 | Tag |
|---|---|---|---|
| N1 | A | 36, 38, 40, 41, 43, 45, 47, 48 | documented (white keys, range); inferred (the numbers) |
| N2 | B | 50, 52, 53, 55, 57, 59, 60, 62 | as N1 |
| N3 | C | 64, 65, 67, 69, 71, 72, 74, 76 | as N1 |

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On, velocity 1–127 | plays (or switches on) the pad; whether velocity changes the level is not stated | chart; MIDI pages | documented |
| M2 | Note Off | not recognised (✕). The manual describes MIDI as switching pads on and off | chart | documented |
| M3 | Control change, program change, pitch bend, aftertouch | none recognised | chart | documented |
| M4 | System exclusive | none, either way | chart | documented |

### System real time

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Clock (`F8`) | with MIDI Sync = EXT, Loop-Track Play follows the incoming tempo | chart; MIDI sync pages | documented |
| R2 | Start (`FA`), Stop (`FC`) | with EXT, Loop-Track Play starts and stops with the sequencer | chart; MIDI sync pages | documented |
| R3 | Clock without Start | with EXT, pressing LOOP TR PLAY while clock is arriving starts it in time (the manual's example is a keyboard arpeggiator) | MIDI sync pages | documented |
| R4 | Song Position Pointer | not recognised (✕). Continue is not mentioned | chart | documented |
| R5 | Slow tempos | sync may misbehave at 60 BPM and below | MIDI sync pages | documented |

### Errors

| ID | Display | Meaning | Tag |
|---|---|---|---|
| E1 | `Buffer Full!` | too much MIDI arrived to keep up with | documented |
| E2 | `MIDI Err!` | a receive error | documented |

## Where the unit differs from the documents

Not tested yet: no message has been sent to a unit. Open points are in
[midi-undocumented.md](midi-undocumented.md#open-questions).


# Yamaha SU200: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found, and none looked for in code:** the firmware sits in the CPU's on-chip flash and was not read
([boot-and-firmware.md](boot-and-firmware.md)). What the hardware rules out:

| ID | Point | Tag |
|---|---|---|
| X1 | The unit has no MIDI OUT socket and no unpopulated one on the main board, so no reply, dump or screen read can come back over MIDI | documented (ports); measured (board, 20 Dec 2026) |
| X2 | SysEx is marked ✕ received. Without the firmware we can't say whether some message is accepted anyway; the chart's other columns don't hint at one | documented; inferred |
| X3 | No firmware update arrives over MIDI (see [boot-and-firmware.md](boot-and-firmware.md#firmware-update)) | inferred |

## Messages

None.

## How it was found

The unit was opened and its chips identified (20 Dec 2026). The firmware read was ruled out: the code is inside
the CPU, readable only with the chip off the board.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does a MIDI Note Off stop a gate-mode pad, or does each note toggle the pad (the chart says Note Off is not recognised)? |
| Q2 | Does velocity change a pad's level? |
| Q3 | With EXT sync: does Start begin on the downbeat, and what does Continue do? |
| Q4 | Is any SysEx accepted despite the chart (a Yamaha identity request, for example)? Without MIDI OUT a reply could only show on the display |


# Yamaha SU200: hardware

From one unit opened on 20 Dec 2026, with the owner's manual for the specifications. No schematic or service manual
was read: a service manual exists (listed in [sources.md](sources.md)), but we could only see its preview.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Hitachi H8S/2357 F-ZTAT (HD64F2357F20): H8S/2600 core, on-chip flash, 20 MHz grade, clocked from crystal X1 (marked `D200K0`, read as 20.000 MHz) | measured (markings, 20 Dec 2026); inferred (crystal frequency from its marking) |
| H2 | Program memory | the CPU's on-chip flash (128 KB on the H8S/2357 F-ZTAT parts) | inferred (no separate program ROM on the board; the size from Hitachi's part range, the hardware manual not read here) |
| H3 | Sample and setting storage | 1 MB flash, Intel 28F800B5 | measured (marking); inferred (its use) |
| H4 | Working memory | 2 MB DRAM, OKI MSM5118160D (1M × 16, fast page mode, 60 ns) | measured (marking); documented (OKI datasheet) |
| H5 | User wave memory | 896 KB, 24 samples; sampling grades 44.1, 22.05, 11.025 and 5.5125 kHz | documented (owner's manual) |
| H6 | Polyphony | 6 mono voices at STD grade or lower, 2 at HI; a stereo sample counts as two | documented |
| H7 | Sound engine | under a soldered shield can on the main board, with its own crystal X2; not seen | measured (the can, 20 Dec 2026) |
| H8 | Storage | SmartMedia slot, 3.3 V cards only | documented; measured (the socket) |
| H9 | MIDI | MIDI IN only; no OUT or THRU | documented |
| H10 | Audio | stereo line out, stereo line in, mono mic in (a plug there disables the line input), phones | documented |
| H11 | Power | Yamaha PA-3B adaptor or 6 × AA; on batteries the backlight stays off | documented |
| H12 | Backup battery | none fitted. Two empty pads marked BT1 and BT2 sit near the top edge of the main board | measured (20 Dec 2026); inferred (what the pads are for) |

## Boards

| ID | Board | What is on it | Tag |
|---|---|---|---|
| B1 | **DM** `XW365` (marked `#A0528`) | the main board: CPU, flash, DRAM, glue logic, the sound engine under its can, SmartMedia socket, power and audio jacks, MIDI IN | measured (20 Dec 2026) |
| B2 | **PN** `XW366` | the panel board: pad and button contacts with about 16 diodes (DA1–DA16, the key matrix); no ICs on the side seen | measured |
| B3 | `XW570` | a small board beside the panel board with a row of pins; most likely the display connection | measured (the board); inferred (its role) |
| B4 | ribbon controller | its own part, named in the service manual's disassembly list | reported (the service manual's description) |

The DM board connects to the PN board by three ribbon cables and a bundle of single wires. A copper foil shield,
partly glued down, covers the back of the DM board.

## Chips

All on the DM board. The component side is the one facing the panel.

| ID | Ref | Marking | Role | Tag |
|---|---|---|---|---|
| C1 | IC7 | Yamaha label `©2000 YAMAHA XY095E`; under it **HD64F2357F20**, `H8S/2357`, `0A3`, Japan (Hitachi logo) | CPU, with the firmware in its on-chip flash | measured (markings); inferred (firmware location) |
| C2 | IC16 | Yamaha label `©2000 YAMAHA XY321C0`; under it **E28F800B5B70** (Intel logo, Intel Flash mark) | 8 Mbit (1 MB) Smart 5 boot-block flash: TSOP-48, bottom boot block, 70 ns | measured (markings); documented (Intel datasheet) |
| C3 | IC13 | **OKI M5118160D-60J**, made in Thailand | 1M × 16 DRAM, 60 ns | measured; documented (OKI datasheet) |
| C4 | IC17 | Toshiba **VHCT245A** | 8-bit bus transceiver | measured |
| C5 | IC15 | Toshiba **VHC273** | octal D flip-flop (a latch) | measured |
| C6 | IC8 | Toshiba **VHC04** | hex inverter | measured |
| C7 | IC12 | Toshiba **74VHC139** | dual 2-to-4 decoder (address decoding) | measured |
| C8 | IC21 | Toshiba **VHCT08A** | quad AND gate | measured |
| C9 | IC20 | **29M33** | most likely a 3.3 V regulator | measured (marking); inferred (role) |
| C10 | under the can | not seen | the sound engine | measured (the can) |
| C11 | IC2, IC14 (back of the DM board) | not read | two 20-pin-class SOICs beside the analogue section; converters or analogue parts | measured (the packages); inferred (roles) |
| C12 | IC18 and one more 8-pin SOIC (back) | not read | small analogue or support parts | measured (the packages) |

Toshiba date codes on the logic run from `0032H` to `0036H`, which reads as weeks 32 to 36 of 2000 (inferred).

## Memory map

Not known: no firmware was read and no schematic was seen.

## Sources

The unit itself, the owner's manual and the chip makers' datasheets (details in [sources.md](sources.md)).


# Yamaha SU200: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| W1 | Where the firmware lives | the on-chip flash of the CPU, a Hitachi HD64F2357F20 (H8S/2357 F-ZTAT). The board has no other program memory: its two other memories are a 1 MB data flash and a 2 MB DRAM ([hardware.md](hardware.md)) | measured (the chips, 20 Dec 2026); inferred (that the code is in the CPU) |
| W2 | Builds | no version is shown anywhere in the owner's manual, and we found no update, release note or image published by Yamaha or by owners | inferred (searched 20 Dec 2026) |
| W3 | Image format | not known: no image read | — |

The Yamaha label on the CPU (`XY095E`) and on the data flash (`XY321C0`) are Yamaha's numbers for a chip it
programmed at the factory (inferred, from Yamaha's practice of labelling programmed parts).

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Power on | the display shows `YAMAHA SU200`, then Pad-Play mode | documented |
| B2 | Data check | if the stored samples are found damaged (for example after power was cut during a write), the unit shows `Illgal Data!` and tries to repair them | documented |
| B3 | Memory initialise | the three BANK buttons (A, B, C) held at power-on: the display shows `Init`, then Pad-Play mode. This erases the internal memory back to its initial state | documented (a diagram only in the manual); inferred (what it erases) |

No other power-on key combination, test mode or version display is documented, and none was tried.

## Firmware update

**There is no update path for owners.**

| ID | Route | Why not | Tag |
|---|---|---|---|
| U1 | MIDI | the unit transmits nothing and ignores SysEx (the chart marks both ✕), so there is no carrier for an update and no reply channel | documented |
| U2 | SmartMedia | the card functions are volume save and load, WAV export and import, delete and format; no system or update file is listed | documented |
| U3 | The CPU's own updater | an H8S F-ZTAT chip rewrites its flash either from code already in its firmware (user program mode) or from its built-in serial **boot mode**, selected by mode pins at reset. Nothing in the documents suggests the firmware carries an updater | inferred |
| U4 | Boot mode | needs the mode pins set and a two-way serial link to one of the CPU's serial ports. On Hitachi's F-ZTAT parts the boot program **erases the whole flash before it accepts a new program**, so it can rewrite the firmware but never read it out. Yamaha could have used it at the factory or in service | inferred (documented for Hitachi's other F-ZTAT parts, e.g. the [H8/3039 series hardware manual](https://manualslib.com/manual/3371033/Hitachi-F-Ztat-H8-3039-Series.html?page=464); the H8S/2357 manual was not read) |
| U5 | Reading the firmware | only through Hitachi's programmer (writer) mode, which needs the chip off the board in an adaptor. The board has no unpopulated header that looks like a programming port on either side | inferred; measured (no header seen, 20 Dec 2026) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware contain a user-program-mode updater, reached by some key combination or card file? Only a firmware read would say |
| Q2 | Which serial port of the CPU carries MIDI IN, and are the mode pins and the boot-mode port brought out to test points? |
| Q3 | What exactly does the BANK A+B+C initialise erase: the samples, the settings, or both? |


# Yamaha SU200: file and filesystem formats

What user data the device stores and how. The firmware's location is in
[boot-and-firmware.md](boot-and-firmware.md); there is no MIDI dump of any kind
([midi-documented.md](midi-documented.md)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory: most likely the 1 MB Intel 28F800B5 flash | the 24 samples and their pad settings, the loop-track tempo, the MIDI settings; kept over power-off | only by the firmware | documented (kept over power-off); inferred (which chip) |
| M2 | SmartMedia card, 3.3 V, 2–32 MB (larger if SSFDC-compliant) | volumes (all 24 samples with their settings, one numbered file each) and WAV files (one pad each) | Job mode: SAVE, LOAD, DELETE (also format) | documented |

A card must be formatted in the SU200 first, and the manual warns that such a card may not work in other devices
(documented).

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Volume file | all samples and settings; the EFFECT CONTROL knob and ribbon settings are not saved. Byte layout not decoded | documented; no card read |
| F2 | WAV export | one pad as a WAV file; the display shows the first six letters of a name | documented |
| F3 | WAV import | 16-bit linear WAV at 44.1, 22.05, 11.025 or 5.5125 kHz | documented |
| F4 | Card filesystem | not examined | — |
| F5 | Internal flash layout | not decoded | — |


# Yamaha SU200: menu map

The front panel's modes and pages. There is one firmware and it shows no version. The rows come from the owner's
manual; **nothing was watched on a unit and no firmware was read.** The map is complete at the level of pages. The
effect buttons, ribbon and knobs change sound, not pages, so they are listed under Panel only. Where the manual
doesn't show a screen's text, "You see" says so.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route su200 STATE` prints a
route.

## Panel

24 pads (8 pads × three BANK buttons), function buttons, two EFFECT CONTROL knobs, a ribbon, a 2-line display. The
eight pads double as the Job-mode functions printed under them. Pad settings act on the last pad played.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | STANDBY/ON (rear) | power | none | documented |
| C2 | BANK A, BANK B, BANK C | choose the bank the pads play; in the pad-choice pages, choose the bank first | none | documented |
| C3 | pads 1–8 | play the pad's sample; in the pad-choice pages, choose a pad; in Job mode, the function printed under it: 1 SCALE, 2 TIME STRETCH, 3 COPY, 4 PAD VOL, 5 SAVE, 6 LOAD, 7 DELETE (card), 8 MIDI | a note on the receive channel, 36–76 white keys (pad play only) | documented; inferred (that notes act only in pad play) |
| C4 | JOB | into Job mode (all pads off first); again, out | none | documented |
| C5 | EXIT | back; pressed repeatedly, always ends in Pad-Play mode | none | documented |
| C6 | -1/NO, +1/YES | change the value shown; answer a question; tapped 3–4 times in Pad-Play mode, set the loop-track tempo | none | documented |
| C7 | REC | Sampling mode; pressed again there, toggles AUTO and MANUAL start | none | documented |
| C8 | RESMPL | Resampling mode | none | documented |
| C9 | START/STOP | arm, start and stop a recording | none | documented |
| C10 | LOOP TR PLAY | start and stop Loop-Track Play | Start / Stop with MIDI Sync = EXT | documented |
| C11 | HOLD | hold an effect on a pad; HOLD + pad moves it | none | documented |
| C12 | GATE/TRIGGER, ONE SHOT/LOOP, NORMAL/REVERSE | per-pad play settings, on the last pad played | none | documented |
| C13 | START POINT, END POINT, POINT CLEAR | set or clear the pad's start and end points, with knob 1 or -1/NO, +1/YES | none | documented |
| C14 | DELETE/EXTRACT | Delete mode; pressed again, Extract mode | none | documented |
| C15 | TIME, TAP | change one pad's tempo live, by tapping or knob 1; TIME again cancels | none | documented |
| C16 | AUDIO IN | pass the line input through the effects; in Job mode, the memory-protect page | none | documented |
| C17 | LOOP REMIX, SLICE, TECH MOD, DIST/LO-FI, DELAY, FILTER, SCRATCH | effects, one at a time; the ribbon scrubs with SCRATCH on | none | documented |
| C18 | EFFECT CONTROL 1, 2; ribbon; VOLUME | effect amounts, data entry (knob 1), level | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: STANDBY/ON
    off --> init: BANK A, B and C held
    init --> play
    play --> loop_track: LOOP TR PLAY
    loop_track --> play: LOOP TR PLAY
    play --> sampling: REC
    play --> resample: RESMPL
    play --> delete: DELETE/EXTRACT
    delete --> extract: DELETE/EXTRACT
    play --> job: JOB
    job --> play: JOB or EXIT
    sampling --> play: EXIT or when done
    resample --> play: EXIT or when done
    delete --> play: EXIT or when done
    extract --> play: EXIT or when done
```

## States

### Play and power-on

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play` | the Pad-Play display (the manual doesn't show its text) | (home) | pad play, effects, per-pad settings (C12, C13), loop-track tempo; with protection on, setting changes are lost at power-off | documented |
| S2 | `loop-track` | as `play`, the loop pads running at one tempo | LOOP TR PLAY | loop pads now act as mutes; one-shot pads play normally | documented |
| S3 | `init` | `Init` | power-on: BANK A+BANK B+BANK C | nothing: the internal memory is initialised | documented (a diagram only) |

### Sampling and resampling

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S4 | `sampling.which-pad` | `Which Pad?` | REC | AUTO or MANUAL start (REC again); STEREO/MONO and GRADE | documented |
| S5 | `sampling.overwrite` | `Delete B-1?` (bank and pad) | REC, a pad | +1/YES overwrites, -1/NO keeps it | documented |
| S6 | `sampling.ready` | `Press Start` | REC, a pad | the trigger level (knob 2, AUTO) | documented |
| S7 | `sampling.waiting` | `Waiting` and the time left | REC, a pad, START/STOP | nothing: AUTO start waits for sound | documented |
| S8 | `sampling.recording` | `Recording` and the time left | REC, a pad, START/STOP, sound above the trigger level | nothing | documented |
| S9 | `resample.which-pad` | `Which Pad?` | RESMPL | nothing: resampling is always mono, STD grade | documented |
| S10 | `resample.ready` | not shown in the manual | RESMPL, a pad | nothing | documented; inferred (a separate page) |
| S11 | `resample.recording` | not shown in the manual | RESMPL, a pad, START/STOP | nothing: play the pads to record them | documented |

### Delete and extract

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S12 | `delete.which-pad` | not shown in the manual | DELETE/EXTRACT | the pad (bank first) | documented |
| S13 | `delete.confirm` | `Delete C-1?` (bank and pad) | DELETE/EXTRACT, a pad | +1/YES deletes | documented |
| S14 | `extract.which-pad` | not shown in the manual | DELETE/EXTRACT x2 | the pad | documented |
| S15 | `extract.confirm` | `Extrct B-1?` (bank and pad) | DELETE/EXTRACT x2, a pad | +1/YES trims the sample to its start and end points | documented |

### Job mode

Job mode is entered with all pads off. Most jobs leave Job mode by themselves when they finish; settings pages are
left with JOB or EXIT.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S16 | `job.menu` | not shown in the manual | JOB | nothing: the pads choose a job | documented |
| S17 | `job.scale` | not shown in the manual | JOB, SCALE | the sample to spread over the 8 pads at the steps of a major scale (not HI grade) | documented |
| S18 | `job.time-stretch` | not shown in the manual | JOB, TIME STRETCH | the master pad, then the slave pad rebuilt to the master's tempo | documented |
| S19 | `job.copy` | not shown in the manual | JOB, COPY | the source pad, then the destination (bank first) | documented |
| S20 | `job.pad-vol` | `Vol Pad?`, then `PadVol` and the value | JOB, PAD VOL | the pad, then its volume (-1/NO, +1/YES or knob 1) | documented |
| S21 | `job.save` | not shown in the manual | JOB, SAVE | volume save or wave export (SAVE again changes the type), the sample, the file number | documented |
| S22 | `job.load` | not shown in the manual | JOB, LOAD | volume load or sample load, the volume, the pad | documented |
| S23 | `job.card-delete` | not shown in the manual | JOB, DELETE | the file to delete from the card | documented |
| S24 | `job.card-format` | `Format Card` | JOB, DELETE, +1/YES x2 | nothing: formats the card | documented |
| S25 | `job.midi-sync` | `Sync` and `INT` or `EXT` | JOB, MIDI | INT or EXT | documented |
| S26 | `job.midi-channel` | `MIDICh` and the channel or `Off` | JOB, MIDI, MIDI | 1–16 or Off | documented; inferred (how it is reached from the Sync page) |
| S27 | `job.protect` | `Prtct` and `on` or `off` | JOB, AUDIO IN | memory protection | documented |

### Messages

| ID | Text | When | Tag |
|---|---|---|---|
| E1 | `Battry Low!` | batteries low; memory protection goes on and Job mode is refused until they are changed | documented |
| E2 | `Keep PwrOn` | writing to memory or the card; don't switch off | documented |
| E3 | `Memory Full!` | sample memory ran out while recording | documented |
| E4 | `Protct ed` | a write was refused because memory protection is on | documented |
| E5 | `Illgal Data!` | at power-on, stored data was found damaged | documented |
| E6 | `Buffer Full!`, `MIDI Err!` | MIDI receive problems | documented |
| E7 | `No Card!`, `No File!`, `Card Full!`, `Write Err!`, `Bad Card!`, `Format Err!`, `Bad File!` | card errors | documented |
| E8 | `Empty Pad!`, `Same Pad!`, `Illgal Grade` | an operation on the wrong pad or grade | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | STANDBY/ON | `play` | shows `YAMAHA SU200` first | none | documented |
| M2 | `off` | power-on: BANK A+BANK B+BANK C | `init` | | none | documented |
| M3 | `init` | wait | `play` | | none | documented |
| M4 | `play` | a pad | same | plays it | a Note On, notes 36–76 (white keys) on the receive channel | documented |
| M5 | `play` | LOOP TR PLAY | `loop-track` | | `FA` (Start) with MIDI Sync = EXT | documented |
| M6 | `loop-track` | LOOP TR PLAY | `play` | | `FC` (Stop) with MIDI Sync = EXT | documented |
| M7 | `play` | REC | `sampling.which-pad` | all pads off | none | documented |
| M8 | `sampling.which-pad` | REC | same | toggles AUTO and MANUAL start | none | documented |
| M9 | `sampling.which-pad` | a pad | `sampling.overwrite` | the pad holds a sample | none | documented |
| M10 | `sampling.which-pad` | a pad | `sampling.ready` | the pad is empty | none | documented |
| M11 | `sampling.overwrite` | +1/YES | `sampling.ready` | | none | documented |
| M12 | `sampling.overwrite` | -1/NO | `sampling.which-pad` | keeps the sample | none | documented; inferred (where it returns) |
| M13 | `sampling.ready` | START/STOP | `sampling.waiting` | AUTO start | none | documented |
| M14 | `sampling.ready` | START/STOP | `sampling.recording` | MANUAL start | none | documented |
| M15 | `sampling.waiting` | sound above the trigger level | `sampling.recording` | | none | documented |
| M16 | `sampling.recording` | START/STOP | `play` | the sample is kept on the pad | none | documented |
| M17 | `sampling.*` | EXIT | `play` | | none | documented |
| M18 | `play` | RESMPL | `resample.which-pad` | all pads off | none | documented |
| M19 | `resample.which-pad` | a pad | `resample.ready` | an empty pad, or a full one after +1/YES to `Delete C-1?` | none | documented |
| M20 | `resample.ready` | START/STOP | `resample.recording` | | none | documented |
| M21 | `resample.recording` | START/STOP | `play` | | none | documented |
| M22 | `resample.*` | EXIT | `play` | | none | documented |
| M23 | `play` | DELETE/EXTRACT | `delete.which-pad` | all pads off | none | documented |
| M24 | `delete.which-pad` | DELETE/EXTRACT | `extract.which-pad` | | none | documented |
| M25 | `extract.which-pad` | DELETE/EXTRACT | `delete.which-pad` | | none | documented |
| M26 | `delete.which-pad` | a pad | `delete.confirm` | | none | documented |
| M27 | `delete.confirm` | +1/YES | `play` | deletes the sample | none | documented |
| M28 | `extract.which-pad` | a pad | `extract.confirm` | | none | documented |
| M29 | `extract.confirm` | +1/YES | `play` | trims the sample | none | documented; inferred (where it ends) |
| M30 | `delete.*`, `extract.*` | EXIT | `play` | | none | documented |
| M31 | `play` | JOB | `job.menu` | all pads off; refused while `Battry Low!` | none | documented |
| M32 | `job.menu` | SCALE | `job.scale` | | none | documented |
| M33 | `job.menu` | TIME STRETCH | `job.time-stretch` | | none | documented |
| M34 | `job.menu` | COPY | `job.copy` | | none | documented |
| M35 | `job.menu` | PAD VOL | `job.pad-vol` | | none | documented |
| M36 | `job.menu` | SAVE | `job.save` | | none | documented |
| M37 | `job.menu` | LOAD | `job.load` | | none | documented |
| M38 | `job.menu` | DELETE | `job.card-delete` | | none | documented |
| M39 | `job.card-delete` | +1/YES x2 | `job.card-format` | | none | documented |
| M40 | `job.menu` | MIDI | `job.midi-sync` | | none | documented |
| M41 | `job.midi-sync` | MIDI | `job.midi-channel` | | none | inferred |
| M42 | `job.menu` | AUDIO IN | `job.protect` | | none | documented |
| M43 | `job.*` | JOB | `play` | | none | documented |
| M44 | `job.*` | EXIT | `play` | from a job's first page; deeper pages go back one step | none | documented; inferred (the levels) |
| M45 | `job.time-stretch`, `job.copy`, `job.save`, `job.load`, `job.card-delete`, `job.card-format` | finish the job | `play` | the job runs, then the unit leaves Job mode | none | documented |
| M46 | `job.scale` | choose the sample | `play` | the pads now play it as a scale | none | documented; inferred (where it ends) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Record a sample | `sampling.which-pad` | choose a pad, START/STOP, play the source, START/STOP | documented |
| T2 | Follow an external clock | `job.midi-sync` | set EXT; JOB; send clock and Start | documented |
| T3 | Set the MIDI channel | `job.midi-channel` | -1/NO, +1/YES; JOB | documented |
| T4 | Back up everything | `job.save` | volume save to a card | documented |
| T5 | Unlock writing | `job.protect` | set off | documented |
| T6 | Trim a loop to its points | `extract.which-pad` | choose the pad, +1/YES | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `init` | the internal memory is initialised; without a card backup the factory samples are gone | documented; inferred (what is lost) |
| K2 | `job.card-format` | formats the card | documented |
| K3 | `delete.confirm`, M27 | deletes a pad's sample from internal memory | documented |
| K4 | `extract.confirm`, M29 | cuts the sample permanently | documented |
| K5 | `sampling.overwrite`, M11 | the old sample is deleted | documented |
| K6 | `job.card-delete` | deletes a file from the card | documented |
| K7 | `job.time-stretch`, `job.copy`, `job.load` | overwrite a pad's sample | documented |

Whatever the page: never switch off while `Keep PwrOn` shows; it can damage the stored data (`Illgal Data!` at
the next start) (documented).

## Remote navigation

No. The only messages received are notes (pad presses in Pad-Play mode), clock, Start and Stop; nothing is sent back,
so a script can neither move between pages nor see where the unit is. EXIT pressed a few times always returns to
`play`, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | The text of the Pad-Play display and of the Job-mode pages the manual doesn't show |
| Q2 | Do MIDI notes choose a pad on the `Which Pad?` pages? |
| Q3 | How the MIDI Sync and MIDI channel pages are stepped between |
| Q4 | Whether any hidden page (version, test) exists: no firmware was read |


# Yamaha SU200: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | SU200 Owner's Manual (English) | © 2000; MIDI implementation chart version 1.0, 6 Oct 1999; 2,285,468 bytes, SHA-256 `10cd92d10372ebb6fea85a6ce7435ef3c495d8321e7090a8f58f8508734f35de` | [Yamaha's manual library](https://usa.yamaha.com/download/files/2075376) | specifications, MIDI, modes and pages, messages, memory initialise |
| D2 | SU200 Service Manual | not dated in the preview | [a copy on Scribd](https://www.scribd.com/document/272196764/YAMAHA-SU200-E-pdf); only its preview could be read | the board names and the disassembly list (DM, PN, VR boards, ribbon controller) |
| D3 | Intel Smart 5 Boot Block Flash Memory Family (2, 4, 8 Mbit), covering the E28F800B5-T/B70 and -T/B90 | order number 290599 | [a datasheet copy](https://manualmachine.com/intelcorporation/e28f800b5b70/3909884-datasheet) | IC16: density, package, boot block, speed |
| D4 | OKI MSM5118160D/DSL, 1,048,576-word × 16-bit DRAM | April 1999 | [a datasheet copy](https://dtsheet.com/model/2708439) | IC13: organisation, speed grade |
| D5 | Hitachi F-ZTAT H8/3039 series hardware manual, flash memory section | — | [ManualsLib](https://manualslib.com/manual/3371033/Hitachi-F-Ztat-H8-3039-Series.html?page=464) | how boot mode treats flash that is not blank on Hitachi's F-ZTAT parts |

Facts are paraphrased from these documents, not quoted. The H8S/2357 series hardware manual itself was not read.

## Firmware builds read

None. The firmware is in the CPU's on-chip flash; no image was read and none is known to be published.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a camera and a screwdriver | photographing both boards and reading the chip markings, including under the two Yamaha labels |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound's SU200 review](https://www.soundonsound.com/reviews/yamaha-su200) (Nov 2000) | the unit as a product; nothing on its internals |

We found no teardown, firmware dump or MIDI study of the SU200.
