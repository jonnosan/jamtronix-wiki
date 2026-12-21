# Elektron Octatrack (DPS-1, MKI and MKII)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Elektron |
| I2 | Model(s) covered | the Octatrack DPS-1 (MKI, 2010) and the Octatrack MKII; both run OS 1.40. Where a source names one model, the rows say so |
| I3 | Firmware studied | **none read by us.** The deep work is other people's: [mxldyn/octamax](https://github.com/mxldyn/octamax) (where the modding started; MKII-focused), [nordseele/octalab](https://github.com/nordseele/octalab) (notes made on an MKI), [sambanks/octabam](https://github.com/sambanks/octabam) and [repeat98/modwerk](https://github.com/repeat98/modwerk). This folder restates Elektron's manual and points at that work |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual (OS 1.40A): channels, note maps, the CC map, program change, sync, the MIDI sequencer | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not studied by us; Elektron publishes no SysEx specification | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | chips and a memory map as reported by others (from an MKII) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the startup menu (with a documented test mode), the OS file format as others decoded it, the mod scene | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the card's sets, projects and audio pool; file formats decoded by others | [file-formats.md](file-formats.md) |
| S6 | Menu map | the main menus and the startup menu at page level, from the manual; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **One of the most modded instruments there is**: about 35 firmware mods and tools on [altstrument](https://altstrument.org/devices/elektron-octatrack), nearly all patching a stock OS 1.40C the owner supplies, never the boot loader | reported |
| F2 | **The OS file is not signed**: an `ELUP` header and seed, XOR-feedback obfuscation over an aPLib-compressed `ELEK` image, and an additive checksum; [mxldyn/octamax](https://github.com/mxldyn/octamax) rebuilds Elektron's own file byte for byte | reported |
| F3 | CPU a **Freescale ColdFire** (likely MCF5445x), audio DSP a **Motorola DSP56xxx** whose program the boot loader uploads | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax), MKII) |
| F4 | **FUNC held at power-on opens a startup menu with a TEST MODE**, an empty reset, and OS receive and **send** over MIDI | documented |
| F5 | Elektron documents CCs, note maps and program change in full, but **no SysEx** beyond the OS transfer | documented |
| F6 | Whether MKI and MKII take the same OS image is unsettled: [nordseele/octalab](https://github.com/nordseele/octalab) says yes; [mxldyn/octamax](https://github.com/mxldyn/octamax) lists an updater error for MKI | reported |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Elektron Octatrack: documented MIDI implementation

What Elektron's manual documents, restated in our own words. Nothing here was tried on a unit.

## Sources

The Octatrack DPS-1 user manual for OS 1.40A, chiefly the MIDI menus, the note mapping and the controller appendix
(details in [sources.md](sources.md)). The manual has no MKII-specific content.

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN IN, OUT and THRU. USB is for disk mode only: no USB MIDI, and no OS upgrade over USB | documented |
| C2 | Audio-track channels | a trig channel per audio track (or OFF), plus an **auto channel** that always addresses the active track | documented |
| C3 | MIDI-track channels | each of the 8 MIDI tracks sends on its own channel (NOTE SETUP > CHAN); where an audio and a MIDI track share a channel, each blocks the other | documented |
| C4 | Turbo | Elektron's TurboMIDI, up to 10× speed, only with other Turbo-capable Elektron gear | documented |

## Messages

### Notes in (audio tracks; AUDIO NOTE IN map)

| ID | Map | Notes | Function | Tag |
|---|---|---|---|---|
| N1 | STANDARD | 24–31 | play audio tracks 1–8 | documented |
| N2 | STANDARD | 33, 34, 35 | sequencer stop, start, restart | documented |
| N3 | STANDARD | 36–43 | trigger the samples of tracks 1–8 | documented |
| N4 | STANDARD | 48–55 | play MIDI tracks 1–8 | documented |
| N5 | STANDARD | 60–71 | recorder controls: combo, input and source recording, pickup play/stop, multiply, mute/cue the active track, active track up/down, sequencer sync | documented |
| N6 | STANDARD | 72–96 | active track pitch −12…+12 | documented |
| N7 | CHROMATIC | 72–96 | pitch −12…+12 | documented |
| N8 | SLOTS / SLICES | 0–127 / 12–75 | sample slots 1–128 / slices 1–64 | documented |
| N9 | QUICK MUTE | 12–19 / 20–27 | mute audio / MIDI tracks 1–8 | documented |
| N10 | DELAY CONTROL | 12–27 or 36–51 | echo-freeze delay time and track | documented |

### Controllers (audio tracks)

| ID | CC | Function | Tag |
|---|---|---|---|
| K1 | 7, 8 | track level, balance (received) | documented |
| K2 | 16–21 | playback parameters 1–6 | documented |
| K3 | 22–26 | amp attack, hold, release, volume, balance | documented |
| K4 | 28–33 | LFO speeds 1–3, depths 1–3 | documented |
| K5 | 34–39, 40–45 | FX1 and FX2 parameters 1–6 | documented |
| K6 | 46, 47, 48 | track level, cue level, crossfader | documented |
| K7 | 49, 50, 51 | track mute, solo, cue (0 off, 1–127 on) | documented |
| K8 | 52, 53, 54 | track arm, recorder arm, all arm | documented |
| K9 | 55, 56 | scene A, scene B select | documented |
| K10 | 57, 58 | pickup source AB / CD level (received) | documented |
| K11 | 59, 60 | note on / off, value = note (received) | documented |
| K12 | 61 | send request: 0 = dump every audio CC (received) | documented |
| K13 | 112–119, 120–127 | MIDI tracks 1–8 mute, solo | documented |

In MIDI mode the auto channel uses a separate receive map (note, velocity, length, arpeggiator, MIDI LFO, pitch bend,
aftertouch, the track's CC slots), unless CC DIRECT CONNECT passes CCs straight to MIDI OUT (documented).

### Program change

| ID | Message | Function | Tag |
|---|---|---|---|
| P1 | Program change out | sent when the active pattern changes; channel AUTO or 1–16 | documented |
| P2 | Program change in | selects the pattern; channel AUTO or 1–16 | documented |
| P3 | Bank MSB, program, sub-bank LSB per MIDI track | sent when a pattern linked to another part becomes active | documented |

### Sync

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | Clock | send and receive, each switchable | documented |
| R2 | Start, Stop, Continue, Song Position Pointer | send and receive, each switchable; the arranger sends and receives SPP | documented |
| R3 | Clock follow | with clock and transport receive on, waits up to 16 s for clock after a start (a pre-roll) | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | OS transfer | received in the startup menu's MIDI UPGRADE; sent by SEND UPGRADE ([boot-and-firmware.md](boot-and-firmware.md)) | documented |

No other SysEx, and no pattern, project or sample dump over MIDI, is documented.

## Where the unit differs from the documents

Nothing measured by us.


# Elektron Octatrack: undocumented MIDI

**We have read no firmware for this device.** Elektron publishes no SysEx specification, and the MIDI behaviour
others have added comes from mods, not from the stock OS.

## Summary

- Stock OS: nothing undocumented is reported by the projects we found.
- Against the usual targets, stock: **test mode**: present, by keys at power-on (documented, [boot-and-firmware.md](boot-and-firmware.md)); **screen read** and **button press** over MIDI: none known.
- Mods add MIDI features: USB MIDI and audio ([sambanks/octabam](https://github.com/sambanks/octabam), [timhastie/octatrick](https://github.com/timhastie/octatrick)), MIDI scene locks ([bkkbrls-del/midisc](https://github.com/bkkbrls-del/midisc)), MIDI-track scales ([theremoteviewer/octa-passos](https://github.com/theremoteviewer/octa-passos)) (reported).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | OS SysEx | the `.syx` OS is the same `ELEK` container in 7-bit form | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

## How it was found

Not by us: from the projects linked above and [altstrument](https://altstrument.org/devices/elektron-octatrack)'s catalogue.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the stock OS accept any SysEx beyond the OS transfer (a remote panel, a dump)? |
| Q2 | What TEST MODE checks, and whether it reports anything over MIDI |


# Elektron Octatrack: hardware

The chip facts are other people's, from an MKII; we have not opened a unit or read an image.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Freescale ColdFire, likely MCF5445x, big-endian | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| H2 | Audio DSP | Motorola DSP56xxx (56300 family); its program is uploaded by the boot loader | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| H3 | Converters | 44.1 kHz, 24-bit | documented |
| H4 | Audio I/O | main and cue outs (balanced 1/4"), headphones, inputs A/B and C/D | documented |
| H5 | Sample RAM | 85.5 MB per project for Flex samples and recorder buffers | documented |
| H6 | Storage | Compact Flash (UDMA, FAT16/32, up to 64 GB); battery-backed RAM for patterns and parts | documented |
| H7 | Display | 128 × 64 pixels | reported ([nordseele/octadraw](https://github.com/nordseele/octadraw)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ColdFire | main CPU; MBAR (on-chip peripherals) at `0xFC000000` | `0xFC000000` | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| P2 | DSP56xxx | audio DSP; shared RAM at `0x80000000`, its registers at `0x20000000` | `0x80000000`, `0x20000000` | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `0x40000400` | main OS load address (1,112,560 bytes in 1.40C) | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R2 | `0x80000000` | DSP shared RAM | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R3 | `0x20000000` | DSP registers | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| R4 | `0xFC000000` | ColdFire MBAR | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

All from an MKII; the MKI board is not confirmed to match. Free memory ("caves") used by mods is mapped in
[nordseele/octalab](https://github.com/nordseele/octalab) (reported).

## Sources

No schematic or service manual is public that we found ([sources.md](sources.md)).


# Elektron Octatrack: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Elektron publishes the OS as a `.bin` (for the card) and a `.syx` (for MIDI); the current release is **1.40C** | documented ([Elektron's OS 1.40C notes](https://elektron.se/wp-content/uploads/2025/03/OCTATRACK_OS1.40C_readme.pdf), [Elektron support](https://support.elektron.se/support/solutions/articles/43000568024)) |
| B2 | `.bin` layout: an `ELUP` header and a seed, then XOR-feedback obfuscation over (length + `ELEK` container of the aPLib-compressed OS), then an additive checksum. **No signature** | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B3 | `.syx` carries the same container in 7-bit SysEx | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B4 | The main OS is 1,112,560 bytes, loaded at `0x40000400`; the RTOS calls itself "ElektronOctatrack DPS-1" | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |
| B5 | MKI vs MKII image: one image for both per [nordseele/octalab](https://github.com/nordseele/octalab); [mxldyn/octamax](https://github.com/mxldyn/octamax) lists updater errors "MK1 not allowed" and "no downgrade", which point to a model check. Unsettled | reported |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | **FUNCTION held at power-on** opens the startup menu; a TRIG key picks: 1 TEST MODE (a self test of the hardware), 2 EMPTY RESET (clears the battery-backed RAM; the card is untouched), 3 MIDI UPGRADE, 4 SEND UPGRADE, 5 EXIT | documented |
| K2 | The boot loader uploads the DSP's program; the OS may update the boot loader after an OS upgrade, so the manual warns not to switch off until it has started | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)); documented (the warning) |
| K3 | Recovery from a bad mod: startup menu, then MIDI UPGRADE with a stock OS; the mods patch only the OS, never the boot loader | reported ([altstrument](https://altstrument.org/devices/elektron-octatrack)) |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | From the card: PROJECT > SYSTEM > OS UPGRADE, with the `.bin` on the card | documented |
| U2 | Over MIDI: startup menu MIDI UPGRADE, sending the `.syx` with Elektron's Transfer software; DIN only, not USB | documented |
| U3 | Unit to unit: SEND UPGRADE on one, MIDI UPGRADE on the other; faster with both MIDI links for Turbo | documented |

### Alternative firmware and tools

From [altstrument's catalogue](https://altstrument.org/devices/elektron-octatrack) (its [data](https://github.com/philmillman/altstrument)), 20 Dec 2026. Almost all are patches applied to a stock OS 1.40C that the owner supplies; altstrument reports that Elektron banned mod discussion on its forum on 16 Sep 2026, and that it moved to [elektronmods.com](https://elektronmods.com/) and [modwerk.app](https://modwerk.app/). The Model column gives the limit a project states, or "not stated".

| ID | Entry | What | Model | Tag |
|---|---|---|---|---|
| AF1 | [octabam](https://github.com/sambanks/octabam) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octabam)) | a modular build: bus and per-track effects, an FM machine, 255 kits per project, USB audio and MIDI, stock bug fixes; most mods below are octabam modules | not stated | reported |
| AF2 | [OCTAMAX](https://github.com/mxldyn/octamax) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octamax)) | the mod toolchain: OS decode and rebuild, hardware notes | MKII-focused | reported |
| AF3 | [Modwerk](https://github.com/repeat98/modwerk) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/modwerk)) | a web mod shop and module SDK built on octabam (formerly Octamod) | not stated | reported |
| AF4 | [octalab](https://github.com/nordseele/octalab) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octalab)) | notes, memory caves, mod development | MKI | reported |
| AF5 | [OType](https://github.com/nordseele/otype) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/otype)) | a mod set (docs: [otype-docs](https://nordseele.github.io/otype-docs/)) | MKI | reported |
| AF6 | [OctaDraw](https://github.com/nordseele/octadraw) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octadraw)) | a pixel editor for the 128 × 64 screen that exports ColdFire assembly, for mod writers | not stated | reported |
| AF7 | [octemu](https://github.com/markandrus/octemu) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octemu)) | an emulator and development environment for firmware changes | not stated | reported |
| AF8 | [octa-panel](https://github.com/timhastie/octa-panel) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octa-panel)) | a browser emulator with sound and a virtual panel, for testing 1.40C mods; built on octabam | not stated | reported |
| AF9 | [Octatrick](https://github.com/timhastie/octatrick) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrick)) | octabam additions: a two-operator FM machine, a scale quantiser, direct pattern jump, a tuner, USB MIDI and audio | tested on MKI | reported |
| AF10 | [ot-mods](https://github.com/Hteah/ot-mods) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ot-mods)) | octabam mods: one-key recording machines, accent, page loop, per-track trig mode, trig mute | MKI | reported |
| AF11 | [Kyoti](https://github.com/Zac-Kyoti/octatrack-kyoti-fw) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrack-kyoti-fw)) | builds keeping the stock feel: mute modes, direct pattern jump, a sidechain compressor, varispeed, bug fixes | MKI only | reported |
| AF12 | [PassOS](https://github.com/theremoteviewer/octa-passos) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/passos)) | 36 scales over 12 roots on MIDI tracks, a STOP guard; no DSP changes | MKI | reported |
| AF13 | [aCiDtRacK](https://github.com/braikomarko-hub/acidtrack-modules) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/acidtrack-modules)) | nine octabam modules: a modelled TB-303 voice, inserts, a granular delay, a scene-morph player | not stated | reported |
| AF14 | [STEP VIEW](https://github.com/Slingdinger/octatrack-step-view) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/step-view)) | an octabam module that draws and edits patterns on screen: all-track grid, 64-step page, piano roll | not stated | reported |
| AF15 | [midisc](https://github.com/bkkbrls-del/midisc) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/midisc)) | MIDI scene locks (patcher: [midisc-patcher](https://github.com/bkkbrls-del/midisc-patcher), [altstrument](https://altstrument.org/firmware/elektron-octatrack/midisc-patcher)) | not stated | reported |
| AF16 | [octa-bt-pt](https://github.com/bryantysinger/octa-bt-pt) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octa-bt-pt)) | a web tool that sets default effects for new projects, fixes a multiply bug and builds a flashable 1.40C image | not stated | reported |
| AF17 | [ems-octakit](https://github.com/LyingDalai/ems-octakit) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ems-octakit)) | replaces the four parts per bank with 256 kits per project | not stated | reported |
| AF18 | [Octaplay](https://github.com/devilfish707/Octaplay) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaplay)) | an octabam module adding playhead modes: reverse, ping-pong, random, shuffle | not stated | reported |
| AF19 | [radiohagen modules](https://github.com/radiohagen/octatrack-modules) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/radiohagen-octatrack-modules)) | octabam modules: MIDI scales, loopback, follow, harmony, a Euclidean LFO, experimental voices | not stated | reported |
| AF20 | [MULTI-SAMPLER](https://github.com/Slingdinger/MULTI-SAMPLER) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/multi-sampler)) | octabam modules adding a MULTI machine (up to 8 voices per track from note-named samples) | not stated | reported |
| AF21 | [digislice](https://github.com/ClaidArremer/octatrack-digislice) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/digislice)) | an octabam module: a Flex machine playing sample-chain slices in the Digitakt manner | MKII | reported |
| AF22 | [mashup](https://github.com/ClaidArremer/octatrack-mashup) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/mashup)) | an octabam module: repeats, scrambles, half time, rolls on the main outs | MKII | reported |
| AF23 | [mocktron](https://github.com/ClaidArremer/octatrack-mocktron) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/mocktron)) | an octabam module: a master stage (cuts, shelves, drive, soft clip) on the main outs | MKII | reported |
| AF24 | [octaseq](https://github.com/ClaidArremer/octatrack-octaseq) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaseq)) | an octabam module writing generative sequences (Euclid, Turing and others) into trigs | MKII | reported |
| AF25 | [shample](https://github.com/ClaidArremer/octatrack-shample) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/shample)) | an octabam module recording the main outs to the card bar to bar | MKII | reported |
| AF26 | [AERIA OS](https://github.com/femifleming/aeria-os) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/aeria-os)) | a separate OS written from scratch, not patched from Elektron's | MKII only | reported |
| AF27 | [octapy](https://github.com/jhw/octapy) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octapy)) | a Python library for projects | both | reported |
| AF28 | [ot-tools](https://gitlab.com/ot-tools/ot-tools) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ot-tools)) | a library and CLI for project files | both | reported |
| AF29 | [Octatrack Manager](https://github.com/davidferlay/octatrack-manager) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octatrack-manager)) | a project and sample manager | both | reported |
| AF30 | [OctaLib](https://github.com/snugsound/OctaLib) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octalib)) | a librarian that shows and swaps banks within a project | both | reported |
| AF31 | [OctaChainer2](https://github.com/KaiDrange/OctaChainer2) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octachainer2)) | sample chains with slice files | both | reported |
| AF32 | [OctaSlice](https://github.com/slevental/octaslice) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/octaslice)) | slice files | both | reported |
| AF33 | [Ghostbreak](https://github.com/pmsorhaindo/ghostbreak) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/ghostbreak)) | Python tools that generate drum breaks as Octatrack MKII projects | both | reported |
| AF34 | [rebirth2octatrack](https://github.com/alexandrubelc/rebirth2octatrack) ([altstrument](https://altstrument.org/firmware/elektron-octatrack/rebirth2octatrack)) | converts ReBirth songs into octabam projects | both | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Do MKI and MKII take the same OS image (B5)? |
| Q2 | What TEST MODE checks, page by page |


# Elektron Octatrack: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](boot-and-firmware.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | the working copy of the project's patterns and parts | the panel; cleared by EMPTY RESET | documented |
| M2 | Compact Flash card (FAT16/32, up to 64 GB) | sets: each with an audio pool and projects; projects hold banks, arrangements, sample-slot lists and settings | the panel; USB DISK MODE mounts it on a computer | documented |

No project, pattern or sample transfer over MIDI is documented.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Set | a folder holding an `AUDIO` pool folder and one folder per project | documented |
| F2 | Project | 16 banks × 16 patterns; 4 parts per bank, 16 scenes per part; 8 arrangements; 128 Flex and 128 Static sample slots | documented |
| F3 | Audio | WAV or AIFF, mono or stereo, 16 or 24 bit at 44.1 kHz | documented |
| F4 | Sample attribute file (`.ot`) | beside a sample: trim, loop, slices, tempo and gain; 832 bytes | reported ([slevental/octaslice](https://github.com/slevental/octaslice), [KaiDrange/OctaChainer2](https://github.com/KaiDrange/OctaChainer2)) |
| F5 | Project, bank, arrangement and markers files | layouts decoded by others | reported ([ot-tools](https://gitlab.com/ot-tools/ot-tools), [jhw/octapy](https://github.com/jhw/octapy)) |

Byte layouts are not restated here; the projects in F4 and F5 carry them.


# Elektron Octatrack: menu map

The main screens and menus at page level, for OS 1.40, from Elektron's manual (OS 1.40A); **nothing was watched on a
unit and no firmware was read.** The track parameter pages, the audio editor and the many sub-pages are grouped;
the manual lists their parameters. The manual covers the MKI panel; the MKII keeps the same functions with some keys
relabelled (inferred).

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route octatrack STATE`
prints a route.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | FUNCTION | held, gives another key its second function (printed in red); held at power-on, the startup menu | none | documented |
| C2 | ENTER/YES, EXIT/NO | enter or confirm; close any menu or window | none | documented |
| C3 | Arrow keys | move in menus; LEFT/RIGHT with no menu open nudge the tempo | none | documented |
| C4 | TRACK 1–8 | focus a track; FUNCTION + TRACK mutes it; CUE + TRACK cues it | CC 49 (mute), 51 (cue) | documented |
| C5 | Track parameter keys (playback/SRC, AMP, LFO, FX1, FX2) | the five MAIN pages of the active track; FUNCTION + key, or a double press, the SETUP page | CCs 16–45 set the parameters | documented |
| C6 | MIXER | the mixer menu; FUNCTION + MIXER, the project menu | none | documented |
| C7 | MIDI | toggles MIDI mode (the MIDI sequencer); FUNCTION + MIDI, the parts menu | none | documented |
| C8 | PATTERN, BANK + TRIG | select pattern, bank; FUNCTION + PATTERN, arranger mode; FUNCTION + BANK, the context menu of the screen in view | program change selects the pattern | documented |
| C9 | TEMPO | the tempo menu; FUNCTION held, tapped repeatedly, taps the tempo | clock in | documented |
| C10 | REC, PLAY, STOP | grid record on/off, live record with PLAY, transport; with FUNCTION: copy, clear, paste | notes 33–35, Start, Stop | documented |
| C11 | SCENE A, SCENE B + TRIG; crossfader | assign scenes and morph between them | CC 55, 56, 48 | documented |
| C12 | AUDIO RECORD (AB, CD) | sample into the active track's recorder | CC 52–54, notes 60–71 | documented |
| C13 | PATTERN PAGE | the page edited; FUNCTION + PATTERN PAGE, the scale setup menu | none | documented |
| C14 | TRIG 1–16 | trigs, selections; in the startup menu, the choices | notes (trig mode dependent) | documented |
| C15 | DATA ENTRY knobs A–F, LEVEL | parameter values; FUNCTION + LEVEL, main volume | CCs | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> startup: FUNCTION held at power-on
    off --> audio: power
    startup --> audio: TRIG 5
    startup --> test_mode: TRIG 1
    startup --> midi_upgrade: TRIG 3
    audio --> midi: MIDI
    midi --> audio: MIDI
    audio --> project: FUNCTION+MIXER
    project --> audio: EXIT/NO
    audio --> mixer: MIXER
    mixer --> audio: EXIT/NO
    audio --> arranger: FUNCTION+PATTERN
    audio --> parts: FUNCTION+MIDI
    audio --> tempo: TEMPO
    audio --> track_params: AMP
    audio --> recording: FUNCTION+AUDIO REC AB
```

## States

### Startup menu

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `startup` | the startup menu: a choice on each of TRIG 1–5 | power-on: FUNCTION | nothing | documented |
| S2 | `test-mode` | the hardware self test | power-on: FUNCTION, TRIG 1 | nothing; checks the hardware | documented |
| S3 | `midi-upgrade` | READY TO RECEIVE MIDI UPGRADE, then progress on the TRIG LEDs | power-on: FUNCTION, TRIG 3 | waits for an OS over MIDI | documented |
| S4 | `send-upgrade` | the OS being sent | power-on: FUNCTION, TRIG 4 | sends this unit's OS out of MIDI OUT | documented |

### Main screens

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S5 | `audio` | the audio tracks: active track, part, pattern, machine | (home) | the sequencer and the sound of the active track | documented |
| S6 | `midi` | the MIDI tracks; the active track's channel under the part name | MIDI | the MIDI sequencer | documented |
| S7 | `mixer` | inputs AB/CD, headphones mix | MIXER | input levels and routing; mute and solo on the TRIG keys | documented |
| S8 | `tempo` | the BPM | TEMPO | tempo, nudge | documented |
| S9 | `arranger` | the arrangement rows | FUNCTION+PATTERN | arrangement play; FUNCTION + BANK opens its menu (edit, rename, change, chain, clear, save, reload) | documented |
| S10 | `parts` | the four parts of the bank | FUNCTION+MIDI | part select, edit, reload | documented |
| S11 | `track-params.page` | a track parameter MAIN or SETUP page | AMP | the machine's playback, amp, LFOs, two effects | documented |
| S12 | `recording.page` | RECORDING SETUP 1 or 2 of the active track | FUNCTION+AUDIO REC AB | the recorder's sources and behaviour; recorder trigs; FUNCTION + AUDIO REC CD opens SETUP 2 | documented |

### Project menu (FUNCTION + MIXER)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S13 | `project.project` | PROJECT | FUNCTION+MIXER | load, save, change projects and sets | documented |
| S14 | `project.system` | SYSTEM | FUNCTION+MIXER, DOWN | USB disk mode, OS upgrade, date and time, personalise, card tools, status | documented |
| S15 | `project.control` | CONTROL | FUNCTION+MIXER, DOWN x2 | audio, input, sequencer, MIDI sequencer, memory, metronome | documented |
| S16 | `project.midi` | MIDI | FUNCTION+MIXER, DOWN x3 | control (CC and note maps), sync, channels, turbo | documented |
| S17 | `submenu` | the sub-pages of the menu chosen | FUNCTION+MIXER, ENTER/YES | the settings listed above | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `audio` | the last project loads | none | documented |
| M2 | `off` | power-on: FUNCTION | `startup` | held while powering up | none | documented |
| M3 | `startup` | TRIG 1 | `test-mode` | | none | documented |
| M4 | `startup` | TRIG 2 | `startup` | EMPTY RESET: clears the battery-backed RAM | none | documented; inferred (where it ends) |
| M5 | `startup` | TRIG 3 | `midi-upgrade` | | none | documented |
| M6 | `startup` | TRIG 4 | `send-upgrade` | the receiving unit must already be in `midi-upgrade` | none | documented |
| M7 | `startup` | TRIG 5 | `audio` | EXIT: normal start | none | documented |
| M8 | `audio` | MIDI | `midi` | | none | documented |
| M9 | `midi` | MIDI | `audio` | | none | documented |
| M10 | `audio`, `midi` | MIXER | `mixer` | | none | documented |
| M11 | `audio`, `midi` | TEMPO | `tempo` | | none | documented |
| M12 | `audio`, `midi` | FUNCTION+PATTERN | `arranger` | | none | documented |
| M13 | `audio`, `midi` | FUNCTION+MIDI | `parts` | | none | documented |
| M14 | `audio`, `midi` | AMP | `track-params.page` | any of the five keys; FUNCTION + key for SETUP | none | documented |
| M15 | `audio` | FUNCTION+AUDIO REC AB | `recording.page` | SETUP 1 of the active track | none | documented |
| M16 | `audio`, `midi` | FUNCTION+MIXER | `project.project` | | none | documented |
| M17 | `project.*` | DOWN | next | | none | documented |
| M18 | `project.*` | UP | prev | | none | documented |
| M19 | `project.*` | ENTER/YES | `submenu` | RIGHT also enters | none | documented |
| M20 | `submenu` | EXIT/NO | back | | none | inferred |
| M21 | `project.*`, `mixer`, `tempo`, `parts`, `track-params.page`, `recording.page` | EXIT/NO | `audio` | any window closes with EXIT/NO | none | documented; inferred (returns to the track view) |
| M22 | `arranger` | FUNCTION+PATTERN | `audio` | | none | inferred |
| M23 | `audio` | PATTERN+TRIG | same | selects the pattern | program change | documented |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Set the MIDI channels | `project.midi` | ENTER/YES, CHANNELS | documented |
| T2 | Follow external clock | `project.midi` | ENTER/YES, SYNC: clock and transport receive | documented |
| T3 | Update the OS from the card | `project.system` | ENTER/YES, OS UPGRADE | documented |
| T4 | Update the OS over MIDI | `midi-upgrade` | send the `.syx` with Elektron's Transfer software, DIN only | documented |
| T5 | Run the self test | `test-mode` | | documented |
| T6 | Mount the card on a computer | `project.system` | ENTER/YES, USB DISK MODE | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | M4 | EMPTY RESET clears every unsaved pattern and part in the battery-backed RAM; the card is untouched | documented |
| K2 | `midi-upgrade` | the OS is rewritten; after an upgrade the OS may update the boot loader too, so don't switch off until it has started | documented |
| K3 | `project.system` | OS UPGRADE rewrites the OS; card tools can erase the card | documented |
| K4 | `test-mode` | what the test does beyond checking is not documented | inferred |

## Remote navigation

No. Notes and CCs reach the sequencer, the tracks, scenes and the recorders (and CC 61 asks for a dump of the audio
CCs), but nothing documented opens a page, presses a key or reads the screen. The browser emulator
[timhastie/octa-panel](https://github.com/timhastie/octa-panel) has a virtual panel for mod testing, not for a real unit
(reported).

## Open questions

| ID | Question |
|---|---|
| Q1 | Where EMPTY RESET ends (back in the startup menu or a normal start) |
| Q2 | What TEST MODE shows, page by page |


# Elektron Octatrack: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Octatrack DPS-1 user manual | OS 1.40A | Elektron (a copy on [manualsdir](https://www.manualsdir.com/manuals/657165/elektron-octatrack.html?page=153)) | every documented message, the menus, the startup menu |
| D2 | OS 1.40C release notes | 2025 | [Elektron](https://elektron.se/wp-content/uploads/2025/03/OCTATRACK_OS1.40C_readme.pdf) | the current release |
| D3 | Elektron support article on OS updates | — | [Elektron support](https://support.elektron.se/support/solutions/articles/43000568024) | the update routes |

## Firmware builds read

None.

## Tools

None of our own: this folder gathers other people's work.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [mxldyn/octamax](https://github.com/mxldyn/octamax) | the OS file format, CPU and DSP, the memory map (MKII) |
| A2 | [nordseele/octalab](https://github.com/nordseele/octalab) | mod development notes and memory caves (MKI) |
| A3 | [sambanks/octabam](https://github.com/sambanks/octabam) | the modular build most mods sit on |
| A4 | [repeat98/modwerk](https://github.com/repeat98/modwerk) | a mod shop and module SDK |
| A5 | [timhastie/octa-panel](https://github.com/timhastie/octa-panel), [markandrus/octemu](https://github.com/markandrus/octemu) | emulators |
| A6 | [ot-tools](https://gitlab.com/ot-tools/ot-tools), [jhw/octapy](https://github.com/jhw/octapy), [slevental/octaslice](https://github.com/slevental/octaslice), [KaiDrange/OctaChainer2](https://github.com/KaiDrange/OctaChainer2) | file formats |
| A7 | [altstrument: Octatrack](https://altstrument.org/devices/elektron-octatrack) | the catalogue: about 35 entries, listed in [boot-and-firmware.md](boot-and-firmware.md) |
| A8 | [elektronmods.com](https://elektronmods.com/), [modwerk.app](https://modwerk.app/) | where mod discussion moved |

We found no official SysEx specification, service manual or schematic, and no confirmation of the MKI's chips.
