# ISLA KordBot (KordBot+ firmware)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | ISLA Instruments (2017), now ISLA Electronics |
| I2 | Model(s) covered | KordBot: a chord, arpeggiator and (with KordBot+) 6-track sequencer controller with no sound of its own; 24 keys, a 4 × 8 grid of mod keys, 12 mem pads, 8 encoders, a touch strip, USB, DIN MIDI in/out, Bluetooth MIDI, an SD card |
| I3 | Firmware studied | **none read.** KordBot+ (manual build of 30 Sep 2026) as documented, and the maker's web firmware updater, whose JavaScript was read. The firmware file was not downloaded |
| I4 | Units examined | none for this write-up: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the KordBot+ manual's MIDI pages restated; no chart or SysEx document is published | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not yet studied (no firmware read) | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the chip family from the updater (an STM32) and an owner report (STM32F4); flash and RAM ranges from the updater's file check | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | **the update method read from the maker's updater**: WebUSB to the STM32's ROM DFU loader, a raw image written at `0x08000000`, a file check that expects two vector tables | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the SD card's folders and file types; no layout decoded | [file-formats.md](file-formats.md) |
| S6 | Menu map | the top-level pages, Setup rows and sequencer views, from the manual; no script can navigate it | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The firmware is updated through the STM32's own ROM DFU loader**: [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) talks WebUSB to VID `0x0483` / PID `0xDF11` (ST's DfuSe), using [devanlai/webdfu](https://github.com/devanlai/webdfu), picks the "Internal Flash" interface and writes the file from `0x08000000` | code (the updater's JavaScript) |
| F2 | **The update file is a plain image**: the updater accepts it only if both offset 0 and offset `0x8000` start with a Cortex-M vector table (stack pointer in `0x20000000`–`0x20030000`, reset address in `0x08000000`–`0x080FFFFF`, Thumb bit set). So the file is unencrypted, with a 32 KB boot loader at `0x08000000` and the application at `0x08008000` | code (the check); inferred (the layout) |
| F3 | The published file, [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin), is 1,023,668 bytes, labelled KordBot+ released 5 Oct 2026 | documented |
| F4 | The main chip is reported as an **STM32F4** ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)); the DFU IDs and the address ranges in F2 fit (up to 1 MB flash, 192 KB of RAM at `0x20000000`) | reported; inferred (the fit) |
| F5 | Because the ROM loader can't be overwritten, a failed update should always be recoverable by running the updater again | inferred |
| F6 | The manual documents a **Hardware Test** and a **Pad Test** under Setup > Hardware; no other test mode, SysEx, alternative firmware or reverse-engineering project was found | documented; inferred (searched 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# ISLA KordBot: documented MIDI implementation

What the maker documents for the KordBot+ firmware, restated. ISLA publishes no MIDI implementation chart and no
SysEx document; everything here is from the manual's MIDI, sequencer and setup sections.

## Sources

The KordBot+ user manual (firmware build of 30 Sep 2026), and the first-generation user guide (2017) where it
differs. Details in [sources.md](sources.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | USB (power, MIDI and SD-card mass storage), 5-pin DIN in and out, Bluetooth (BLE) MIDI | documented |
| N2 | Per-port switches | MIDI In, MIDI Out and Clock Out are each switched on or off per port (USB, DIN, BLE); a port that is off sends nothing; MIDI Thru copies all input to the other ports | documented |
| N3 | Channels | the play modes send on the F1 Play Channel (1–16, default 1); each sequencer track has its own channel (default: the track number) and its own port choice; the metronome has its own channel | documented |
| N4 | SysEx | none documented | documented (absence) |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on/off | keys, chords, arpeggiator, strums, sequencer; velocity from a set value (default 100) plus random spread | manual | documented |
| T2 | Control change | encoders E2–E8 (any CC, assignable); sequencer lanes (defaults CC 7, 74, 73, 72); the touch strip (CC, CC 1); the footswitch (default CC 64) | manual | documented |
| T3 | Pitch bend | the touch strip, in its bend mode | manual | documented |
| T4 | Program change | the "Prog" encoder (0–127); each track can also send a program change, bank and volume every time the sequencer starts | manual | documented |
| T5 | Start, Stop | Start when the sequencer starts; Stop and all notes off when it stops | manual | documented |
| T6 | Clock | when Clock Out is on: free-running, or only while the sequencer plays | manual | documented |

### Received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Note on/off | external control: **Shared** (one channel; notes in the pad octave play mem pads M1–M12, the rest are keyboard notes) or **Split** (a mem-pad channel and a keyboard channel); in Key+Mod a keyboard note plays the selected chord shape on that root | manual | documented |
| R2 | Pitch bend, CC, channel aftertouch | passed on to the play channel | manual | documented |
| R3 | Clock | source Internal, DIN or USB; the arpeggiator and sequencer follow it; if it stops for more than half a second the unit falls back to its own clock | manual | documented |

The first-generation firmware ran an internal timebase of 240 ppq and synced at 24 ppq (documented, 2017 guide).

## Where the unit differs from the documents

Nothing has been checked on a unit. The manual does not say whether a received Start starts the sequencer, or
whether Continue and Song Position Pointer are used; treat them as unsupported until tried.


# ISLA KordBot: undocumented MIDI

**No firmware has been read for this device yet**, so nothing here comes from the code. This page says what a
firmware read should look for.

## Summary

- The maker documents no SysEx and no MIDI implementation chart (documented: absence).
- Against the usual targets: **test mode**: Setup > Hardware has a Hardware Test and a Pad Test (documented; what
  they show is not described); **screen read** and **button press** over MIDI: none known. **Not yet looked** in
  the code for any of them.
- The firmware image is public and plain (see [boot-and-firmware.md](boot-and-firmware.md)), so a read is possible
  without touching a unit.

## Messages

None found yet.

## How it was found

Not yet studied. The facts elsewhere in this folder come from the manual, the maker's updater script and an owner
report.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware accept any SysEx (an identity reply, a settings dump, a remote panel)? |
| Q2 | Does a received Start, Continue or Song Position Pointer do anything? |
| Q3 | What do Hardware Test and Pad Test do, and can either be reached over MIDI? |
| Q4 | Does the USB mass-storage mode or the BLE side carry anything beyond MIDI and files? |


# ISLA KordBot: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | 24 velocity-sensitive keys, 32 mod keys (4 × 8), 12 mem pads, 8 push encoders, F1–F4, SHIFT, ALT, Tick, X, < and >, a touch strip | documented |
| H2 | Display | an LCD with 32 display themes and a brightness setting | documented |
| H3 | I/O | USB (power, MIDI, SD mass storage; no power switch), DIN MIDI in and out, Bluetooth MIDI, SD card, footswitch jack, expression jack (unused in KordBot+) | documented |
| H4 | CPU | an STM32, from the DFU IDs its updater uses; reported as an **STM32F4** ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)) | code (the updater); reported (the family) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F4-series MCU | everything | flash at `0x08000000`, RAM at `0x20000000` | reported ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)); code (the addresses, from the updater) |

No teardown, schematic or board photo was found; the display, Bluetooth and SD parts are not identified.

## Memory map

From the maker's updater script, which checks a file before writing it (code), and what follows from it (inferred):

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x08000000`–`0x08007FFF` | a boot loader with its own vector table (32 KB) | code (a vector table is required at file offset 0); inferred (that it is a boot loader) |
| A2 | `0x08008000` up | the application, with its vector table at the start | code (a vector table is required at file offset `0x8000`) |
| A3 | up to `0x080FFFFF` | the end of the flash the check allows (1 MB); the published file is 1,023,668 bytes | code; documented (the size) |
| A4 | `0x20000000`–`0x20030000` | RAM: the range the check allows for the initial stack pointer (192 KB) | code |

## Sources

The maker's manual and updater page, and an owner report (details in [sources.md](sources.md)). No schematic.


# ISLA KordBot: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Two firmware generations: the original (2017 user guide; last updates 2021) and **KordBot+** (2026), a rewrite the maker calls the final firmware, free for existing units | documented |
| B2 | The KordBot+ file is published at [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin) (1,023,668 bytes; "released 2026-10-05" on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)). We did not download it | documented |
| B3 | The file is a raw flash image from `0x08000000`: [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) accepts it only if offsets 0 and `0x8000` both start with a Cortex-M vector table, and writes it unchanged. So it is **not encrypted or signed**, and "combo" = the boot loader and the application together | code (the updater's JavaScript); inferred (the reading) |
| B4 | The maker's [downloads page](https://islaelectronics.com/downloads) also lists `kordbot_20261005.upf` for KordBot+, and older `.upf` and `.dfu` files: a second container (`.upf`, for an SD-card or app update path) whose format is not known | documented (the files); not decoded |
| B5 | The firmware version is shown in Setup > About | documented |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | USB power switches it on (there is no power switch); it opens in the state it was last left in (play mode, settings, pads, arpeggiator, sequencer), saved automatically | documented |
| K2 | **Update mode**: hold the button in a pinhole under the unit while plugging in USB. The unit then appears as ST's DFU device (VID `0x0483`, PID `0xDF11`), which is the STM32's ROM boot loader | documented (the button, on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)); code (the IDs) |
| K3 | Setup > Reboot restarts it, saving first | documented |
| K4 | No power-on key combination or test mode at start-up is documented; Setup > Hardware has a Hardware Test and a Pad Test | documented |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) runs in Chrome, Edge or another Chromium browser over HTTPS (WebUSB). On Windows the WinUSB driver must be installed once with [Zadig](https://zadig.akeo.ie/) | documented |
| U2 | It uses [devanlai/webdfu](https://github.com/devanlai/webdfu) (`dfu.js`, `dfuse.js`), chooses the interface named "Internal Flash", sets the start address to `0x08000000` and downloads the whole file | code (the updater's JavaScript) |
| U3 | Recovery: the DFU loader is in the STM32's ROM, so a failed write can be repeated from the pinhole start | inferred |
| U4 | The first-generation firmware used an install script that owners reported did not work on macOS ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)) | reported |
| U5 | A custom firmware would be possible in principle: the image is plain, the chip is a common ARM part, and the loader can't be bricked. No alternative firmware exists that we could find | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Is the 32 KB at the start of the file a boot loader of ISLA's own (for SD-card updates, say), and what does it do before jumping to `0x08008000`? |
| Q2 | Which STM32F4 part exactly (flash and RAM sizes)? |
| Q3 | What a `.upf` file is (the application alone, wrapped for the 32 KB boot loader?) and how it is installed |


# ISLA KordBot: file and filesystem formats

What user data the device stores. The firmware image is in [boot-and-firmware.md](boot-and-firmware.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory | the current state (play mode, settings, pads, arpeggiator, sequencer), saved automatically | the unit only | documented |
| M2 | SD card (FAT, readable on a computer) | banks, projects, sequences, MIDI files, the automatic saves | the unit's file pages; Setup > SD Card > USB Mass Storage shows it to a computer | documented |

## Formats

| ID | Item | Folder | What is known | Tag |
|---|---|---|---|---|
| F1 | Bank | `/banks` | 12 mem-pad chords; 700+ factory banks in 19 genres, and 1,300+ more in a free expansion (`/kbexp`); loadable in any key | documented (contents); not decoded |
| F2 | Project | `/projects` | everything except Setup | documented; not decoded |
| F3 | Sequence | `/sequences` | the sequencer's patterns and song | documented; not decoded |
| F4 | MIDI Tools input | `/midi` | `.mid`/`.midi`, Ripchord `.rpc`, Scaler `.xml`, MPC `.progression`, up to 48 KB; chords are imported from them | documented |
| F5 | Automatic saves | `/settings`, `/state` | the maker says not to change them | documented |

Names are up to 16 characters (documented). No layout has been decoded.


# ISLA KordBot: menu map

The top-level pages of the KordBot+ firmware (manual build of 30 Sep 2026), the Setup rows and the sequencer's
views. The rows come from the manual; **nothing was watched on a unit and no firmware was read.** Pages are complete
at the top level; the editing pages inside the sequencer (step editor, lane and track settings) are listed as single
states. F1–F4 jump to the four top-level areas from anywhere.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route kordbot STATE` prints a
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
| S22 | `dfu` | nothing on the unit's screen is described; a computer sees ST's DFU device | power-on: pinhole button | nothing: the browser updater writes the firmware | documented; code (the DFU device) |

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
no documented message changes page, presses F1–F4 or reads the screen, and the unit reports nothing about its state.
F1 from any page returns to the play modes, but only by hand.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the Hardware Test and Pad Test pages show, and how they are left |
| Q2 | Which view the sequencer opens in, and where X goes from its settings pages |
| Q3 | Whether anything shows on the screen in DFU mode |
| Q4 | Whether any hidden page exists: no firmware was read |


# ISLA KordBot: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | KordBot user manual (KordBot+) | firmware build of 30 Sep 2026 | [ISLA Electronics downloads](https://islaelectronics.com/downloads) ([PDF](https://files.islaelectronics.com/downloads/KordBot-User-Manual-2026-09-30.pdf)) | all documented MIDI, the panel, pages, storage |
| D2 | KordBot user guide (first firmware) | 2017 | [PDF](https://files.islaelectronics.com/downloads/KordBot_Manual_v1.pdf) | the first-generation timebase |
| D3 | KordBot firmware updater page | read 20 Dec 2026 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) | the update procedure; its JavaScript for the DFU IDs, the start address and the file check |

## Firmware builds read

None. The file the updater installs is [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin)
(1,023,668 bytes, KordBot+ of 5 Oct 2026); we have not downloaded or read it.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a text search of the updater's JavaScript | the WebUSB/DFU facts |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [devanlai/webdfu](https://github.com/devanlai/webdfu) | the WebUSB DFU library the maker's updater uses |
| A2 | [elektronauts: KordBot thread](https://www.elektronauts.com/t/kordbot/17755?page=13) | owner reports: an STM32F4, the old install script |
| A3 | [Sound On Sound's review](https://www.soundonsound.com/reviews/isla-instruments-kordbot) | the hardware and ports |
| A4 | [Synthtopia: ISLA Electronics update](https://www.synthtopia.com/content/2026/05/30/isla-electronics-update-on-caladan-s2400-kordbot/) and [new firmware preview](https://www.synthtopia.com/content/2026/06/06/isla-electronics-previews-new-kordbot-firmware/) | the company's return and KordBot+ |

We found no alternative firmware, SysEx specification, schematic, teardown or reverse-engineering project. The device
is not listed on [altstrument.org](https://altstrument.org/).
