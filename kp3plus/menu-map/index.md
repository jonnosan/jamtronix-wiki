# KP3+: menu map

The KP3+ shows its state on a **four-character display**, on the button LEDs, and as text scrolling over the 8×8 LEDs of the
touch pad. In normal use SHIFT and a PROGRAM MEMORY button opens one of eight menus, SHIFT and a SAMPLE BANK button opens
that sample's settings, and **SHIFT alone is the way out** of all of them, without saving. Buttons held at power-on open
a factory test program that the owner's manual doesn't mention; some of those pages overwrite your settings (H1, H2).

From Korg's [owner's manual](https://cdn.korg.com/us/support/download/files/f122899da1fd3f0c176b6936f161aa54.pdf) and the code of system version **1.04**. Every menu, page and power-on combination in the code is
here. **Little on this page has been watched on a unit**: the version display, the update mode and a calibration page (AUTO BPM + SAMPLING) were seen on 26 December 2026. The format is explained in
[the template](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/TEMPLATE/menu-map.md).

## Panel

Names as printed. "Remote" is what the same control sends and obeys with the factory MIDI settings; `n` is the global channel.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PROGRAM/BPM (knob) | turned: program, tempo, or the value of a menu page. Pressed: swaps program and BPM, or goes one level deeper in a menu | program: bank select + program change (`Bn 00`, `Bn 20`, `Cn`). Menu use: none | documented; code |
| C2 | SHIFT | held: second functions. Pressed while lit: leaves the menu or page, unsaved changes are dropped | none | documented; code |
| C3 | WRITE | stores to a program memory, or stores the settings of a menu | none | documented; code |
| C4 | TAP/RANGE | tempo by tapping, which also shows the BPM; in a menu, when lit, one level back. SHIFT+TAP/RANGE (ALIGN): sets the start of the bar | none | documented; code |
| C5 | AUTO BPM | tempo detection on and off | none | documented; code |
| C6 | PROGRAM MEMORY 1–8 | recall a memory. With SHIFT: CARD, LOAD, SAVE, MIDI FILTER, MESSAGE, PAD LED, USB, EXT.CTRL | none | documented; code |
| C7 | SAMPLE BANK A–D | play or stop a sample. With SHIFT (LOOP EDIT): its settings | notes 36, 37, 38, 39 | documented; code |
| C8 | SAMPLING | gets ready to sample the input. With SHIFT (RESAMPLING): the KP3+'s own output | none | documented; code |
| C9 | HOLD | keeps the effect on after the finger is lifted | CC 95 | documented; code |
| C10 | PAD MOTION | records and plays a finger movement, also with SHIFT (REVERSE) | none | documented; code |
| C11 | MUTE | mutes the input while held | none | documented; code |
| C12 | Touch pad | X, Y and touch; sample levels and menus' text | CC 12, 13 and 92 | documented |
| C13 | FX DEPTH, LEVEL | effect balance; level of the samples. SHIFT+LEVEL (FX RELEASE): how long the effect rings on | CC 94; CC 93 | documented |
| C14 | INPUT SELECT, INPUT VOLUME, CONNECTION | input and routing. No effect on the menus, but the factory tests read CONNECTION (SEND or DIRECT) | none | documented; code |

## Overview

```mermaid
stateDiagram-v2
    off --> play_program: power on
    off --> setup_auto_power_off: SHIFT held
    off --> service: other buttons held
    play_program --> play_bpm: press the knob
    play_bpm --> play_program: press the knob
    play --> write_memory: WRITE
    play --> sample_ready: SAMPLING
    sample_ready --> sample_recording: SAMPLE BANK A-D
    play --> edit: SHIFT and SAMPLE BANK A-D
    play --> card: SHIFT and 1
    play --> load: SHIFT and 2
    play --> save: SHIFT and 3
    play --> filter: SHIFT and 4
    play --> message: SHIFT and 5
    play --> padled: SHIFT and 6
    play --> usb: SHIFT and 7
    play --> control: SHIFT and 8
    card --> done: confirmed
    load --> done: confirmed
    save --> done: confirmed
```

SHIFT leads back to `play` from every box except `service` and `setup`. It is ignored while a sample is being recorded and while the card is at work.

## States

In every menu SHIFT is lit. TAP/RANGE is lit when there is a level to go back to, and WRITE blinks once something has been
changed that can be saved. Texts in quotation marks are the display's; capitals and small letters are mixed because of its segments.

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.program` | a program such as "FLt.1", PROG lit; its name scrolls over the pad if that is switched on | (home) | the program; with SHIFT held, the next category | documented; code |
| S2 | `play.bpm` | the tempo, BPM lit; "Ext" while an external clock sets it | PROGRAM/BPM press | the tempo in tenths; with SHIFT held, in whole steps | documented; code |
| S3 | `write.memory` | the program, WRITE and the PROGRAM MEMORY buttons blink, SHIFT lit | WRITE | which memory to overwrite | documented; code |
| S4 | `sample.ready` | a length in beats, "[ 4]"; SAMPLING lit and the SAMPLE BANK buttons ready | SAMPLING | length: 1, 2, 4, 8 or 16 | documented; code |
| S5 | `sample.resample-ready` | the same; the source is the KP3+'s output | SHIFT+SAMPLING | the same | documented; code |
| S6 | `sample.recording` | "rEc " | SAMPLING, SAMPLE BANK A–D | nothing | documented; code |
| S7 | `edit.start-point` | the start point of a loop, or "Shot" for a one-shot; the bank's button blinks, and 1–8 show the slices of a loop | SHIFT+SAMPLE BANK A–D | start point (knob), slices on or off (1–8), levels (touch pad) | documented; code |
| S8 | `edit.trigger` | "1. -.-", "2. -.G", "3. r.-" or "4. r.G" (r = reset, G = gate) | SHIFT+SAMPLE BANK A–D, PROGRAM/BPM press | how the button starts and stops the sample; a one-shot has only 3 and 4 | documented; code |
| S9 | `card.list` | "InFo", "FrEE", "ForM"; pad: Card Info?, Free Area?, Format? | SHIFT+1 | which | documented; code |
| S10 | `card.value` | a size | SHIFT+1, PROGRAM/BPM press | nothing | documented; code |
| S11 | `card.confirm` | " no " or " YES"; pad: Sure? | SHIFT+1, on ForM PROGRAM/BPM press | yes or no, starting at no | documented; code |
| S12 | `load.list` | "SMP.A" to "SMP.D", "Prog", "GLob", "ALL", "Snd.A" to "Snd.D" (a WAV or AIFF file into that bank) | SHIFT+2 | what to load | documented; code |
| S13 | `load.file` | a file number; "[--]" if there is none | SHIFT+2, PROGRAM/BPM press | which file | documented; code |
| S14 | `load.confirm` | " YES" or " no "; pad: Sure? | SHIFT+2, PROGRAM/BPM press, PROGRAM/BPM press | yes or no, **starting at yes** (H4) | documented; code |
| S15 | `save.list` | as `load.list` without "Snd"; a bank is listed only if it holds a sample | SHIFT+3 | what to save | documented; code (empty banks) |
| S16 | `save.file` | "- 1-" a new file, "[ 1]" one that will be overwritten, "[--]" can't be used | SHIFT+3, PROGRAM/BPM press | the file number | documented; code |
| S17 | `save.confirm` | " YES" or " no "; pad: Sure? | SHIFT+3, PROGRAM/BPM press, PROGRAM/BPM press | yes or no, **starting at yes** (H4) | documented; code |
| S18 | `done.busy` | "init", "LOAd" or "SAVE" | SHIFT+2, PROGRAM/BPM press, PROGRAM/BPM press, on YES PROGRAM/BPM press | nothing; no button works until it ends | code |
| S19 | `done.end` | "End " | SHIFT+2, PROGRAM/BPM press, PROGRAM/BPM press, on YES PROGRAM/BPM press, wait | nothing | documented; code |
| S20 | `done.error` | "CArd" no card, "Prct" write-protected, "FuLL", or "Err". Comes after `done.busy`; "CArd" and "Err" also straight after SHIFT+1, 2 or 3 | SHIFT+1 without a card | nothing | documented; code |
| S21 | `filter.list` | "CLOC", "Prog", "CC", "notE", "SYS.E" | SHIFT+4 | which | documented; code |
| S22 | `filter.value` | CLOC: "Int.", "EXt." or "Auto"; the others "DiS" or "EnA" | SHIFT+4, PROGRAM/BPM press | the value | documented; code |
| S23 | `message.list` | "GL.Ch", "SMP.A" to "SMP.D", "PAd.X", "PAd.Y", "PAd.t", "Fx.dP", "SLdr", "HoLD" | SHIFT+5 | which | documented; code |
| S24 | `message.value` | "Ch." and 1–16; a note name; "C." and a controller number; one step past 127: " oFF". The point lights if another control already uses the number | SHIFT+5, PROGRAM/BPM press | the value | documented; code (the off step) |
| S25 | `padled.list` | "Prog", "ILLu", "Scrl" | SHIFT+6 | which | documented; code |
| S26 | `padled.value` | Prog: off or on; ILLu: "oFF", "ChAr", "tYP.1" to "tYP.8", "tYP.C"; Scrl: "SLow", "Mid", "FASt" | SHIFT+6, PROGRAM/BPM press | the value | documented; code |
| S27 | `usb.drive` | "USb ", then "rdY " or "buSY"; pad: USB Mode | SHIFT+7 | nothing; the card is a drive on the computer | documented; code |
| S28 | `control.program` | "P." and a program number 1–128; pad: Ext.Ctrl Mode | SHIFT+8 | the program change to send; buttons, pad and knobs send MIDI | documented; code |
| S29 | `control.bpm` | the tempo | PROGRAM/BPM press, SHIFT+8 | the tempo, by the knob or TAP/RANGE | documented; code |
| S30 | `setup.auto-power-off` | "EnA" or "DiS" | power-on: SHIFT | switching itself off after four hours, on or off | documented; code |
| S31 | `service.update` | "IPL" | power-on: SAMPLING+SAMPLE BANK C+SAMPLE BANK D | nothing; waits for Korg's updater over USB | documented; code; measured 26 Dec 2026 |
| S32 | `service.tests` | the name of a test or of the control to move; "Er" and two digits after a failure. Nothing happens until CONNECTION is at SEND | power-on: TAP/RANGE+4 | the factory test program, see below | code |
| S33 | `service.version` | the system version, "1.04", once CONNECTION is at SEND | power-on: TAP/RANGE+SAMPLING | nothing | code; measured 26 Dec 2026 |
| S34 | `service.defaults` | "PrLd"; SAMPLE BANK D blinks, C is lit | power-on: 1+2+SAMPLING | D writes the factory defaults, C doesn't | code |
| S35 | `service.calibration-check` | "CAL1" to "CAL4", four pad LEDs lit at each; then "PASS" or "Err." | power-on: TAP/RANGE+8 | nothing is stored | code |
| S36 | `service.calibration` | "CAL1" to "CAL4" | power-on: 7+8+SAMPLING | the touch pad's calibration | code |
| S37 | `service.calibration-values` | "CAL1" to "CAL4", then numbers: A–D choose which | power-on: AUTO BPM+SAMPLING | the touch pad's calibration | code |
| S38 | `service.safe-to-switch-off` | "Poff" | power-on: 1+2+SAMPLING, SAMPLE BANK C | nothing; no button is read but the power button | code |
| S39 | `service.dsp-test` | a test of the DSP's memory | power-on: 1 | nothing | code |
| S40 | `service.dsp-thru` | "thru" | power-on: 2 | nothing | code |
| S41 | `service.led-patterns` | patterns on the LEDs | power-on: HOLD+SAMPLE BANK A+SAMPLE BANK B | the pattern, by the knob | code |

**PAD LED has a fourth page the knob can't reach**: "LooP" ("Looper Type", "tYP.1" or "tYP.2") is in the code's tables, but the
list stops before it. Its value is byte 22 of the global data, "reserved" in Korg's MIDI document. In this version it changes
nothing: every place that reads it is switched off. [code]

### The factory test program

Which combination is held decides where it starts and what it leaves out. All seven hold TAP/RANGE. **Set CONNECTION to SEND
first**: at DIRECT the tests don't begin and no key works. Test 14 ends when CONNECTION is moved to DIRECT, and test 15 works
only at DIRECT. [code; the KP3 [service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) says the same of that model]

| ID | Held with TAP/RANGE | Starts at test | Leaves out | Tag |
|---|---|---|---|---|
| V1 | 1 | 0 | 4, 13, 14 | code |
| V2 | 2 | 13 | - | code |
| V3 | 3 | 14 | - | code |
| V4 | 4 | 0 | 4 | code |
| V5 | 5 | 0 | 13 | code |
| V6 | 6 | 8 | - | code |
| V7 | 7 | 0 | 7 | code |

| ID | Test | What it wants | Tag |
|---|---|---|---|
| F1 | 0, 1, 2 | nothing: DSP registers, DSP memory, the checksum of the firmware | code |
| F2 | 3 | nothing: the settings memory, put back afterwards | code |
| F3 | 4 | cables from LINE OUT to LINE IN | code; inferred (the cables, from the KP3's [service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=8)) |
| F4 | 5 | a cable from MIDI OUT to MIDI IN | code |
| F5 | 6 | no card in the slot at the start, or it fails. "Cins": insert an SD card. "Cpul": take it out. **It writes to the card (H3)** | code |
| F6 | 7 | a USB host made for the test. "Upul" shows only on a retry after an error: unplug the cable | code; inferred (the host, from the KP3's [service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=8)) |
| F7 | 8 | look at the LEDs, then press each button as the display names it, with the power button and both positions of CONNECTION. SAMPLE BANK A–D don't move between tests here | code |
| F8 | 9 | "Enc0": the knob 30 steps each way, then "Good" | code |
| F9 | 10 | "FxdP", "SLdr": move FX DEPTH and LEVEL from end to end | code |
| F10 | 11, 12 | touch the pad where it lights. **12 stores a new calibration (H2)** | code |
| F11 | 13, 14 | "LvL ": level meter; pad and sound, until CONNECTION is moved to DIRECT | code |
| F12 | 15 | "PrLd". **The only way on is to write the factory defaults (H1)**: hold SAMPLE BANK A, press TAP/RANGE. To leave without, switch off | code |
| F13 | 16 | nothing: restarts into normal use | code |

Korg's [KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) describes the same program on the older KP3, with the cables, the error codes and most of these combinations.
It isn't the same in detail: what each combination leaves out differs, and its list of keys gives SAMPLE BANK A and B, and C and D, the
other way round from the KP3+'s code.

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `play.program` | **a card in the slot with a file `0.p3a` on it is loaded at once**: memories, settings and samples | none | documented; code |
| M2 | `play.program` | PROGRAM/BPM press | `play.bpm` | | none | documented; code |
| M3 | `play.bpm` | PROGRAM/BPM press | `play.program` | | none | documented; code |
| M4 | `play.program` | TAP/RANGE | `play.bpm` | not while AUTO BPM is on | none | documented; code |
| M5 | `play.program` | AUTO BPM | `play.bpm` | only while an external clock is followed | none | code |
| M6 | `play.*` | 1–8 | `play.program` | recalls that program memory, with its pad motion and HOLD state | none | documented; code |
| M7 | `play.*` | WRITE | `write.memory` | | none | documented; code |
| M8 | `write.memory` | 1–8 | `play.program` | stores: program, pad position, FX DEPTH, HOLD, pad motion. "wrt" shows while it does | none | documented; code |
| M9 | `write.memory` | WRITE | `play.*` | stores the FX RELEASE setting of this program, for every use of the program | none | documented; code |
| M10 | `write.memory` | SHIFT | `play.*` | stores nothing. Back to what was showing, program or BPM | none | documented; code |
| M11 | `write.memory`, `sample.ready`, `sample.resample-ready` | TAP/RANGE | `play.bpm` | leaves without storing | none | code |
| M12 | `play.*` | SAMPLING | `sample.ready` | | none | documented; code |
| M13 | `play.*` | SHIFT+SAMPLING | `sample.resample-ready` | | none | documented; code |
| M14 | `sample.ready`, `sample.resample-ready` | SAMPLE BANK A–D | `sample.recording` | **replaces that bank's sample** | none | documented; code |
| M15 | `sample.recording` | SAMPLE BANK A–D | `play.*` | the same button before the length is up: a one-shot | none | documented; code |
| M16 | `sample.recording` | wait | `play.*` | the length is up: a loop | none | documented; code |
| M17 | `sample.ready`, `sample.resample-ready` | SHIFT | `play.*` | | none | documented; code |
| M18 | `sample.ready`, `sample.resample-ready` | 1–8 | `play.program` | recalls that memory | none | code |
| M19 | `play.*` | SHIFT+SAMPLE BANK A–D | `edit.start-point` | only if that bank holds a sample. Opens the page used last, so it may be `edit.trigger`; after power-on it is this one | none | documented; code |
| M20 | `edit.start-point` | PROGRAM/BPM press | `edit.trigger` | | none | documented; code |
| M21 | `edit.trigger` | PROGRAM/BPM press | `edit.start-point` | | none | documented; code |
| M22 | `edit.*` | SAMPLE BANK A–D | same | another bank: its settings. The same bank: plays it. Touching the pad above a bank selects it too | none | documented; code |
| M23 | `edit.*` | SHIFT | `play.*` | the settings stay, for as long as the sample does | none | documented; code |
| M24 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+1 | `card.list` | a card in the slot, formatted or not; without one, M49 | none | documented (from `play.*`); code |
| M25 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+2 | `load.list` | a card that can be read; without one, M49 | none | documented (from `play.*`); code |
| M26 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+3 | `save.list` | the same. Write protection shows only after YES | none | documented (from `play.*`); code |
| M27 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+4 | `filter.list` | | none | documented (from `play.*`); code |
| M28 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+5 | `message.list` | | none | documented (from `play.*`); code |
| M29 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+6 | `padled.list` | | none | documented (from `play.*`); code |
| M30 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+7 | `usb.drive` | | none | documented (from `play.*`); code |
| M31 | `play.*` | SHIFT+8 | `control.=` | program or BPM, whichever was showing | none | documented; code |
| M32 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `done.end`, `done.error` | SHIFT+8 | `control.*` | the same | none | code |
| M33 | `card.list`, `load.list`, `save.list`, `filter.list`, `message.list`, `padled.list` | PROGRAM/BPM | same | chooses the line | none | documented; code |
| M34 | `card.list` | PROGRAM/BPM press | `card.value` | with InFo or FrEE showing | none | documented; code |
| M35 | `card.list` | on ForM PROGRAM/BPM press | `card.confirm` | | none | documented; code |
| M36 | `load.list` | PROGRAM/BPM press | `load.file` | | none | documented; code |
| M37 | `save.list` | PROGRAM/BPM press | `save.file` | | none | documented; code |
| M38 | `filter.list` | PROGRAM/BPM press | `filter.value` | the value of that line | none | documented; code |
| M39 | `message.list` | PROGRAM/BPM press | `message.value` | the value of that line | none | documented; code |
| M40 | `padled.list` | PROGRAM/BPM press | `padled.value` | the value of that line | none | documented; code |
| M41 | `load.file` | PROGRAM/BPM press | `load.confirm` | | none | documented; code |
| M42 | `save.file` | PROGRAM/BPM press | `save.confirm` | | none | documented; code |
| M43 | `card.confirm`, `load.confirm`, `save.confirm` | on YES PROGRAM/BPM press | `done.busy` | **formats, loads or saves** | none | documented; code |
| M44 | `card.confirm` | PROGRAM/BPM press | `card.list` | on no, where it starts | none | code |
| M45 | `load.confirm` | PROGRAM/BPM press | `load.file` | after turning to no | none | code |
| M46 | `save.confirm` | PROGRAM/BPM press | `save.file` | after turning to no | none | code |
| M47 | `done.busy` | wait | `done.end` | `done.error` if it fails | none | documented; code |
| M48 | `done.busy` | wait for a failure | `done.error` | | none | documented; code |
| M49 | `play.*`, `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*`, `usb.drive`, `control.*`, `done.end`, `done.error` | SHIFT+1 without a card | `done.error` | the same for SHIFT+2 and SHIFT+3, and for a card that can't be read | none | documented; code |
| M50 | `done.end`, `done.error` | SHIFT | `play.*` | | none | documented; code |
| M51 | `card.value`, `card.confirm` | TAP/RANGE | `card.list` | | none | documented; code |
| M52 | `load.file` | TAP/RANGE | `load.list` | | none | documented; code |
| M53 | `load.confirm` | TAP/RANGE | `load.file` | | none | documented; code |
| M54 | `save.file` | TAP/RANGE | `save.list` | | none | documented; code |
| M55 | `save.confirm` | TAP/RANGE | `save.file` | | none | documented; code |
| M56 | `filter.value` | TAP/RANGE | `filter.list` | keeps the change, not stored yet | none | documented; code |
| M57 | `message.value` | TAP/RANGE | `message.list` | the same | none | documented; code |
| M58 | `padled.value` | TAP/RANGE | `padled.list` | the same | none | documented; code |
| M59 | `filter.*`, `message.*`, `padled.*` | WRITE | `play.*` | stores every change. Does nothing if nothing was changed (WRITE isn't blinking) | none | documented; code |
| M60 | `card.*`, `load.*`, `save.*`, `filter.*`, `message.*`, `padled.*` | SHIFT | `play.*` | on letting go. Changes that weren't stored are dropped | none | documented; code |
| M61 | `message.*` | SAMPLE BANK A–D | same | sends that button's note, to test it. HOLD sends its controller | none | code |
| M62 | `usb.drive` | SHIFT | `play.*` | disconnect the drive on the computer first | none | documented; code |
| M63 | `control.program` | PROGRAM/BPM press | `control.bpm` | | none | documented; code |
| M64 | `control.program` | TAP/RANGE x3 | `control.bpm` | once the taps give a new tempo | none | code |
| M65 | `control.bpm` | PROGRAM/BPM press | `control.program` | | none | documented; code |
| M66 | `control.*` | SHIFT | `play.=` | | none | documented; code |
| M67 | `off` | power-on: SHIFT | `setup.auto-power-off` | | none | documented; code |
| M68 | `setup.auto-power-off` | WRITE | `play.program` | stores the choice and restarts | none | documented; code |
| M69 | `off` | power-on: SAMPLING+SAMPLE BANK C+SAMPLE BANK D | `service.update` | | none | documented; code; measured 26 Dec 2026 |
| M70 | `off` | power-on: TAP/RANGE+4 | `service.tests` | CONNECTION=SEND. From test 0; 1, 2, 3, 5, 6 or 7 in place of 4: see V1–V7 | none | code |
| M71 | `service.tests` | SAMPLE BANK D | same | the next test, up to 15. C: the start of this test, or from there the previous one, but not back below 8. B or TAP/RANGE: the next step. A: the previous step. Some tests ignore B and TAP/RANGE; the button test and tests 14 and 15 ignore all of these | none | code |
| M72 | `service.tests` | TAP/RANGE after "Er" | same | tries again; SAMPLE BANK A+TAP/RANGE goes on to the next test | none | code |
| M73 | `service.tests` | SAMPLE BANK A+TAP/RANGE at "PrLd" | `play.*` | CONNECTION=DIRECT. **Writes the factory defaults**, then restarts | none | code |
| M74 | `off` | power-on: TAP/RANGE+SAMPLING | `service.version` | CONNECTION=SEND | none | code; measured 26 Dec 2026 |
| M75 | `service.version` | SAMPLE BANK D | `play.program` | restarts | none | code |
| M76 | `off` | power-on: 1+2+SAMPLING | `service.defaults` | | none | code |
| M77 | `service.defaults` | SAMPLE BANK C | `service.safe-to-switch-off` | nothing is written | none | code |
| M78 | `service.defaults` | SAMPLE BANK D | `service.safe-to-switch-off` | **writes the factory defaults** | none | code |
| M79 | `off` | power-on: TAP/RANGE+8 | `service.calibration-check` | after "PASS", switch off; after "Err." TAP/RANGE starts again | none | code |
| M80 | `off` | power-on: 7+8+SAMPLING | `service.calibration` | | none | code |
| M81 | `service.calibration` | touch pad at the four places | `service.safe-to-switch-off` | **stores the calibration** | none | code |
| M82 | `off` | power-on: AUTO BPM+SAMPLING | `service.calibration-values` | stores the calibration too; switch off to leave | none | code |
| M83 | `off` | power-on: 1 | `service.dsp-test` | switch off to leave | none | code |
| M84 | `off` | power-on: 2 | `service.dsp-thru` | switch off to leave | none | code |
| M85 | `off` | power-on: HOLD+SAMPLE BANK A+SAMPLE BANK B | `service.led-patterns` | switch off to leave | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store the current effect in a memory | `write.memory` | press 1–8 | documented |
| T2 | Sample a loop | `sample.ready` | turn to the length in beats; press a SAMPLE BANK button on the beat and let it run out | documented |
| T3 | Sample a one-shot | `sample.ready` | press a SAMPLE BANK button, and the same one again to stop | documented |
| T4 | Make a bank play only while held | `edit.trigger` | turn to "2. -.G" or "4. r.G", SHIFT | documented |
| T5 | Cut slices out of a loop | `edit.start-point` | press 1–8 to switch them off and on, SHIFT | documented |
| T6 | Follow a MIDI clock | `filter.list` | on "CLOC": press the knob, turn to "EXt." or "Auto", WRITE | documented |
| T7 | Set the MIDI channel | `message.list` | on "GL.Ch": press the knob, turn, WRITE | documented |
| T8 | Stop a control from sending | `message.list` | turn to the control, press the knob, turn past 127 to " oFF", WRITE | code; documented (128 = off, in the MIDI document) |
| T9 | Keep everything on the card | `save.list` | turn to "ALL", press the knob, choose a number, press, press again at "YES"; wait for "End " | documented |
| T10 | Bring a WAV file in | `load.list` | turn to "Snd.A" to "Snd.D", press the knob, choose the file, press, press again at "YES" | documented |
| T11 | Switch the text over the pad off | `padled.list` | on "Prog": press the knob, turn, WRITE | documented |
| T12 | Stop it switching itself off | `setup.auto-power-off` | turn to "DiS", WRITE | documented |
| T13 | See the system version | `service.version` | set CONNECTION to SEND, read it; SAMPLE BANK D restarts | code |
| T14 | Calibrate the touch pad | `service.calibration` | touch the middle of the four lit LEDs each time, with something soft and narrow; switch off at "Poff" | code; inferred (how to touch it, from the KP3's [service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=11)) |

## Take care

Samples are lost at power-off; save them to a card first [documented].

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M73, M78 | all eight program memories, the MIDI and other settings and the FX RELEASE settings go back to factory values, and auto power-off is on again. **M78 also replaces the touch pad's calibration with a standard one.** No second question. Save "ALL" to a card first; the calibration isn't in that file | code; inferred (the file) |
| H2 | `service.calibration`, `service.calibration-values`, and test 12 of `service.tests` | the touch pad's calibration is replaced by the four places touched; a touch far from the right place isn't taken. TAP/RANGE+8 measures the same four places without storing | code |
| H3 | Test 6 of `service.tests` | overwrites the first 1,024 bytes of the SD card four times and then puts them back, **but not if any of the four fails** or the card is taken out: then the card may no longer be readable. Use an empty one | code |
| H4 | M43 | Format erases the card; Load replaces what is in memory; Save over "[ 1]" replaces the file. **Load and Save start at YES, so one press too many does it**; only Format starts at no | documented; code (where they start) |
| H5 | Switching on with a card in the slot | if it has a file `0.p3a`, that replaces the memories, the settings and the samples | documented |
| H6 | M14 | the bank's old sample is gone as soon as recording starts | documented; inferred (the moment) |
| H7 | M8 | overwrites the memory at once | documented |
| H8 | `service.update` | Korg's updater rewrites the firmware from here; switching off during that leaves a unit that doesn't start. Its update mode still opened after power was lost in the middle, and a new update put it right ([boot-and-firmware.md](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#firmware-update), UF8); in the last moment it may not (UF2) | documented; measured 27 Dec 2026; inferred (the last moment) |
| H9 | M62 | leaving while the computer is still writing can damage the files on the card | documented |

## Remote navigation

**No.** No message presses a button, opens a menu or reads the display [code]. What a script can do:

| ID | What | How | Tag |
|---|---|---|---|
| N1 | Choose a program | bank select and program change on the global channel, if the filter allows it. It picks the **effect program**, not one of the eight memories | documented; code |
| N2 | Play the pad, HOLD, FX DEPTH, LEVEL and the sample banks | the controllers and notes in the Panel table, if they haven't been changed | documented |
| N3 | Read and write the settings of the menus 4, 5 and 6 without opening them | the global data dump, see [midi-documented.md](https://wiki.jamtronix.com/kp3plus/midi-documented/index.md) | documented; measured 15 Dec 2026 (reading) |
| N4 | Read and write the eight memories | the program memory dump, the same page | documented; measured 15 Dec 2026 (reading) |
| N5 | Follow the factory tests | in `service.tests` the unit reports each test and result on MIDI OUT, see [midi-undocumented.md](https://wiki.jamtronix.com/kp3plus/midi-undocumented/index.md) | code |
| N6 | Where is it? | not answered, but a dump request fails with "irregular mode" (`28`) in USB mode and "irregular condition" (`29`) while sampling | documented |

**When lost, by hand:** press SHIFT. If nothing happens, wait until the card has finished, then switch off and on.

## Open questions

| ID | Question |
|---|---|
| Q1 | Most of this hasn't been watched on a unit, least of all the factory tests and what each shows. Seen: the update mode, the version page and that AUTO BPM+SAMPLING opens |
| Q2 | After a format, whether TAP/RANGE goes back to the list, as the manual says; in the code only SHIFT works on "End " |
| Q3 | When exactly a bank's old sample is lost (H6) |
