# Cyclone Analogic TT-606 "Drum Drone"

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Cyclone Analogic |
| I2 | Model(s) covered | the TT-606 (an analogue 606-style drum machine). Its sibling the TT-78 runs the same RezOSDrum OS family and uses the same SysEx framing with its own product byte, so parts may apply there [inferred] |
| I3 | Firmware studied | RezOSDrum v1.0 as running on the unit. **The firmware itself was not read**: everything here comes from the unit's MIDI traffic, Cyclone's editor app (Cyclone Studio 2.0) and its captured sessions |
| I4 | Units examined | one TT-606, 22–23 Nov 2026 and after: backups taken and restored over MIDI, notes checked by ear |
| I5 | Findings as of | 15 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the manual's RezOSDrum v1.0 chart, with one measured correction (RS/CP notes) | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the backup/restore SysEx protocol decoded and working without Cyclone's app: framing, packing, checksum, connect, TAP unlock, the pattern and track formats | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | **not studied** | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | **not studied** beyond what the manual says | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | patterns and tracks decoded; kits and settings passed through | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the panel, from the manual; what can be worked over MIDI instead; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **The whole backup and restore protocol**, run from a script with no Cyclone Studio: connect, request a backup,
   unlock, stream a restore; 597 of 597 packets acknowledged and the patterns confirmed on the machine
   [measured Nov 2026].
2. **The machine's own write protection is TAP held**: a restore is refused unless a button query sees the TAP bit
   [measured].
3. **The packet straight after the unlock is dropped** (Cyclone's own app loses pattern 1's fill this way), so a
   restore should start again from the first packet [measured].
4. **Track data in a restore is ignored**, even the unit's own unmodified backup; only patterns load [measured].
5. **The manual has RS and CP swapped**: note 37 plays the clap, 39 the rimshot [measured 22 Nov 2026].
6. **Backups carry the unit's serial number** in every packet, and a restore checks it; never share a backup file.

The framing, packing and pattern bit map were first worked out by
[rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT); what is ours is the connect and unlock
sequence, the restore behaviour, the track format and the corrections, each confirmed on a unit.

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# TT-606: documented MIDI implementation

What Cyclone Analogic document for RezOSDrum v1.0 (the manual's MIDI chapter and implementation chart), restated in
our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Cyclone Analogic, *TT-606 / TT-78 manual* (RezOSDrum v1.0) | Lesson 20 (MIDI, channels, filtering), the MIDI implementation chart (pp. 52–55), the rear panel |

Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Ports | DIN MIDI IN; DIN MIDI OUT that becomes THRU with a rear switch; no USB |
| V2 | Channels | IN and OUT channels set separately, 1–16 (FUNC + MIDI IN / MIDI OUT, then a step key); CLEAR instead of a channel ignores (or stops sending) notes and CCs. Clock and sync ignore the channel setting |
| V3 | Mode | 4 (Omni off, mono) |

## Messages

### Notes

| ID | Voice | Note (manual) |
|---|---|---|
| N1 | BD | 36 |
| N2 | SD | 38 |
| N3 | LT / HT | 43 / 48 |
| N4 | CY | 51 |
| N5 | OH / CH / CH+OH | 46 / 42 / 44 |
| N6 | RS / CP | 37 / 39 (but see D1) |

Velocity 1–111 is a normal hit, 112–127 an accent; sent as 64 (normal) and 127 (accent).

### Control changes (received; the "tone" ones also sent)

| ID | CCs | Function |
|---|---|---|
| C1 | 16 / 17 / 18 | auto-fill interval (0/1/2/4/8/16) / flam time / shuffle |
| C2 | 20, 28, 36, 44, 52–53, 60, 68, 76, 84 | each voice's tone (BD, SD, LT, HT, CY decay and pitch, OH, CH, RS, CP) |
| C3 | per voice, after its tone CC | "nuance" shape (0–31), nuance amount, gate/mute; CY, OH, CH also an instrument select |

### Other messages

| ID | Message | Detail |
|---|---|---|
| O1 | Clock | sent and received; it always follows incoming clock |
| O2 | Start / Stop / Continue | received; Start and Stop sent |
| O3 | Program change, SPP, Song Select | not recognised: it can't be cued to a bar |
| O4 | SysEx | pattern backup and restore, and firmware updates (the format isn't documented: see [midi-undocumented.md](midi-undocumented.md)) |

## Where the unit differs from the documents

| ID | Topic | What the unit does | Tag |
|---|---|---|---|
| D1 | **RS and CP notes** | swapped against the chart: **37 plays the clap, 39 the rimshot**, and it sends them that way too | measured 22 Nov 2026 |
| D2 | RS / CP tone CCs | 76 is the rimshot and 84 the clap, as the chart says: not swapped, unlike the notes | measured 12 Dec 2026 |
| D3 | HT tone | the chart labels CC 44 "LT Tone" a second time; it is HT | documented (error); measured 12 Dec 2026 |
| D4 | **Clock when idle** | when it receives no clock it **sends its own continuously, even when stopped**. Don't merge its MIDI OUT into another clock source's path | measured |
| D5 | Clock inside SysEx | because of D4, its SysEx replies arrive with clock bytes (`F8`) interleaved, which a reader must strip (MIDI allows real-time bytes inside SysEx) | measured |
| D6 | Rear switch | must be on OUT, not THRU, for the unit's SysEx replies to reach a computer | measured |


# TT-606: undocumented MIDI (the backup and restore protocol)

Cyclone document that SysEx carries backups, restores and updates, but not the format. This is the protocol as
captured from Cyclone Studio 2.0 talking to a TT-606 through a logging relay, then reimplemented and run against the
unit. The framing, 6-bit packing and pattern bit map were first decoded by
[rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) [reported]; every row below was confirmed
on a unit [measured, Nov 2026] unless tagged otherwise.

> **Backups carry the unit's serial number** in every packet, and a restore is checked against it. Never publish
> or share a backup file. Nothing in this repo contains one.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | Framing `F0 00 01 7A <product> <cmd> <packed payload> F7`; the TT-606's product byte is `08` | measured; reported (first decoded by [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools)) |
| X2 | A backup can be **requested** directly, with no Cyclone Studio, after a connect sequence | measured |
| X3 | A restore is refused unless **TAP is held**, which the host checks with a button query | measured |
| X4 | The first packet after the unlock is **dropped**; restart the stream from packet 0 | measured |
| X5 | Patterns restore; **track sections are ignored**, in any mode, even from an untouched backup | measured |
| X6 | The track format is decoded (records the generator writes match the unit's own byte for byte) | measured |

## Messages

### Framing and packing

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Header | `F0 00 01 7A` (Cyclone Analogic), product (`08` = TT-606; `00` is a wildcard in discovery), command | measured |
| F2 | Packing | every 2 payload bytes travel as 3: the low 6 bits of each, then one byte holding both high-bit pairs (`(b1 >> 6) << 2 \| (b0 >> 6)`) | measured; reported |
| F3 | Backup packet | command `14`; decoded payload = **serial (4 bytes)**, section, index, data; the last byte is a checksum = the sum of everything after the serial, mod 256 | measured |

### Commands

| ID | Command | Direction | Use |
|---|---|---|---|
| K1 | `13` (product `00`) | host → unit | keep-alive, sent every few moments. The app's code calls it "thru bypass" (value `41`); we call it the discovery ping: `F0 00 01 7A 00 13 3F 3F 0F 3F 3F 0F 00 00 00 00 00 00 01 00 01 F7` |
| K2 | `10` (product `00`) | host → unit | connect: `F0 00 01 7A 00 10 3F 3F 0F 3F 3F 0F 00 00 00 F7`; the unit answers with its device info (its serial, then `FF FF FF FF`, …) |
| K3 | `13` | host → unit | **backup request**: payload `FF FF FF FF <serial> 01 00 00 00` |
| K4 | `13` | host → unit | **button query**: payload `<serial> <serial> 40 00`. **Don't vary the `40`**: `42` in the same message is what the app's code calls a reboot request, sent before a firmware update; never tried |
| K5 | `11` | unit → host | replies. To a button query: `14 B3` until TAP is held, then `13 40 00 00 40 …` (bit `0x40` = TAP) |
| K6 | `14` | both | backup packets (F3): the unit sends them for a backup, the host for a restore; the unit acks each restore packet with `14 B3` |

### Sequences

**Backup** [measured]:

| ID | Step |
|---|---|
| B1 | MIDI Stop; discovery pings (K1) and connect (K2) until the device info comes back; then a few seconds more of pings |
| B2 | Send the backup request (K3) |
| B3 | Collect `14` packets until one with section 127 (the end) |

The result is more complete than Cyclone Studio's own backup, which can drop a packet.

**Restore** [measured]:

| ID | Step |
|---|---|
| R1 | Connect as B1, then **settle: several seconds of discovery pings**. Without them the unit never answers the button query, however long TAP is held |
| R2 | Check the unit's serial matches the backup's |
| R3 | Unlock: repeat rounds of (discovery ping, the file's first packet, a button query) until a reply shows the TAP bit. The person at the unit holds TAP throughout. Packets streamed without the unlock are ignored |
| R4 | Stream every packet from the **first** again (the packet right after the unlock is dropped), each followed by its wire time (31,250 baud, 10 bits a byte) plus 20 ms. Each is acked `14 B3` |

### Backup contents

The decoded contents of a backup — the sections, the pattern packet and step word, and the track-section layout — are in [file-formats.md](file-formats.md). The framing, packing and the restore sequence above are the transport that carries them.

## How it was found

Cyclone Studio 2.0 (Mac, run under Rosetta) was put through a logging MIDI relay while it backed up and restored
the unit; the connect, settle and unlock steps were read off the log. A script then did the same without the app,
and the unit confirmed each step (acks, patterns playing). Pattern bytes were checked by restoring generated
patterns and listening.

## Open questions

| ID | Question |
|---|---|
| Q1 | The pattern flags byte (`00`/`20`/`40`/`80`): colour or time scale? |
| Q2 | The undecoded sections (kits, settings) |
| Q3 | A way to load tracks over MIDI (a different command, or none) |
| Q4 | The firmware-update messages |


# TT-606: hardware

**Not studied.** No firmware image was read and the unit has not been opened, so there is no CPU, chip list or
memory map here yet.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voices | analogue 606-style: BD, SD, LT, HT, CY, OH, CH, RS, CP | documented |
| H2 | Outputs | a mono main output; an amplified stereo headphone jack; 3.5 mm per-voice (or submix) outputs, each removing its voice from the main mix when plugged | documented |
| H3 | Memory | 64 patterns (4 pages × 16), 1–64 steps each with a fill; 9 tracks of up to 240 bars; kits | documented |
| H4 | MIDI | DIN IN; DIN OUT/THRU (rear switch) | documented |

## Chips

Not identified.

## Memory map

Not determined.

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | Cyclone Analogic, TT-606 / TT-78 manual | H1–H4 |

Details in [sources.md](sources.md).


# TT-606: boot and firmware

**Not studied beyond the manual.** No firmware image was read.

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | OS | RezOSDrum (v1.0 on the unit examined) | documented; measured |
| F2 | Distribution | updates travel as SysEx (the manual's MIDI chart) | documented |

## Boot sequence

Not studied.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | SysEx over MIDI | documented |
| U2 | Protection | the restore path is guarded by TAP held (see [midi-undocumented.md](midi-undocumented.md)). For an update the maker's program asks for TAP held while the unit is switched on, checks for it, then sends a message its code calls a reboot request; never tried | measured (restore); code (Cyclone Studio 2.0) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's format and the CPU |


# TT-606: file and filesystem formats

What a TT-606 backup contains, decoded from captures and confirmed on a unit. The backup/restore **transport** —
the SysEx framing, the 6-bit packing, the connect/unlock/restore sequence and the commands — is in
[midi-undocumented.md](midi-undocumented.md); below is the data those packets carry. The pattern bit map and the
framing were first decoded by [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) [reported].

> **A backup carries the unit's serial number** in every packet, and a restore is checked against it. Never
> publish or share a backup file. Nothing in this repo contains one.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory (type not yet mapped; [hardware.md](hardware.md)) | 64 patterns (4 pages × 16), each 1–64 steps with a fill; 9 tracks of up to 240 bars; kits and settings | the backup/restore SysEx protocol ([midi-undocumented.md](midi-undocumented.md)) | documented (what it holds); measured (the backup format) |

There is no removable media and no filesystem exposed to the user: user data leaves the unit only as a
serial-numbered SysEx backup, whose decoded structure is below.

## Formats

The backup's sections, and the layout of a pattern and a track within it:

| ID | Sections | Contents | Tag |
|---|---|---|---|
| S1 | 0–3 | patterns 1–64, sixteen per section (one per coloured page). A pattern is 2 × pages packets: its 16-step pages, then its fill's pages | measured |
| S2 | 100–108 | the nine tracks | measured |
| S3 | 127 | the end of the backup | measured |
| S4 | others | settings, kits and so on: not decoded, passed through | — |

**A pattern packet's data** [measured]:

| ID | Bytes | Contents |
|---|---|---|
| P1 | 0 | pages << 5 \| sequence |
| P2 | 1–4 | `01 FE <step count> <flags>` (`01 FF …` = never written). The flags byte takes `00`/`20`/`40`/`80`, meaning unknown |
| P3 | 5–68 | 16 steps × 4 bytes |
| P4 | 69 | checksum |

**A step** is a 32-bit little-endian word. Each voice has two state bits (00 off, 01 hit, 10 flam, 11 roll) and an
accent bit; the cymbal's accent sits apart because byte 3 is full [measured; reported (map: [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools))]:

| ID | Byte | Bits |
|---|---|---|
| W1 | 0 | BD 0–1 state, 2 accent; SD 3–4, 5 |
| W2 | 1 | LT 8–9, 10; HT 11–12, 13 |
| W3 | 2 | RS 16–17, 18; CP 19–20, 21; CY accent 22 |
| W4 | 3 | CH 24–25, 26; OH 27–28, 29; CY state 30–31 |

**A track section** is one record per 16-bar page: `00 FF <total bars>`, then per bar `<slot − 1, + 0x80 for the
fill> FF 01` (`FF FF 01` = an empty bar); up to 240 bars. A page whose content has odd length ends with the usual
checksum, an even one with `00 00`; pages past the end of the track are `00` plus (section + index − 1). For an
empty track's first page the unit has written both the checksum and checksum − 1 for identical content, so that
byte isn't strictly checked [measured: generated records match the unit's own]. **But the unit ignores track
sections on restore** (X5): tracks have to be entered on the panel.



# TT-606: menu map

The TT-606 has no screen. The **MODE switch** picks one of four modes, START/STOP runs or stops it, and what a button
does depends on both. On top of that sit menus opened with FUNC or TIME plus a second button, where the sixteen step
buttons become the choices.

Covers RezOSDrum v1.0. The map has every mode, menu and key combination in the manual (version 0.9.9, which names v1.0
as the current OS). **Almost every row is from the manual and hasn't been seen on a unit**; the exception is holding TAP
for a restore. `code (app)` means read from Cyclone Studio 2.0, the maker's backup and update program for computers; the
unit's own firmware was not read. The manual is shared with the TT-78 and mostly doesn't separate the two. What it says
is only for the TT-78 (two instruments on one switch position, violet steps) is left out.

The format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

No button or switch can be worked over MIDI. Where a setting has a message of its own, see Remote navigation.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | four positions: TRACK WRITE, TRACK PLAY, PATTERN PLAY, PATTERN WRITE | none | documented |
| C2 | TRACK/INSTRUMENT | positions 1–9: BD, SD, LT, HT, CY, OH, CH, RS, CP. In the Track modes, stopped: track 1–9 | none | documented |
| C3 | START/STOP | runs and stops the sequencer | `FA` starts, `FC` stops, `FB` continues | documented |
| C4 | 1–16 | patterns, steps or bars, depending on the mode; the choices of a menu. Hold a low one and press a high one to select a range | none | documented |
| C5 | FUNC | held, with another button: opens the function printed under that button. Pressed in a menu: leaves it, and in KITS and CLIPS that also **applies** what you were trying out | none | documented |
| C6 | FUNC+(5–16) | the functions printed under the step buttons: 5 LED, 6 LENGTH, 7 MUTATE, 8 CLIPS, 9 MIX, 10 KITS, 11 NUANCE, 12 INST, 13 COPY, 14 PASTE, 15 MIDI IN, 16 MIDI OUT | none | documented |
| C7 | TIME | held: time scale and shuffle. With FLAM, FILL or TAP: flam time, auto-fill, tap tempo | none | documented |
| C8 | CLEAR | means something else in almost every state: erase, mute, cancel, switch off, or no channel (see Moves) | none | documented |
| C9 | ACCENT, FLAM, ROLL | writing: edit that property of the steps. Playing: add it while held | none | documented |
| C10 | PAGE | next page of 16 patterns, steps or bars (12 steps with a triplet time scale). Its colour is the page: red 1, yellow 2, green 3, blue 4. In the Track modes PAGE+(1–16) jumps to a page | none | documented |
| C11 | FILL | writing: edit the fill. Playing: play the fill next. Track Write: the selected bars play their fill | none | documented |
| C12 | TAP | writing: enter a step. Playing: play the instrument. Track Write: swap the two views. Held: allows a restore | none | documented; measured Nov 2026 (the restore) |
| C13 | TONE | the tone of the instrument on C2 (FUNC+TONE: the cymbal's tuning; its CC had no audible effect on a unit). In a menu it sets that menu's value instead | CC, one per voice; see N5 | documented; measured 12 Dec 2026 (the cymbal CC) |
| C14 | TEMPO | tempo; does nothing while the unit follows an incoming MIDI clock | MIDI clock replaces it | documented |
| C15 | ACCENT, level and VOLUME knobs | accent strength, levels, output volume; no effect on the state | none | documented |
| C16 | Rear OUT/THRU switch | must be at OUT for the unit's own messages to leave it | none | documented; measured Nov 2026 |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped: power on
    off --> bootloader: power on, TAP held
    stopped --> running_pattern_play: START
    stopped --> running_pattern_write: START
    stopped --> running_track_play: START
    stopped --> running_track_write: START
    running_pattern_play --> running_pattern_write: turn MODE
    running_pattern_write --> running_pattern_play: turn MODE
    running_pattern_write --> edit: ACCENT, FLAM, ROLL, FILL
    edit --> running_pattern_write: same button again
    running_pattern_write --> menu_clips: FUNC+CLIPS
    stopped --> stopped_track_select: TAP in Track Write
    stopped --> menu: FUNC+button
    running --> menu: FUNC+button
    stopped --> time: TIME
    running --> time: TIME
    stopped --> restore: computer, TAP held
```

Which START you get depends on the MODE switch. START/STOP leads back to `stopped`; FUNC leads back out of a menu.

## States

"Stopped" and "running" matter most in PATTERN WRITE: stopped, the buttons are **patterns**; running, they are the
**steps** of one instrument. Stopped, PATTERN PLAY and PATTERN WRITE show the same thing, and only the MODE switch tells
them apart [inferred: the manual describes one pattern display for both].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.pattern-play` | switch at PATTERN PLAY. A page of patterns: the selected one blinks brightly, filled ones are dim, empty ones dark; PAGE in the page's colour | (home) | which pattern or range plays; copy, paste, clear, colour and time scale all work here | documented |
| S2 | `stopped.pattern-write` | switch at PATTERN WRITE. The same page of patterns | MODE=PATTERN WRITE | the same, and which pattern will be written | documented; inferred (the same display) |
| S3 | `stopped.track-play` | switch at TRACK PLAY. The track's bars, each in the colour of its pattern | MODE=TRACK PLAY | the track (C2); a range of bars to loop | documented |
| S4 | `stopped.track-write` | switch at TRACK WRITE. Track View: the same bars; an empty track shows only bar 1. FILL is lit if the selected bars play their fill | MODE=TRACK WRITE | the track (C2); the bars to change; their fill. Giving a pattern to a bar past the end **lengthens** the track | documented |
| S5 | `stopped.track-select` | switch at TRACK WRITE. Pattern Selection view: a page of patterns, as S1 | MODE=TRACK WRITE, TAP | the pattern for the selected bars | documented |
| S6 | `running.pattern-play` | the patterns, with the playing one marked | START/STOP | which pattern or range plays; live accent, flam, roll, mutes and extra hits, none of them stored | documented; inferred (what is shown) |
| S7 | `running.pattern-write` | the steps of **one instrument**, the one on C2, with a light running along them. PAGE now shows the page of **steps** (1–16, 17–32 …; 12 to a page with a triplet time scale) | MODE=PATTERN WRITE, START/STOP | the instrument; its steps, by button or TAP | documented |
| S8 | `running.track-play` | the bars of the track. The track repeats | MODE=TRACK PLAY, START/STOP | a range of bars to loop; live effects. C2 now only picks an instrument, **not the track** | documented |
| S9 | `running.track-write` | not described | MODE=TRACK WRITE, START/STOP | not described; looping a range of bars is said to work in both Track modes | inferred |
| S10 | `running.track-select` | a page of patterns; the selected one loops so you can hear it | MODE=TRACK WRITE, TAP, START/STOP | the pattern for the selected bars | documented |
| S11 | `edit.accent` | ACCENT **lit**. Steps without an accent are orange, accented ones red | MODE=PATTERN WRITE, START/STOP, ACCENT | accents of the selected instrument; pressing a dark step adds an accented one | documented |
| S12 | `edit.flam` | FLAM lit. Plain steps orange, flammed ones in another colour, which isn't named | MODE=PATTERN WRITE, START/STOP, FLAM | flams of the selected instrument. A step can't have both flam and roll | documented |
| S13 | `edit.roll` | ROLL lit. Plain steps orange, rolled ones in another colour, which isn't named | MODE=PATTERN WRITE, START/STOP, ROLL | rolls (the step plays twice) | documented |
| S14 | `edit.global-accent` | ACCENT **flashing** | MODE=PATTERN WRITE, START/STOP, FUNC+ACCENT | steps where every instrument that plays is accented | documented |
| S15 | `edit.fill` | FILL blinking, from the start of the next bar | MODE=PATTERN WRITE, START/STOP, FILL | the fill's steps, edited like the pattern's; length and time scale are shared with the pattern | documented |
| S16 | `menu.mix` | 1–9 for the nine instruments: bright orange = heard, dim = muted, a white blink when it plays | FUNC+MIX | mutes, for all modes; 16 changes to `menu.trigger` | documented |
| S17 | `menu.trigger` | not described | FUNC+MIX, 16 | nothing; 1–9 play the instruments | documented |
| S18 | `menu.kits` | which of the 16 slots hold a kit | FUNC+KITS | the kit: tone, timbre and nuance of every instrument | documented |
| S19 | `menu.nuance` | all sixteen buttons lit: 1–5 cyan (saw), 6–10 green (triangle), 11–15 purple (square), 16 white (random) | FUNC+NUANCE | a slow automatic change of the selected instrument's tone: shape and speed by button (two neighbours of one colour together = a speed between), depth with TONE (middle = none) | documented |
| S20 | `menu.inst` | the timbres of the selected instrument: the current one bright, the others dim | FUNC+INST | timbre of the cymbal and hi-hats; no others have a choice | documented |
| S21 | `menu.midi-in` | the current channel bright; **all dim = no channel** | FUNC+MIDI IN | receive channel 1–16 for notes and CCs, or none (CLEAR) | documented |
| S22 | `menu.midi-out` | the same | FUNC+MIDI OUT | send channel 1–16 for notes and CCs, or none (CLEAR) | documented |
| S23 | `menu.pattern-colour` | 1–13 in thirteen colours | FUNC+LED | the colour of the selected patterns; CLEAR = follow the system colour | documented |
| S24 | `menu.system-colour` | the step buttons in different colours | MODE=TRACK PLAY, FUNC+LED | the colour of the panel's LEDs (red at first) | documented |
| S25 | `menu.pattern-length` | the pattern's steps lit in blue; PAGE for the rest | MODE=PATTERN WRITE, START/STOP, FUNC+LENGTH | the last step: 1–64, or 1–48 with a triplet time scale | documented |
| S26 | `menu.track-length` | not described | MODE=TRACK WRITE, FUNC+LENGTH | the last bar, 1–240; **cuts off the bars after it** | documented |
| S27 | `menu.clips` | the instrument's 16 clips: filled dim yellow, empty dim red; bright red just after saving. The unit stays on one pattern while this is open | MODE=PATTERN WRITE, START/STOP, FUNC+CLIPS | a stored rhythm for the selected instrument; turn C2 to choose for another one | documented |
| S28 | `time.held` | 1–4 the time scale, the current one bright; 9–16 the shuffle, the current one bright. Only while TIME is held | hold TIME | time scale (1/16, 1/32, 1/8 triplet, 1/16 triplet), per pattern; shuffle for everything, finer with TONE | documented |
| S29 | `time.flam-time` | the step buttons as a scale, 10–160 ms | TIME+FLAM | the gap between the two hits of a flam, for everything; finer with TONE | documented |
| S30 | `time.auto-fill` | the choices dim; FILL flashes while auto-fill is on | TIME+FILL | a fill every 1, 2, 4, 8 or 16 bars; CLEAR = off. Described for the Pattern modes only | documented |
| S31 | `restore` | TAP and PAGE lit red in the app's picture | remote: restore while TAP is held | a computer overwrites the patterns | measured Nov 2026 (the restore); code (app) (the LEDs) |
| S32 | `bootloader` | in the app's pictures of an update, PAGE blue, then a step button blue as well | power-on: TAP | a computer installs the firmware | code (app) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.*` | whatever MODE is at. The LEDs fade in; **red with white blinks = v1.0** | none | documented (the LEDs); inferred (stopped) |
| M2 | `stopped.*` | MODE=PATTERN PLAY | `stopped.pattern-play` | | none | documented; inferred (from the pattern view, where it isn't described) |
| M3 | `stopped.*` | MODE=PATTERN WRITE | `stopped.pattern-write` | | none | documented; inferred (from the pattern view, where it isn't described) |
| M4 | `stopped.*` | MODE=TRACK PLAY | `stopped.track-play` | | none | documented; inferred (from the pattern view, where it isn't described) |
| M5 | `stopped.pattern-play`, `stopped.pattern-write`, `stopped.track-play` | MODE=TRACK WRITE | `stopped.track-write` | | none | documented |
| M6 | `stopped.pattern-play`, `stopped.pattern-write`, `stopped.track-play`, `stopped.track-select` | START/STOP | `running.=` | | `FA` | documented |
| M7 | `stopped.track-write` | START/STOP | `running.track-write` | | `FA` | inferred |
| M8 | `running.*` | START/STOP | `stopped.=` | | `FC` | documented |
| M9 | `edit.*` | START/STOP | `stopped.pattern-write` | | `FC` | inferred |
| M10 | `running.pattern-write` | MODE=PATTERN PLAY | `running.pattern-play` | **keeps running**; the way to pick another pattern without stopping | none | documented; inferred (the use) |
| M11 | `running.pattern-play` | MODE=PATTERN WRITE | `running.pattern-write` | keeps running | none | documented |
| M12 | `running.pattern-write` | ACCENT | `edit.accent` | pressed and released | none | documented |
| M13 | `running.pattern-write` | FLAM | `edit.flam` | pressed and released | none | documented |
| M14 | `running.pattern-write` | ROLL | `edit.roll` | pressed and released | none | documented |
| M74 | `edit.accent` | FLAM | `edit.flam` | straight from one to the other, as in the manual's worked example; the other pairs presumably work too | none | documented |
| M15 | `running.pattern-write` | FUNC+ACCENT | `edit.global-accent` | | none | documented |
| M16 | `running.pattern-write` | FILL | `edit.fill` | at the start of the next bar, not at once | none | documented |
| M17 | `edit.accent`, `edit.global-accent` | ACCENT | `running.pattern-write` | FUNC does it too, from `edit.global-accent` | none | documented |
| M18 | `edit.flam` | FLAM | `running.pattern-write` | | none | documented |
| M19 | `edit.roll` | ROLL | `running.pattern-write` | | none | documented |
| M20 | `edit.fill` | FILL | `running.pattern-write` | | none | documented |
| M21 | `running.pattern-write` | ACCENT+(1–16) | same | the quick way: changes that step's accent without opening `edit.accent`. FLAM and ROLL work the same, and TAP in place of the step button | none | documented |
| M22 | `running.pattern-write`, `edit.fill` | TAP | same | enters the instrument at the step now playing | none | documented |
| M72 | `edit.accent`, `edit.flam`, `edit.roll` | TAP | same | as pressing the step now playing: changes the accent, flam or roll of a step that is on, or adds a step that has it | none | documented |
| M73 | `running.pattern-write` | hold CLEAR+TAP | same | **replaces** the instrument's steps: all the old ones go, and only what you tap stays | none | documented |
| M23 | `running.pattern-write`, `edit.*` | hold CLEAR | same | **erases** the instrument's steps as the light passes them; while editing accent, flam or roll, only that property | none | documented |
| M24 | `edit.accent`, `edit.flam`, `edit.roll` | hold a step 2 s | same | clears the step altogether | none | documented |
| M25 | `running.pattern-write`, `edit.fill` | FUNC+FILL 2 s | same | **copies the pattern over its fill** | none | documented (from the pattern); inferred (from the fill) |
| M26 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play` | CLEAR+(1–16) | same | **erases** that pattern, or with two buttons a range: 16 silent steps | none | documented |
| M27 | `running.pattern-play`, `running.track-play` | CLEAR | same | mutes the selected instrument while held; with TAP, your taps replace its steps for as long as you hold it. Nothing is stored | none | documented |
| M28 | `stopped.pattern-play`, `stopped.pattern-write`, `stopped.track-play`, `running.pattern-play`, `running.track-play` | TAP | same | plays the selected instrument; held, it repeats, at a rate set with TONE | none | documented |
| M29 | `running.pattern-play`, `running.track-play` | ACCENT | same | adds accents to the selected instrument while held; with FUNC, to all of them. FLAM and ROLL work the same. Nothing is stored | none | documented |
| M30 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play` | FILL | same | running: the fill plays once, next | none | documented |
| M31 | `stopped.track-write` | TAP | `stopped.track-select` | select the bars first | none | documented |
| M32 | `stopped.track-select` | TAP | `stopped.track-write` | **writes the selected pattern into the selected bars**. No way to cancel is given | none | documented |
| M33 | `running.track-select` | TAP | `running.track-write` | the same | none | inferred |
| M34 | `stopped.track-write` | FILL | same | the selected bars play their fill; again, presumably, stops that | none | documented; inferred (again) |
| M35 | `stopped.track-write` | CLEAR | same | **makes the selected bars silent**. The manual's summary has CLEAR alone; its lesson has CLEAR+(1–16), as for patterns | none | documented (two versions) |
| M36 | `stopped.pattern-play`, `stopped.pattern-write`, `stopped.track-write`, `running.pattern-play`, `running.pattern-write` | FUNC+COPY | same | copies the selected patterns with their fills, or the selected instrument's steps (`running.pattern-write`), or the selected bars (Track Write) | none | documented |
| M37 | `stopped.pattern-play`, `stopped.pattern-write`, `stopped.track-write`, `running.pattern-play`, `running.pattern-write` | FUNC+PASTE | same | **overwrites** the selected patterns and their fills, the selected instrument, or the selected bars | none | documented |
| M38 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play`, `running.pattern-write` | FUNC+MUTATE | same | **changes the stored pattern** a little, in a way you can't choose; in `running.pattern-write`, only the selected instrument | none | documented; inferred (stored) |
| M39 | `stopped.*`, `running.*`, `edit.*` | PAGE | same | next page; what it pages is different in each state | none | documented |
| M40 | `stopped.*`, `running.*`, `edit.*` | TIME+TAP | same | tap tempo, three taps or more; a single tap shifts the start of the pattern to that moment. Moving TEMPO takes over again | MIDI clock | documented; inferred (from `edit.*`) |
| M41 | `stopped.*`, `running.*`, `edit.*` | FUNC+MIX | `menu.mix` | | none | documented; inferred (from `edit.*`) |
| M42 | `menu.mix` | 16 | `menu.trigger` | | none | documented |
| M43 | `menu.mix` | CLEAR | same | unmutes everything; again: back to the mutes you had | none | documented |
| M44 | `stopped.*`, `running.*`, `edit.*` | FUNC+KITS | `menu.kits` | | none | documented; inferred (from `edit.*`) |
| M45 | `stopped.*`, `running.*`, `edit.*` | FUNC+NUANCE | `menu.nuance` | | none | documented; inferred (from `edit.*`) |
| M46 | `stopped.*`, `running.*`, `edit.*` | FUNC+INST | `menu.inst` | | none | documented; inferred (from `edit.*`) |
| M47 | `stopped.*`, `running.*`, `edit.*` | FUNC+MIDI IN | `menu.midi-in` | | none | documented; inferred (from `edit.*`) |
| M48 | `stopped.*`, `running.*`, `edit.*` | FUNC+MIDI OUT | `menu.midi-out` | | none | documented; inferred (from `edit.*`) |
| M49 | `stopped.pattern-play`, `stopped.pattern-write`, `running.pattern-play` | FUNC+LED | `menu.pattern-colour` | select the patterns first | none | documented |
| M50 | `stopped.track-play`, `stopped.track-write`, `running.track-play`, `running.track-write` | FUNC+LED | `menu.system-colour` | | none | documented |
| M51 | `running.pattern-write` | FUNC+LENGTH | `menu.pattern-length` | the manual's summary lists it for a running sequencer only; one lesson reads as if it works stopped too | none | documented |
| M52 | `stopped.track-write` | FUNC+LENGTH | `menu.track-length` | | none | documented |
| M53 | `running.pattern-write` | FUNC+CLIPS | `menu.clips` | | none | documented |
| M54 | `menu.mix`, `menu.trigger`, `menu.nuance`, `menu.inst`, `menu.midi-in`, `menu.midi-out`, `menu.pattern-colour`, `menu.system-colour`, `menu.pattern-length`, `menu.track-length` | FUNC | back | the change is already made | none | documented; inferred (that nothing is left to apply) |
| M55 | `menu.kits`, `menu.clips` | FUNC | back | **applies the kit or clip you last tried** | none | documented |
| M56 | `menu.kits`, `menu.clips` | CLEAR | back | applies nothing | none | documented |
| M57 | `menu.kits`, `menu.clips` | hold a slot 2 s | same | **saves over that slot**; it turns bright red | none | documented |
| M58 | `menu.kits` | CLEAR+(1–16) 2 s | same | **erases** that kit. CLEAR alone leaves the menu, so it presumably acts when let go | none | documented; inferred (when CLEAR acts) |
| M59 | `menu.nuance` | CLEAR | same | nuance off for this instrument; held 2 s, off for all of them, and CLEAR flashes | none | documented |
| M60 | `menu.midi-in`, `menu.midi-out` | CLEAR | same | no channel: notes and CCs are ignored, or not sent. Clock, Start and Stop still work | none | documented |
| M61 | `menu.pattern-length` | hold a step 2 s | same | lengthens the pattern and repeats its content into the new steps; a short press leaves them empty | none | documented |
| M62 | `menu.track-length` | (1–16) | same | sets the last bar; **everything after it is deleted** | none | documented |
| M63 | `stopped.*`, `running.*`, `edit.*` | hold TIME | `time.held` | | none | documented; inferred (from `edit.*`) |
| M64 | `time.held`, `time.flam-time` | release TIME | back | | none | documented |
| M65 | `time.held` | (1–4) | same | the time scale. Pattern modes only; stopped, at once; **running, hold it 2 s** | none | documented |
| M66 | `stopped.*`, `running.*`, `edit.*` | TIME+FLAM | `time.flam-time` | | CC 17 sets the value | documented; inferred (from `edit.*`) |
| M67 | `stopped.*`, `running.*`, `edit.*` | TIME+FILL | `time.auto-fill` | stays open when TIME is released | CC 16 sets the value | documented; inferred (from `edit.*`; that it stays open, since FUNC is what leaves it) |
| M68 | `time.auto-fill` | FUNC | back | | none | documented |
| M69 | `stopped.*` | remote: restore while TAP is held | `restore` | hold TAP **before** the computer starts, until it has seen it | a sequence; see [midi-undocumented.md](midi-undocumented.md) | measured Nov 2026 |
| M70 | `off` | power-on: TAP | `bootloader` | the app asks for TAP with the unit on, then says to switch off and on with TAP **held throughout the installation**, until it says to let go; if it fails, it says to keep holding | none | code (app) |
| M71 | `bootloader` | power-off | `off` | not during an update | none | inferred |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern, or several in a row | `stopped.pattern-play` | PAGE to the colour, press the pattern, or hold the first and press the last; START/STOP | documented |
| T2 | Write a pattern | `stopped.pattern-write` | pick the pattern, CLEAR+(its button) if it must be empty, START/STOP, pick an instrument with C2, press steps or TAP along | documented |
| T3 | Write a fill | `edit.fill` | wait for FILL to blink, press steps; FUNC+FILL 2 s beforehand starts it as a copy of the pattern | documented |
| T4 | Double a pattern's length with its content | `menu.pattern-length` | PAGE if needed, hold the new last step for 2 s, FUNC | documented |
| T5 | Join patterns into one | `stopped.pattern-play` | select the range, FUNC+COPY, select **one** pattern, FUNC+PASTE. At most 64 steps (48 for triplets); colour and time scale come from the first | documented |
| T6 | Write a track | `stopped.track-write` | pick the track with C2, select bars (bars past the end make the track longer), TAP, PAGE to the colour, press the pattern, TAP; then the next bars. FILL on the bars that need it | documented; measured Nov 2026 (bars entered by hand came out in a backup) |
| T7 | Clear a track | `menu.track-length` | PAGE to page 1, press 1, FUNC. Bar 1 stays | documented |
| T8 | Play another track | `stopped.track-play` | stop first: while a track plays, C2 doesn't change it. Turn C2, START/STOP | documented |
| T9 | Loop part of a track | `running.track-play` | hold the first bar, press the last | documented |
| T10 | Store the sound as a kit | `menu.kits` | hold a slot 2 s until it is bright red, FUNC | documented |
| T11 | Set the MIDI channel | `menu.midi-in` | press 1–16, FUNC. The default is 1, in and out | documented |
| T12 | See which OS it has | `off` | switch on and watch the LEDs (M1). Cyclone Studio also shows the version | documented; code (app) |
| T13 | Copy patterns to a second unit | `stopped.pattern-play` | cables both ways, FUNC+COPY on one, FUNC+PASTE on the other. The manual names only patterns 1–16 as the source | documented |
| T14 | Back up the unit | `stopped.pattern-play` | nothing to press: the request comes from the computer. Rear switch at OUT | measured Nov 2026 |

## Take care

The manual mentions no confirmation and no undo. Holding a button for 2 seconds is the only guard, and most of these
don't need it.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M26 | erases a pattern with no question. It works in **PATTERN PLAY too**, though the manual calls that mode safe from editing. CLEAR is also the live mute there, so pressing a pattern while muting looks like the same key press | documented; inferred (the mix-up) |
| H2 | M23 | in `running.pattern-write` the same CLEAR erases instead of muting. Check the MODE switch before muting live | documented |
| H3 | M25, M37, M38, M73 | overwrite what is stored: the fill, the paste target with its fill, the pattern, the instrument's steps | documented |
| H4 | M32, M33, M35, M62 | overwrite, silence or delete bars of the track. A restore can't bring them back (H7), so they must be entered again by hand | documented; measured Nov 2026 (the restore) |
| H5 | M55, M57, M58 | FUNC, which just leaves every other menu, here applies the kit or clip last tried; holding a slot saves over it | documented |
| H6 | `restore` | overwrites the patterns in memory. The manual says everything is replaced | documented; measured Nov 2026 (patterns) |
| H7 | Restoring tracks | the unit takes the patterns and **ignores the tracks**, in any mode, even from its own backup | measured Nov 2026 |
| H8 | `bootloader` | for firmware updates only. What an interrupted update leaves behind isn't known | code (app); inferred |
| H9 | A muted voice | mutes hold in all modes, so a silent voice may only be muted: FUNC+MIX shows it. A plug in its own output socket silences it in the main mix too | documented |
| H10 | No MIDI channel set (M60) | the unit ignores notes and CCs but still follows clock, so it looks alive | documented |
| H11 | The button query over SysEx ([midi-undocumented.md](midi-undocumented.md), K4) | **don't try other values in it to look for more buttons**: `40` is the query, `41` switches the MIDI thru, and `42` in the same message is the app's reboot request | code (app) |

## Remote navigation

**No.** Nothing is known that presses a button, turns the MODE switch or reads the LEDs. The unit can be asked about one
button: a query from the computer reports whether TAP is held [measured Nov 2026;
[midi-undocumented.md](midi-undocumented.md), K4]. So a script must ask a person what MODE is at. Much of what the menus
set can be done without them, though:

| ID | Instead of | Over MIDI | Tag |
|---|---|---|---|
| N1 | START/STOP | `FA`, `FC`, `FB`, clock is always followed. The manual names no mode they don't work in. It can't be sent to a bar: Song Position is ignored | documented |
| N2 | TAP in the play modes, `menu.trigger` | notes, in all four modes, velocity 112 and up for an accent (one lesson says above 112). They only sound: nothing is written into a pattern. **37 is the clap and 39 the rimshot**, not as the manual has it | documented; measured 22 Nov 2026 (37 and 39) |
| N3 | `time.auto-fill` | CC 16: 0 (off), 1, 2, 4, 8 or 16 bars | documented |
| N4 | `time.flam-time`, shuffle in `time.held` | CC 17; CC 18 | documented |
| N5 | TONE; `menu.nuance`; `menu.inst` | each voice's CCs for tone, nuance shape and amount, and timbre: [midi-documented.md](midi-documented.md), C2 and C3 | documented; measured 12 Dec 2026 (CC 53, the cymbal's tuning, did nothing audible) |
| N6 | `menu.mix` | a gate/mute CC for each voice, BD to CP: 25, 33, 41, 49, 57, 65, 73, 81, 89. Whether it moves the same mutes as the menu isn't stated | documented |
| N7 | Copying patterns out, writing patterns | backup (no hands needed) and restore (TAP held by a person) | measured Nov 2026 |
| N8 | Picking a pattern, track, mode or kit; the MIDI channels | **nothing**: program change and song select are ignored | documented |

**For a script or a guide**, to know the state from what a person can see:

| ID | Rule | Tag |
|---|---|---|
| N9 | Ask for the MODE switch first, then whether a light runs along the steps | inferred |
| N10 | **A flashing FILL means two things**: editing the fill (PATTERN WRITE), or auto-fill is on | documented |
| N11 | ACCENT lit = one instrument's accents; ACCENT flashing = the global ones | documented |
| N12 | PAGE's colour is a page of patterns in stopped Pattern modes, of bars in the Track modes, and of steps in `running.pattern-write` | documented |
| N13 | **When lost**: press START/STOP until it stops, and set MODE to PATTERN PLAY. In a menu, press FUNC first, but CLEAR in `menu.kits` and `menu.clips` | inferred |
| N14 | Without an incoming clock the unit sends its own, even when stopped, so clock at its MIDI OUT doesn't mean it is running | measured Nov 2026 |

## Open questions

| ID | Question |
|---|---|
| Q1 | No LED, menu or key combination here has been checked on a unit, apart from TAP held for a restore; the manual is the only source for S1–S30 |
| Q2 | **Power-on keys are unconfirmed.** TAP for a firmware update comes from Cyclone Studio and has never been tried; what the LEDs do before the update starts isn't known. No other power-on key, factory reset or test mode is documented, and none has been looked for |
| Q3 | Once the app sees TAP held it also sends the unit a message its code calls a reboot request [code (app)]. It then waits for silence from the unit before asking for it to be switched on again, so it may be that the unit stops by itself |
| Q4 | Turning MODE **while running** between a Pattern and a Track position. The manual only says that the two Pattern positions can be swapped while running, and has you stop before choosing Track Play |
| Q5 | Turning MODE, or pressing START/STOP, with a menu or an `edit` state open; opening one menu from another, or from an `edit` state; FILL together with ACCENT, FLAM or ROLL |
| Q6 | What START does in Track View, what it shows (S9), and what TAP does there |
| Q7 | Whether a newly chosen pattern starts at once or at the end of the bar |
| Q8 | The colours of flam and roll steps, and of PAGE for track pages 5–15 |
| Q9 | Whether CLEAR alone or CLEAR+(1–16) clears bars (M35), and what pressing 16 again does in `menu.trigger` |
| Q10 | Whether the **answer** to the button query shows other buttons in its other bits, which would make part of the panel readable. The app looks at TAP's bit only. Don't vary the query (H11) |
| Q11 | The manual says patterns and tracks are kept without power, but not when an edit is written, and so whether switching off straight after one loses it |
| Q12 | What the panel does after a restore ends, and whether TAP may be let go once the transfer is running |


# TT-606: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | Cyclone Analogic, *TT-606 / TT-78 manual* | RezOSDrum v1.0 | Cyclone Analogic | the documented MIDI implementation, the hardware |

## Firmware builds read

None. Cyclone Studio 2.0 (the Mac app) was run and its MIDI traffic logged, and its update code was read.

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | A logging MIDI relay (our own Python) | capturing Cyclone Studio's backup and restore sessions |
| T2 | Our own Python | the reimplemented backup, restore, pattern and track codecs; every "measured" row |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [baskooiker/rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) | the first decoding of the backup format: the 6-bit packing, packet layout and the pattern step bit map |
