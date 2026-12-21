# Korg electribe 2 (electribe and electribe sampler, 2014)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the 2014 **electribe** (often called "electribe 2"; files are named `electribe2`) and the **electribe sampler** (same body, adds sampling). Not the older ER-1, EA-1, EMX-1 or ESX-1 |
| I3 | Firmware studied | **none read by us.** The deep work on this unit is other people's: [bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe), [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe), [KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe) and [vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re). This folder restates Korg's documents and points at that work |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Korg's MIDI Implementation (rev. 1.00) restated: notes, CCs, pattern change, the SysEx dump set, clock | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not studied by us; what others have added is listed | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | chips as reported by others; no memory map of our own | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update files and their format, as others decoded them; recovery | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the SD-card files and the dump sizes; layouts decoded by others | [file-formats.md](file-formats.md) |
| S6 | Menu map | the edit menu, utilities and global pages, from Korg's manuals; no remote navigation on stock firmware | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **This unit is thoroughly opened up by others**: a patch set with a plugin VM and an emulator of the real 2.02 code ([BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe), [altstrument](https://altstrument.org/firmware/korg-electribe-2/blech-gelumpe)), the sampler patch [Hacktribe](https://github.com/bangcorrupt/hacktribe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/hacktribe)) and an open replacement firmware, [Freetribe](https://github.com/bangcorrupt/freetribe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/freetribe)) | reported |
| F2 | Main CPU a **TI AM1802 (ARM926)**, DSP an **Analog Devices Blackfin ADSP-BF523** | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| F3 | The update file `SYSTEM.VSB` is a 0x100-byte header and a 0x200000-byte application image, **not encrypted**; the header names the model, so the sampler's firmware loads on the synth | reported ([Hacktribe wiki](https://github.com/bangcorrupt/hacktribe/wiki/how-to), [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)) |
| F4 | Korg documents the whole stock SysEx set: identity, a Korg search-device reply, pattern and global dumps and requests, pattern write, and status replies, under `F0 42 3g 00 01 23` | documented |
| F5 | A **remote panel exists, but only on patched units**: [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) presses buttons, turns knobs and reads the display over BLECH's SysEx | reported |
| F6 | No stock test or service mode is known; no service manual or schematic is public | inferred (searched 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Korg electribe 2: documented MIDI implementation

What Korg documents, restated in our own words. Nothing here was tried on a unit.

## Sources

Korg's **electribe MIDI Implementation, revision 1.00** (9 Jan 2015), the owner's manual and the Parameter Guide
(details in [sources.md](sources.md)). The electribe sampler has its own MIDI Implementation; this page follows the
synth's.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | MIDI IN and OUT on 3.5 mm TRS jacks with adapter cables to 5-pin DIN; USB-MIDI (Korg offers a USB-MIDI driver) | documented |
| C2 | Channel | one global channel, 1–16 (GLOBAL MIDI CH.) | documented |
| C3 | SysEx header | `F0 42 3g 00 01 23` (g = global channel); `23` is the electribe's product byte. The sampler's own document gives its header | documented |
| C4 | Data packing | 8-bit data sent 7 bytes per 8: a leading byte carries the seven top bits | documented |
| C5 | Filters | RECEIVE and SEND FILTER: Off (everything), Short (no notes or CCs), Short+Program (no program change either) | documented |

## Messages

### Channel messages (sent and received)

| ID | Message | Function | Tag |
|---|---|---|---|
| N1 | Note on / off | play the selected part; note off is sent with velocity 64 | documented |
| N2 | CC 7, 10 | amp level, pan | documented |
| N3 | CC 71, 72, 73, 74 | filter resonance, EG decay/release, EG attack, filter cutoff | documented |
| N4 | CC 80, 81, 82, 83 | osc pitch, glide, osc edit, filter EG intensity | documented |
| N5 | CC 85, 86, 87 | modulation depth, speed, insert FX edit | documented |
| N6 | CC 102, 103 | master FX X, Y | documented |
| N7 | CC 104, 105, 106 | insert FX on/off, MFX send on/off, master FX on/off | documented |
| N8 | Bank select (CC 0 / CC 32) + program change | pattern select: patterns 1–127 = MSB 0, LSB 0, PC 1–127; 128–250 = MSB 0, LSB 1, PC 1–121 | documented |
| N9 | CC 120, 121, 123 | all sound off, reset controllers, all notes off (received) | documented |

### System real-time

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Clock `F8` | sent only with CLOCK MODE = Internal; followed in Auto or External | documented |
| R2 | Start, Continue, Stop | sent and received | documented |
| R3 | Active Sensing | sent | documented |
| R4 | Song Position Pointer | not listed either way | documented |

### SysEx

| ID | Function ID | Message | Direction | Tag |
|---|---|---|---|---|
| X1 | `7E … 06 01` / `06 02` | identity request / reply (family `23 01`, member `00 00`, version bytes) | received / sent | documented |
| X2 | `F0 42 50 00` / `50 01` | Korg search-device request / reply (echoes an ID byte, returns family and version) | received / sent | documented |
| X3 | `10` | current pattern dump request → `40` | received | documented |
| X4 | `1C` | one pattern dump request (by number) → `4C` | received | documented |
| X5 | `0E` | global data dump request → `51` | received | documented |
| X6 | `11` | write the current pattern to memory | received | documented |
| X7 | `40`, `4C`, `51` | current pattern / one pattern / global dumps | both | documented |
| X8 | `21`, `22`, `23`, `24`, `26` | write completed, write error, load completed, load error, data format error | sent | documented |

A pattern is 16,384 bytes (18,725 on the wire); the globals 256 bytes (293 on the wire) (documented).

## Where the unit differs from the documents

Nothing measured by us. Stock firmware takes no NRPN or pitch bend (documented); others report that extended MIDI
and NRPN come only with patched firmware ([Hacktribe](https://github.com/bangcorrupt/hacktribe)); see [midi-undocumented.md](midi-undocumented.md).


# Korg electribe 2: undocumented MIDI

**We have read no firmware for this device.** The undocumented MIDI known so far comes from other people's patched
firmware, not from the stock image.

## Summary

- Stock firmware: Korg's implementation looks complete for what it offers (documented); nobody we found reports
  hidden stock messages.
- Against the usual targets, stock: **test mode**: none known; **screen read** and **button press**: none known.
- Patched firmware adds both: [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe) carries a SysEx channel that
  [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) uses to press buttons, turn knobs, read the display and
  read or write `SYSTEM.VSB` (reported). [Hacktribe](https://github.com/bangcorrupt/hacktribe) adds extended MIDI and
  NRPN on the sampler (reported).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | BLECH SysEx channel | remote panel: buttons, knobs, display read, firmware file read/write; **patched units only** | reported ([EliasTX09/e2-remote](https://github.com/EliasTX09/e2-remote), [altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-remote)) |
| U2 | Hacktribe's extended MIDI | NRPN and more MIDI control on the sampler; **patched units only** | reported ([bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe/wiki)) |

## How it was found

Not by us: from the projects linked above and [altstrument](https://altstrument.org/devices/korg-electribe-2)'s catalogue.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the stock firmware accept anything beyond Korg's list? A public Ghidra project ([vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re)) is the place to start |
| Q2 | Is there a stock test or service mode? |


# Korg electribe 2: hardware

All chip facts here are other people's; we have not opened a unit or read an image.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Texas Instruments AM1802 (ARM926EJ-S) | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H2 | DSP | Analog Devices Blackfin ADSP-BF523 | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H3 | Voices, parts | 24 voices, 16 parts, 250 patterns | documented |
| H4 | Storage | SD/SDHC card for patterns, audio export and updates | documented |
| H5 | Audio | stereo out (two 1/4" jacks, mono on L alone), headphones, an audio input | documented |
| H6 | Sync | SYNC IN / OUT (3.5 mm, 5 V pulses, 1 or 2 steps per pulse) | documented |
| H7 | Power | 9 V DC or six AA cells | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | TI AM1802 | main CPU | DDR at `0xC0000000` | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| P2 | ADSP-BF523 | DSP | — | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |

## Memory map

No map of our own. The open replacement firmware [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)
and the [Hacktribe wiki](https://github.com/bangcorrupt/hacktribe/wiki) carry the board support and memory layout;
JTAG recovery loads code into DDR at `0xC0000000` (reported).

## Sources

No schematic or service manual is public that we found. The facts are from the projects linked above
([sources.md](sources.md)).


# Korg electribe 2: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Official releases: **electribe System Updater 1.19** (synth) and **electribe sampler 2.02**, both 21 Jul 2016, installed from the SD card; units on 1.18 / sampler 1.15 or older go through the intermediate version first | documented ([synth](https://www.korg.com/us/support/download/software/0/367/3218/), [sampler](https://www.korg.com/us/support/download/software/0/368/2579/)) |
| B2 | `SYSTEM.VSB` = a 0x100-byte header + a 0x200000-byte application image; `BOOT.VSB` holds the AIS boot loader | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| B3 | The image is **not encrypted**: Hacktribe is a bsdiff patch over the raw file, checked by SHA-256 | reported ([Hacktribe how-to](https://github.com/bangcorrupt/hacktribe/wiki/how-to)) |
| B4 | The header selects the model; changing it lets the sampler's firmware run on the synth | reported ([bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts)) |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | No power-on key combination is documented by Korg; don't touch the panel while it starts | documented |
| K2 | With BLECH installed, **EXIT held at power-on** boots without the patches | reported ([KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe)) |
| K3 | Others have dual-boot `SYSTEM.VSB` and a USB-boot protocol, mostly tried in simulation | reported ([sk0ll0-dot/Digitribe-Electribe-2-REBORN](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN)) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | DATA UTILITY > SOFTWARE UPDATE runs the update file copied from Korg's site into the card's KORG folder | documented |
| U2 | A failed write can leave the unit unbootable; recovery is by JTAG (OpenOCD), loading code into DDR | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |

### Alternative firmware and tools

From [altstrument's catalogue](https://altstrument.org/devices/korg-electribe-2) (its [data](https://github.com/philmillman/altstrument)), 20 Dec 2026:

| ID | Entry | Type, status | What | Tag |
|---|---|---|---|---|
| AF1 | [BLECH + GELUMPE](https://github.com/KuhlerBuhler/kuhlers-gelumpe) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/blech-gelumpe)) | firmware, active | patch set for sampler 2.02 (a smaller set for the synth): a plugin VM, a Doom port; GELUMPE = patcher, an emulator that boots the real 2.02 ARM code, editors | reported |
| AF2 | [Hacktribe](https://github.com/bangcorrupt/hacktribe) ([wiki](https://github.com/bangcorrupt/hacktribe/wiki), [altstrument](https://altstrument.org/firmware/korg-electribe-2/hacktribe)) | firmware, archived | bsdiff patch to sampler 2.02: sampling, oscillators, FX, extended MIDI and NRPN | reported |
| AF3 | [Freetribe](https://github.com/bangcorrupt/freetribe) ([docs](https://bangcorrupt.github.io/freetribe-docs/), [altstrument](https://altstrument.org/firmware/korg-electribe-2/freetribe)) | firmware, archived | open replacement firmware and API (developer stage) | reported |
| AF4 | [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-remote)) | tool, active | browser remote panel for BLECH units | reported |
| AF5 | [Electribe 2 Pattern Change](https://github.com/gallegherplus/e2-pattern-change) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2-pattern-change)) | tool, active | pattern select by bank select + program change | reported |
| AF6 | [e2s-tools](https://github.com/g-battaglia/e2s-tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/e2s-tools)) | tool, active | library + CLI for sampler libraries, patterns, SysEx dumps | reported |
| AF7 | [Electribe Tools](https://github.com/konsumer/electribe_tools) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/electribe-tools)) | tool, dormant | split and rebuild an all-patterns file | reported |
| AF8 | [Elfer](https://github.com/maks/elfer) ([altstrument](https://altstrument.org/firmware/korg-electribe-2/elfer)) | tool, archived | tracker-style pattern editor over USB MIDI | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Is there a stock test or service mode, by keys or by SysEx? |
| Q2 | What the update header's fields are beyond the model byte (see the projects above) |


# Korg electribe 2: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](boot-and-firmware.md); the SysEx dumps
are in [midi-documented.md](midi-documented.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory | 250 patterns and the global settings | the panel; SysEx dumps | documented |
| M2 | SD/SDHC card (`KORG/electribe/`) | exported patterns, all-pattern files, audio exports, event recordings, the update file | DATA UTILITY | documented |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Pattern (`.e2pat`; SysEx `40`/`4C`) | 16,384 bytes: 16 parts' sounds and sequences, motion sequences, tempo, length, beat | documented (size, contents) |
| F2 | All patterns (`.e2allpat`) | every pattern plus the globals in one file | documented |
| F3 | Globals (SysEx `51`) | 256 bytes | documented |
| F4 | Event recording (`.e2ev`) | a performance across patterns | documented |
| F5 | Audio export | WAV per part, optionally an Ableton Live set (`.als`, plus a Lite set when more than 8 parts play) | documented |
| F6 | Sampler library and patterns | decoded by others: [g-battaglia/e2s-tools](https://github.com/g-battaglia/e2s-tools), [konsumer/electribe_tools](https://github.com/konsumer/electribe_tools), [untergeekDE/electribe2-docs](https://github.com/untergeekDE/electribe2-docs) | reported |

Byte layouts are not restated here; the projects in F6 carry them.


# Korg electribe 2: menu map

The panel's screens at page level, for the stock firmware (synth 1.19 / sampler 2.02). The rows come from Korg's
owner's manual and Parameter Guide; **nothing was watched on a unit and no firmware was read.** The pattern and part
parameters are many pages stepped with < and >; they are grouped here as one state each, and the Parameter Guide
lists them. The order of the edit-menu sections follows the Parameter Guide's chapters (inferred for the unit).
Sampler-only pages (sampling, sample edit) are not mapped.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route electribe-2 STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | POWER | held to switch on or off | none | documented |
| C2 | MENU/ENTER | from the pattern screen, opens the edit menu; on a section title, enters it; confirms | none | documented |
| C3 | EXIT | back one level; pressed a few times, back to the pattern screen | none | documented |
| C4 | <, > | step through the pages of a menu; SHIFT + < undoes the last operation (2.00 and later) | none | documented |
| C5 | VALUE | change the value shown; on the pattern screen, select the pattern (SHIFT: steps of 10) | bank select + program change selects the pattern | documented |
| C6 | WRITE | save the pattern; on the global pages, save the globals; SHIFT + WRITE, rename | none | documented |
| C7 | SHIFT | with another control, its second function (Parameter Guide shortcut list); SHIFT + a trigger pad opens one parameter page directly | none | documented |
| C8 | PLAY/PAUSE, REC, STOP, TAP | transport, record, tap tempo | Start, Continue, Stop | documented |
| C9 | Pad mode buttons (Trigger, Sequencer, Keyboard, Chord, Step Jump, Pattern Set) | what the 16 trigger pads do | none | documented |
| C10 | Trigger pads 1–16, step buttons | play parts or notes, select steps, pattern-set slots | notes on the global channel | documented |
| C11 | Synth knobs, touch pad, Master Fx, Gate Arp, Touch Scale | play and edit the sound | CCs ([midi-documented.md](midi-documented.md)) | documented |
| C12 | Part Mute, Part Erase, Part Select | part mutes, erase notes, choose the part | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> pattern: POWER
    pattern --> edit: MENU/ENTER
    edit --> pattern: EXIT
    edit --> part_utility: MENU/ENTER
    edit --> global: MENU/ENTER
    edit --> data: MENU/ENTER
    edit --> event: MENU/ENTER
    part_utility --> edit: EXIT
    global --> edit: EXIT
    data --> edit: EXIT
    event --> edit: EXIT
    pattern --> rename: SHIFT+WRITE
    rename --> pattern: EXIT
```

## States

### Top level

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `pattern` | the pattern-select screen: number and name | (home) | the pattern (VALUE); play, record, pads | documented |
| S2 | `rename` | the pattern name, one character at a time | SHIFT+WRITE | the name | documented |

### Edit menu (stepped with < and >)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S3 | `edit.pattern-params` | one pattern parameter per page | MENU/ENTER | BPM, swing, beat, length, pattern level, MFX type, key, scale, chord set, gate arp, alternate 13-14 and 15-16, chain to, chain repeat | documented |
| S4 | `edit.part-params` | one part parameter per page | MENU/ENTER, > to page | last step, groove type and depth, voice assign, part priority, motion seq, pad velocity, scale mode | documented |
| S5 | `edit.step-edit` | the target step and its note, gate, velocity | MENU/ENTER, > to page | per-step trigger, note, gate time, velocity | documented |
| S6 | `edit.part-utility` | `PART UTILITY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S7 | `edit.global` | `GLOBAL PARAMETER` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S8 | `edit.data` | `DATA UTILITY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented |
| S9 | `edit.event` | `EVENT REC/PLAY` | MENU/ENTER, > to page | nothing: MENU/ENTER enters | documented; inferred (that it sits in the edit menu) |

### Sections

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S10 | `part-utility.page` | a utility | MENU/ENTER, > to page, MENU/ENTER | copy part, copy part sound, clear sequence, clear motion | documented |
| S11 | `global.page` | a global parameter | MENU/ENTER, > to page, MENU/ENTER | trigger mode, velocity curve, clock mode, knob mode, global MIDI channel, MIDI receive and send filters, sync polarity and unit, tempo lock, chain mode, touch scale range, LCD contrast, audio in thru, battery type, auto power off | documented |
| S12 | `data.page` | a data utility | MENU/ENTER, > to page, MENU/ENTER | export / import pattern, export / import all patterns, initialise pattern, export audio, export pattern-set audio, export chain audio, card format, factory reset, software update | documented |
| S13 | `event.page` | the event recorder or player | MENU/ENTER, > to page, MENU/ENTER | record a performance to the card, or play one back (CLOCK MODE = Internal only) | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | POWER | `pattern` | hold until the screen lights; don't touch the panel while it starts | none | documented |
| M2 | `pattern` | MENU/ENTER | `edit.pattern-params` | | none | documented; inferred (the first page) |
| M3 | `edit.*` | > | next | | none | documented |
| M4 | `edit.*` | < | prev | | none | documented |
| M5 | `edit.*` | EXIT | `pattern` | | none | documented |
| M6 | `edit.part-utility` | MENU/ENTER | `part-utility.page` | | none | documented |
| M7 | `edit.global` | MENU/ENTER | `global.page` | | none | documented |
| M8 | `edit.data` | MENU/ENTER | `data.page` | | none | documented |
| M9 | `edit.event` | MENU/ENTER | `event.page` | | none | documented |
| M10 | `part-utility.page`, `global.page`, `data.page`, `event.page` | EXIT | back | | none | documented; inferred (one level) |
| M11 | `pattern` | SHIFT+WRITE | `rename` | | none | documented |
| M12 | `rename` | EXIT | `pattern` | | none | inferred |
| M13 | `pattern` | VALUE | same | selects another pattern; an unsaved edit is lost | bank select + program change | documented |
| M14 | `pattern` | SHIFT+TAP | `edit.pattern-params` | opens the BPM page | none | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channel | `global.page` | > to GLOBAL MIDI CH., VALUE, WRITE | documented |
| T2 | Follow external clock | `global.page` | CLOCK MODE = Auto or External | documented |
| T3 | Back up everything to the card | `data.page` | EXPORT ALL PATTERN | documented |
| T4 | Update the firmware | `data.page` | SOFTWARE UPDATE, with the update file on the card | documented |
| T5 | Export stems | `data.page` | EXPORT AUDIO | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `data.page` | FACTORY RESET returns every setting and pattern to the factory state | documented |
| K2 | `data.page` | CARD FORMAT erases the card; IMPORT ALL PATTERN replaces every pattern and the globals | documented |
| K3 | `data.page` | SOFTWARE UPDATE rewrites the firmware; recovery from a failed write is by JTAG ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) | documented; reported (the recovery) |
| K4 | M13 | selecting another pattern drops unsaved edits | documented |

## Remote navigation

Not on stock firmware. MIDI selects patterns and sets sound parameters, but nothing documented opens a page or reads
the screen. With BLECH patches installed, [E2 Fernsteuerung](https://github.com/EliasTX09/e2-remote) presses buttons
and reads the display over SysEx (reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact order of the edit-menu sections on the unit, and which page MENU/ENTER opens first |
| Q2 | Whether EXIT from a section returns to its title or to the pattern screen |


# Korg electribe 2: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | electribe MIDI Implementation | revision 1.00, 9 Jan 2015 | [Korg](https://www.korg.com/us/support/download/manual/0/367/2666/) (electribe sampler's: [Korg](https://www.korg.com/us/support/download/manual/0/368/2665/)) | every message in [midi-documented.md](midi-documented.md) |
| D2 | electribe / electribe sampler Owner's Manual | 2014 | [Korg](https://www.korg.com/us/support/download/manual/0/367/2007/) | the panel, the menus, connections |
| D3 | electribe Parameter Guide | 2014 | [Korg](https://www.korg.com/us/support/download/manual/0/367/3169/) | every parameter page, data utility, the shortcut list |
| D4 | System updates | 1.19 / sampler 2.02, 21 Jul 2016 | [synth](https://www.korg.com/us/support/download/software/0/367/3218/), [sampler](https://www.korg.com/us/support/download/software/0/368/2579/) | versions and the update path |

## Firmware builds read

None.

## Tools

None of our own: this folder gathers other people's work.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [bangcorrupt/hacktribe](https://github.com/bangcorrupt/hacktribe) ([wiki](https://github.com/bangcorrupt/hacktribe/wiki)) | the sampler patch, the update format, debrick by JTAG |
| A2 | [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe) | open replacement firmware; names the AM1802 and ADSP-BF523 |
| A3 | [bangcorrupt/e2-scripts](https://github.com/bangcorrupt/e2-scripts) | the update header (model byte), a SysEx codec |
| A4 | [KuhlerBuhler/kuhlers-gelumpe](https://github.com/KuhlerBuhler/kuhlers-gelumpe) | BLECH patch set, GELUMPE patcher and emulator |
| A5 | [EliasTX09/e2-remote](https://github.com/EliasTX09/e2-remote) | remote panel over BLECH SysEx |
| A6 | [vanasoft23/electribe2-re](https://github.com/vanasoft23/electribe2-re) | a Ghidra project of the boot loader and firmware |
| A7 | [sk0ll0-dot/Digitribe-Electribe-2-REBORN](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN) | dual-boot and a USB-boot protocol |
| A8 | [untergeekDE/electribe2-docs](https://github.com/untergeekDE/electribe2-docs) | file formats and specifications |
| A9 | [g-battaglia/e2s-tools](https://github.com/g-battaglia/e2s-tools), [konsumer/electribe_tools](https://github.com/konsumer/electribe_tools), [maks/elfer](https://github.com/maks/elfer), [gallegherplus/e2-pattern-change](https://github.com/gallegherplus/e2-pattern-change) | pattern, sample and SysEx tools |
| A10 | [altstrument: electribe 2](https://altstrument.org/devices/korg-electribe-2) | the catalogue of the above |
