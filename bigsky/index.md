# Strymon BigSky

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Strymon (Damage Control Engineering) |
| I2 | Model(s) covered | BigSky (2013), the original stereo reverb pedal: 12 reverb machines, 300 presets, MIDI IN and OUT on 5-pin DIN. **Not** the BigSky MX (2023), which is a different platform |
| I3 | Firmware studied | the update files for **1.11, 1.15, 1.19, 1.23, 1.44 and 1.49** (all issued by Strymon), read **for their SysEx framing only**: the image inside has not been unpacked or disassembled, so this folder has no addresses. The command set comes from Strymon's own open-source librarian, [strymon/spl](https://github.com/strymon/spl) |
| I4 | Units examined | one unit, panel only (Globals menu items seen, 30 Nov 2026); program change from a sequencer confirmed. No SysEx sent to it yet |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the user manual's MIDI specification (CCs, program change, banks), restated | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the whole Strymon SysEx set, from Strymon's own librarian source: preset read and write, private commands (reset, re-initialise, serial number) and the boot loader's update protocol. Nothing tried on a unit | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | the maker's specifications only; no chip identified, no memory map | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the update file format at message level, the boot-loader protocol with its two firmware banks, power-on keys, every release and what it changed; a test mode exists, entry unknown; the image itself not unpacked | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the 650-byte preset message (the only stored item seen off the unit) | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete at the level of pages, from the manual, with the Globals labels seen on a unit; a script can't see the screen, but presets, footswitches and knobs have MIDI | [menu-map.md](menu-map.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Strymon published the source of its own librarian ([strymon/spl](https://github.com/strymon/spl), 2013–2020): it names every SysEx opcode the TimeLine, Mobius and BigSky use, including ones no manual mentions | code |
| F2 | **Preset read and write over SysEx**: request `F0 00 01 55 12 03 63 hi lo F7`, write with `62`, a 650-byte message with the name at bytes 632–647 and a checksum at 648 | code |
| F3 | **Private commands** in the pedal's namespace: private reset `1B`, boot option `1C`, replace factory presets from RAM `1D`, re-initialise presets `1F`, write and read the serial number `20`/`21`, current state `22`, write a factory preset `65` | code (names; not tried) |
| F4 | **A boot loader with its own SysEx address (`42`) and two firmware banks**: bank info, activate and deactivate a bank, enable recovery, write a firmware packet, leave boot code | code |
| F5 | Every update file is a recording of that protocol: private reset, 1,279 × enable recovery, then 1,199 firmware packets of 319 bytes (1.49) and leave boot code | code (the files) |
| F6 | **A test mode exists** (the 1.15 release notes add a level test to it), but how to enter it is not known. No screen read or key press is known. The documented power-on keys are A+C (restore factory presets) and TYPE (reset Globals) | documented; entry not known |
| F7 | All six releases are still published by Strymon in a public file store, beside the TimeLine's and Mobius's; the current updater ships the same 1.49 file byte for byte | inferred (compared 20 Dec 2026) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Strymon BigSky: documented MIDI implementation

What Strymon documents, restated in our own words. The user manual's one-page MIDI specification is the whole of
it: CCs, program change and bank select. No SysEx is documented beyond the Preset Dump menu item.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | [BigSky user manual, Rev D (May 2019)](https://www.strymon.net/manuals/BigSky_UserManual_RevD.pdf), p. 20–21 (Globals), p. 23 (MIDI specification) | everything on this page |
| R2 | [BigSky firmware release notes](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/) | which build added which MIDI feature |

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Ports | 5-pin DIN MIDI IN and MIDI OUT; no USB | documented |
| C2 | Channel | one receive channel, 1–16, set in Globals. No omni | documented |
| C3 | Enables | Globals turn CC reception and program-change reception on and off separately | documented |
| C4 | MIDI OUT | THRU (input copied, nothing of its own), MERGE (input plus its own) or OFF (its own only); THRU and MERGE from 1.44 | documented |
| C5 | Presets | 100 banks × A, B, C = 300 presets; three MIDI banks (CC 0 = 0, 1, 2) of up to 128 programs, numbered A, B, C through each numbered bank: 00A = 0, 00B = 1, 00C = 2, 01A = 3 | documented |
| C6 | Power-on bank | always MIDI bank 0; send CC 0 before a program change for presets past 42B | documented |

## Messages

### Program change and bank

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | `Bn 00 0–2` | MIDI bank: 0 = 00A–42B, 1 = 42C–85A, 2 = 85B–99C | R1 | documented |
| M2 | `Cn pp` | load a preset in the current MIDI bank | R1 | documented; measured (a sequencer's program changes select presets, 30 Nov 2026) |

### Controls (CC, value range)

| ID | Control | CC | Range | Tag |
|---|---|---|---|---|
| K1 | TYPE encoder (machine) | 19 | 0–11 | documented |
| K2 | VALUE encoder | 20 | 0–1 | documented (what it does is not said) |
| K3 | Decay, Pre-Delay, Mix, Tone, Mod | 17, 18, 15, 3, 14 | 0–127 | documented |
| K4 | PARAM 1, PARAM 2 | 9, 16 | 0–127 | documented |
| K5 | Boost | 23 | 0–60 (±3 dB) | documented |
| K6 | Persist off/on | 22 | 0–1 | documented |
| K7 | Hold type: Freeze / Infinite | 70 | 0–1 | documented |
| K8 | Expression off/on (per preset) | 60 | 0–1 | documented |
| K9 | MIDI clock off/on (per preset) | 71 | 0–1 | documented |
| K10 | Footswitches A, B, C | 80, 82, 81 | down 0, up 127 | documented |
| K11 | Press-and-hold (Infinite / Freeze) | 97 | 0 off, 127 on | documented |
| K12 | Tap | 93 | any | documented |
| K13 | Expression pedal | 100 | 0–127 | documented |
| K14 | Bypass | 102 | 0 bypassed, 127 engaged | documented |

### Machine parameters (CC, value range)

| ID | Machine | Parameters | Tag |
|---|---|---|---|
| K15 | Room | Low End 61 (0–20), Size 59 (0–1), Diffusion 58 (0–20) | documented |
| K16 | Hall | Low End 39 (0–20), Size 40 (0–1), Mid 42 (0–20) | documented |
| K17 | Plate | Low End 69 (0–20), Size 68 (0–1) | documented |
| K18 | Spring | Low End 64 (0–20), Dwell 63 (0–3), number of springs 62 (0–2) | documented |
| K19 | Swell | Low End 65 (0–20), Rise 66 (0–22), Mode 67 (0–1) | documented |
| K20 | Bloom | Low End 31 (0–20), Length 32 (0–17), Feedback 30 (0–17) | documented |
| K21 | Cloud | Low End 38 (0–20), Diffusion 37 (0–20) | documented |
| K22 | Chorale | Vowel 33 (0–6), Resonance 34 (0–2) | documented |
| K23 | Shimmer | Shift 1 25 (0–27), Shift 2 26 (0–28), Amount 27 (0–18), Mode 28 (0–2), Low End 24 (0–20) | documented |
| K24 | Magneto | Low End 55 (0–20), Diffusion 56 (0–20), Heads 57 (0–2), Spacing 54 (0–1) | documented |
| K25 | Nonlinear | Low End 44 (0–20), Shape 46 (0–5), Diffusion 45 (0–20), Late Decay 47 (0–17), Late Level 48 (0–18), Mod Speed 43 (0–17) | documented |
| K26 | Reflections | Low End 52 (0–20), Location Y 50 (0–6), Location X 49 (0–6), Shape 51 (0–2) | documented |

### Clock and dumps

| ID | Message | Function | Tag |
|---|---|---|---|
| M3 | MIDI clock (`F8`) | with the preset's MIDI clock parameter on, sets pre-delay; on Magneto and Nonlinear it sets the decay instead. Added in 1.15, per preset from 1.44 | documented |
| M4 | Preset dump (Globals) | sends one preset or all 300 as SysEx, for another BigSky or a recorder. The format is not documented; it is the preset write of [midi-undocumented.md](midi-undocumented.md) | documented; code (the format) |

## Where the unit differs from the documents

| ID | Item | What | Tag |
|---|---|---|---|
| X1 | Globals | a unit on 1.44 or later shows a last Globals item, `MIDIST`, that the manual does not list. Strymon describes the same item for the TimeLine and Mobius as sending the preset's parameter CCs out of MIDI OUT ([Strymon: using MIDI](https://www.strymon.net/using-midi-control-pedals-2/)); not tried on a BigSky | measured (seen, 30 Nov 2026); reported |
| X2 | Start, Stop, Continue, Song Position | not mentioned anywhere; not tried | — |
| X3 | Default channel | not given in the manual; 1 according to Strymon's MIDI articles | reported ([Strymon: using MIDI](https://www.strymon.net/using-midi-control-pedals-2/)) |


# Strymon BigSky: undocumented MIDI

Everything here is SysEx that no BigSky manual describes. It comes from the source code of Strymon's own librarian,
[strymon/spl](https://github.com/strymon/spl) (`spl/DcMidiDevDefs.h`, `spl/DcBootControl.h`/`.cpp`,
`spl/DcPresetLib.cpp`, `spl/DcXferMachine.cpp`), which drives the TimeLine, Mobius and BigSky alike, and from the
update files Strymon issues. **Nothing on this page has been sent to a BigSky yet.** Where the code gives only a
name, the row says so.

## Summary

- One header for everything: `F0 00 01 55` (Strymon), then `12 dd` to talk to the running pedal (`dd` = `01`
  TimeLine, `02` Mobius, **`03` BigSky**, `04` a test device) or `42` to talk to the **boot loader**.
- **Presets** can be read and written one at a time (`63` request, `62` write, `65` factory write), so a script can
  back up, restore and edit presets without the panel's Preset Dump menu.
- **Private commands** reset the pedal, re-initialise or replace the factory presets, and read or write an
  electronic serial number. Their names come from the code; their exact data has not been seen.
- **The boot loader** has two firmware banks, recovery mode and a packet-write command; every Strymon update file
  is a recording of it (see [boot-and-firmware.md](boot-and-firmware.md)).
- Against the usual targets: **test mode**: it exists (the 1.15 release notes add a level test to it), its entry is not known; **screen read**: none known; **button press**: none
  beyond the documented footswitch CCs.

## Messages

### Identity

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 7E 7F 06 01 F7` → `F0 7E cc 06 02 00 01 55 12 00 03 00 v1 v2 v3 v4 F7` | universal identity request and reply: family `12 00`, model `03 00` = BigSky (TimeLine `01`, Mobius `02`), then four version bytes. The librarian's TimeLine example ends `00 3B 31 32 34`, where `31 32 34` is the ASCII of `124`, i.e. 1.24 | code; inferred (the version reading) |
| U2 | `F0 00 01 55 12 03 21 F7` | named "read serial number" (`MIDI_READ_ESN`) in the code. The librarian also sends it as a **ping**: device detection waits for any `F0 00 01 55` reply to it, and on slow MIDI interfaces it sends it around every preset transfer | code |

### Presets

| ID | Message | Function | Tag |
|---|---|---|---|
| U3 | `F0 00 01 55 12 03 63 hi lo F7` | request one preset; `hi lo` = preset number 0–299 as two 7-bit bytes. The reply is a U4 message, or `F0 00 01 55 12 03 62 hi lo 47 F7` if refused | code |
| U4 | `F0 00 01 55 12 03 62 hi lo` + 640 bytes + `F7` (650 bytes in all) | write one preset to slot `hi lo`. Answered `45` (written) or `46` (failed). Layout in [file-formats.md](file-formats.md) | code |
| U5 | `F0 00 01 55 12 03 65 hi lo …` | write one **factory** preset (the copy restored by power-on A+C). Strymon's factory-preset file is 100 of these | code; code (the file) |
| U6 | `F0 00 01 55 12 03 67 hi lo F7` | an alternative preset read: the reply (`67`) carries a 14-bit length at byte 11 and a shorter body, which the librarian pads back to the 650-byte form. Behind a build flag in the librarian; which firmware answers it is unknown | code |
| U7 | `… 12 03 64`, `… 12 03 66` | "enter save mode" and "destination bank name" | code (names only) |

### Private commands

| ID | Message | Function | Tag |
|---|---|---|---|
| U8 | `F0 00 01 55 12 03 1B F7` | **private reset**: restarts the pedal; sent first when entering the boot loader (U14). The bytes after `55` are the family and model from the identity reply | code; code (every update file starts with it) |
| U9 | `… 12 03 1C` | boot option | code (name only) |
| U10 | `… 12 03 1D` | replace the factory presets with the ones in RAM | code (name only) |
| U11 | `… 12 03 1F` | re-initialise the presets (as power-on A+C does, by its name) | code (name only); inferred (the comparison) |
| U12 | `… 12 03 20`, `… 12 03 21` | write and read the electronic serial number (ESN); answered `45` / `46` | code (names only) |
| U13 | `… 12 03 22` | get the current state | code (name only) |

### Boot loader (`F0 00 01 55 42 …`)

| ID | Message | Function | Tag |
|---|---|---|---|
| U14 | `42 11` → `42 11 00` / `01` / `02` | **enable recovery** (acknowledged / rejected / failed): keeps the pedal in its boot loader. Must arrive within about 300 ms of a private reset (U8); the librarian waits 100 ms after the reset, then repeats it every 20 ms, up to 40 times | code |
| U15 | `42 08`, `42 09` → `42 08`/`09` + 14 bytes, or `… 02 F7` | information on **firmware bank 0 / bank 1**; `02` = no valid image. An answer to `42 08` is also how the librarian tells it is talking to the boot loader | code |
| U16 | `42 02`, `42 03` → `… 00 F7` | activate bank 0 / bank 1 | code |
| U17 | `42 04`, `42 05` → `… 00 F7` | deactivate bank 0 / bank 1. The librarian always pairs them: activate one bank, deactivate the other | code |
| U18 | `42 0D 02 00 0F 0F 0F 0F 08` → the same + product id (two bytes) + two more | read the product and firmware ids | code |
| U19 | `42 0C …` → `42 0C 00` / `01` / `02` | **write a firmware packet** (good / bad packet / failed). Byte 8 asks for a status reply (`03` = reply) | code; code (the files: 319-byte packets) |
| U20 | `42 01` | **leave the boot loader** and start the application; the pedal then answers the identity request (U1) | code |

### Status codes

| ID | Byte | Name in the code | Tag |
|---|---|---|---|
| U21 | `45`, `46`, `47` | write succeeded, write failed, request failed | code |
| U22 | `70`–`75` | erase complete, flash program complete, program error, checksum error, transmission error, checksum good | code (names only) |
| U23 | `7A`, `7B` | flash: request packet, program ready | code (names only) |

## How it was found

Every opcode above is a named constant or a literal string in the librarian's source, which Strymon released under
the Apache 2.0 licence. The firmware itself has not been read, so the handlers have not been seen and the meaning
of the name-only rows is the code's naming, not observed behaviour. The update files were split into messages and
counted; their framing matches U8, U14, U19 and U20.

Other projects list some of the same bytes:
[keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) decodes the
preset body for all three pedals (its command table is its own guess, marked unconfirmed);
[gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) sends U3, U4 and a `12 dd 26`
request it calls "update display", whose answer it does not parse; and
[LeeAllenAF/cygnusX2](https://github.com/LeeAllenAF/cygnusX2/blob/main/docs/hardware/devices/strymon-timeline.md)
reports a TimeLine time-set message `12 01 6F` from Strymon support.

## Open questions

| ID | Question |
|---|---|
| Q1 | What do `12 03 26` (U6's neighbour in the editors) and `22` (current state) return: anything screen-like? |
| Q2 | The data of the private commands U9–U13 and what the pedal answers |
| Q3 | Is the ESN a serial number per unit, and is it checked anywhere (for example by the updater)? |
| Q4 | Does the BigSky answer the alternative read U6? |
| Q5 | The meaning of byte 6 (`00` or `08`) in the firmware packets |


# Strymon BigSky: hardware

No unit has been opened and no service document, schematic or board photo has been found. This page is the
maker's specifications.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | an Analog Devices **SHARC**, 366 MHz, quoted as 2.4 GFLOPS peak ([product page](https://www.strymon.net/product/bigsky/), [Strymon: DSP anyway](https://www.strymon.net/dsp-anyway/)); the part number is not given | documented |
| H2 | Converters | 24-bit, 96 kHz A/D and D/A | documented |
| H3 | Dry path | analogue, never converted; global choice of relay true bypass or analogue buffered bypass | documented |
| H4 | Audio I/O | two high-impedance inputs (1 MΩ), two outputs (100 Ω), maximum input +8 dBu, S/N 115 dB | documented |
| H5 | Other jacks | EXP (TRS: expression pedal or footswitch), MIDI IN and OUT (5-pin DIN), CAB FILTER switch | documented |
| H6 | Power | 9 V DC centre negative, at least 300 mA | documented |
| H7 | Platform | the TimeLine and Mobius are built on the same SHARC platform and share the updater, the boot-loader protocol and the preset message format | reported (Strymon support pages); code ([strymon/spl](https://github.com/strymon/spl)) |
| H8 | Not the MX | the BigSky MX (2023) replaced the SHARC with an 800 MHz tri-core ARM processor ([Guitar World](https://www.guitarworld.com/news/strymon-bigsky-mx-reverb-pedal)); nothing on this page applies to it | reported |

## Chips

None identified. Whether the SHARC is an ADSP-214xx part (the family the [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc)
Ghidra module covers) or an earlier SHARC generation is open. The boot loader's two firmware banks (see [boot-and-firmware.md](boot-and-firmware.md))
point to a flash memory holding two images (inferred).

## Memory map

Not known: no image has been unpacked.

## Sources

The product page, Strymon's DSP article and the user manual's specifications page; see [sources.md](sources.md).


# Strymon BigSky: boot and firmware

## Firmware images

Firmware is distributed as a SysEx file and installed over MIDI IN. Strymon issued these builds; all are still
downloadable (sizes and SHA-256 in [sources.md](sources.md)):

| ID | Build | Date | What changed (from Strymon's release notes) | Tag |
|---|---|---|---|---|
| B1 | 1.11 | Oct 2013 | not in the release notes (the earliest file in Strymon's store) | documented (the file) |
| B2 | 1.15 | Feb 2014 | MIDI clock added; **a level test added to the test mode**; fixes to MIDI preset loading above 255, PARAM display text and the Tone and Mod CCs | documented |
| B3 | 1.19 | Jun 2014 | Reverse coefficient fix and minor fixes | documented |
| B4 | 1.23 | Feb 2015 | MultiSwitch support on EXP (TAP, BANK, PRESET modes); `MIDICL` global to turn off clock response; preset-name display fix | documented |
| B5 | 1.44 | Nov 2017 | MIDI clock per preset (`MIDI CL` moves from Globals to the preset parameters); MIDI Through gains THRU (the old ON becomes MERGE); Nixie 1.0 support; first-cycle clock count fix | documented |
| B6 | 1.49 | Mar 2019 | MultiSwitch Plus support (the current release) | documented |

Dates and changes from Strymon's [release notes](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/); 1.11's date is its file's. The notes call 1.15 and 1.19 no longer available, but both files are still in Strymon's file store.

### The update file at message level

Each file is a fixed recording of the boot-loader protocol (the opcodes are in
[midi-undocumented.md](midi-undocumented.md)). For 1.49:

| ID | Messages | What | Tag |
|---|---|---|---|
| W1 | 1 × `F0 00 01 55 12 03 1B F7` | private reset of the running pedal | code (the file) |
| W2 | 1,279 × `F0 00 01 55 42 11 F7` | enable recovery, repeated so that one lands in the boot loader's window after the reset whatever the sender's timing | code (the file); inferred (why so many) |
| W3 | 1,199 × 319 bytes, plus two of 23 bytes and one of 167 bytes, `F0 00 01 55 42 0C …` | firmware packets; byte 6 is `00` or `08` | code (the file) |
| W4 | 1 × `F0 00 01 55 42 01 F7` | leave the boot loader | code (the file) |

1.11 has the same shape (2,423 messages). **Not yet examined:** how the 8-bit image is packed into 7-bit bytes,
each packet's header and checksum, whether the image is encrypted, and what the unpacked image is (an Analog
Devices SHARC boot stream would be the first guess; inferred, not checked).

## Boot sequence

| ID | At power-on | What happens | Tag |
|---|---|---|---|
| P1 | nothing held | the last active bank is shown | documented |
| P2 | A + C held, kept 5 s after start-up | `REINIT`: all 300 presets are replaced by the factory set (the first 100, repeated at 33B–66B and 66C–99C) | documented |
| P3 | TYPE encoder held | all Globals go back to their defaults ([Strymon FAQ](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/)) | documented |
| P4 | private reset (U8) then enable recovery (U14) within ~300 ms | the pedal stays in its boot loader | code |

**A test mode exists**: the 1.15 release notes say a level test was added to it. How it is entered is not documented and not known.

## Firmware update

| ID | Item | What | Tag |
|---|---|---|---|
| F1 | Route | MIDI IN (and OUT for the replies) from Strymon Update, or from any SysEx sender with no pause between messages: Strymon's own instructions name SysEx Librarian (macOS) and SendSX (Windows) | documented |
| F2 | Banks | the boot loader keeps **two firmware banks**, reports each one's state (`02` = invalid) and can activate one and deactivate the other | code |
| F3 | Checks | per packet: good / bad packet / failed; the status names include checksum errors and a checksum-good report | code (names) |
| F4 | Recovery | the updater has a "recovery" path: enter the boot loader by reset + enable recovery even when the application doesn't answer | code |
| F5 | Same file everywhere | 1.49 from the update zip, from the file store and inside Strymon Update 2.0.4.8 are byte-identical | inferred (compared 20 Dec 2026) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The packet format: packing, address, length, checksum; is the image encrypted? |
| Q2 | What the 14-byte bank-information reply holds (version, size, checksum?) |
| Q3 | Does a failed update fall back to the other bank by itself? |
| Q4 | Which SHARC, and does its boot stream match the Analog Devices loader format? |
| Q5 | How the test mode is entered (a power-on key, or a private command such as U9 boot option), and what its pages test |


# Strymon BigSky: file and filesystem formats

## Storage

| ID | Medium | What it holds | Tag |
|---|---|---|---|
| S1 | internal non-volatile memory (part not identified) | 300 user presets, a factory set of 100 (restored by power-on A+C), the Globals, and two firmware banks | documented (presets, Globals); code (factory set, two banks) |
| S2 | removable media | none | documented |

The only stored item ever seen off the unit is the preset, as a 650-byte SysEx message: the Preset Dump menu, the
librarian and Strymon's own preset files all use it. A `.syx` preset file is these messages back to back.

## Formats

### Preset message (650 bytes)

| ID | Bytes | Field | Tag |
|---|---|---|---|
| R1 | 0–3 | `F0 00 01 55` | code |
| R2 | 4–5 | `12 03` (family, BigSky) | code |
| R3 | 6 | opcode: `62` user preset, `65` factory preset | code |
| R4 | 7–8 | preset number, two 7-bit bytes high first: 0–299, counting 00A, 00B, 00C, 01A … | code; code (Strymon's 300-preset file runs 0–299 in order) |
| R5 | 9–631 | the preset's parameters, one 7-bit value per byte | code |
| R6 | 9 | the machine, 0–11 | code (all twelve values occur in Strymon's preset file); reported (the mapping below) |
| R7 | 632–647 | name, 16 ASCII characters, space-padded | code |
| R8 | 648 | checksum: the sum of bytes 9–647, each masked to 7 bits, masked to 7 bits | code; code (holds for all 300 presets of Strymon's user-preset file and all 100 of its factory-preset file) |
| R9 | 649 | `F7` | code |

The parameter layout beyond byte 9 has been worked out by
[keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) (reported):
machine at byte 9 in the order Bloom, Cloud, Chorale, Shimmer, Magneto, Nonlinear, Reflections, Room, Hall, Plate, Spring, Swell; Mix, Pre-Delay and Tone at 11–13, Mod at 17, the
decay in three 7-bit bytes at 75–77 (milliseconds); the machine's own parameters from byte 26, followed by a block
of common settings (boost, persist, hold type, expression on, toe and heel, MIDI clock). Its document gives every
machine's offsets and value tables. Its "command" and "preset number" readings of bytes 4–8 are its own guesses;
R2–R4 above are the librarian's.

[gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) carries its own per-machine
parameter map for the BigSky (`RITS.StrymonEditors.Core/Pedals/BigSky/BigSky.xml`), reported.


# Strymon BigSky: menu map

The panel's display modes and menus, for firmware 1.44 and later (1.44 moved MIDI clock from Globals into the
preset parameters). The rows come from the user manual (Rev D) and Strymon's support pages; the Globals labels
quoted in `code font` were seen on a unit (30 Nov 2026). Complete at the level of pages. How the PARAMS and Globals
menus are left is not documented and has not been watched, so no move leaves them; the test mode exists but its
way in is unknown.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route bigsky STATE` prints a
route.

## Panel

A 6-character display, two push encoders (TYPE, VALUE), six knobs, two assignable PARAM knobs, three footswitches
(A, B, C) with LEDs. A turn is written `TYPE turn`; a push `TYPE push`; a long push `TYPE hold`.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | TYPE turn | choose the reverb machine | CC 19, 0–11 | documented |
| C2 | TYPE push | step the display between bank, name and decay time | none | documented |
| C3 | TYPE hold | save the preset (opens the save page) | none | documented |
| C4 | VALUE turn | step through presets when the bank or name shows; fine-tune decay when the time shows; in menus, choose and change | CC 20, 0–1 (what it does is not documented) | documented |
| C5 | VALUE push | open the PARAMS menu; in a menu, select or confirm; on the save page, cancel | none | documented |
| C6 | VALUE hold | open the Globals menu; held while turning PARAM 1 or 2, assign the selected parameter to that knob | none | documented |
| C7 | DECAY, PRE-DELAY, MIX, TONE, MOD | the preset's main controls (PRE-DELAY is feedback on Magneto and Nonlinear) | CC 17, 18, 15, 3, 14 | documented |
| C8 | PARAM 1, PARAM 2 | each controls one assigned parameter of the current machine | CC 9, 16 | documented |
| C9 | A, B, C | engage or bypass that preset of the current bank; held, Infinite Sustain or Freeze while held | CC 80, 82, 81; CC 97 for the hold | documented |
| C10 | A+B, B+C | previous bank, next bank | none | documented |
| C11 | EXP jack | expression pedal, tap or MultiSwitch, per the Globals EXP mode | CC 100 (pedal), CC 93 (tap) | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> play: power
    off --> reinit: A and C held
    reinit --> play
    play --> params: VALUE push
    play --> globals: VALUE hold
    play --> save: TYPE hold
    params --> save: TYPE hold
    save --> play: TYPE push or A, B, C
    play --> bootloader: SysEx only
    bootloader --> play: SysEx only
```

## States

### Play

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `play.bank` | the bank number (`BANKnn` when the Globals preset-name display is off), with the active preset's LED lit: green active, amber edited, off bypassed | (home) | every knob; the machine (TYPE turn); the preset (VALUE turn, footswitches) | documented; measured (`BANKnn`, 30 Nov 2026) |
| S2 | `play.name` | the preset's name (6 characters, or scrolled, per the Globals setting) | TYPE push | as `play.bank` | documented |
| S3 | `play.time` | the decay time | TYPE push x2 | as `play.bank`; VALUE turn fine-tunes the decay | documented |

### Preset parameters (PARAMS)

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S4 | `params.list` | the name of a parameter | VALUE push | which parameter (VALUE turn): the machine's own (for example `DIFUSN` on Cloud), then Boost, Persist, Hold (`INFNTE` / `FREEZE`), Name, Expression on/off, `EP SET`, `MIDI CL` (1.44 on); the order is not documented. VALUE hold + PARAM 1/2 assigns the shown parameter to that knob | documented |
| S5 | `params.edit` | the value | VALUE push, VALUE push | the value (VALUE turn) | documented |
| S6 | `params.name` | the name, one character selected | VALUE push, VALUE push | the character (TYPE turn picks it, VALUE turn changes it); 16 characters | documented |
| S7 | `params.ep-heel` | `HEEL` | VALUE push, VALUE push | the knob positions for the pedal's heel | documented |
| S8 | `params.ep-toe` | `TOE` | VALUE push, VALUE push, VALUE turn | the knob positions for the pedal's toe | documented |

### Globals

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S9 | `globals.list` | the name of a global | VALUE hold | which global (VALUE turn): bypass mode, MIDI channel, MIDI CCs (`MIDICT`), MIDI patch change (`MIDIPA`), MIDI through, bank scroll limit, EXP mode, dry signal, spillover, preset names (`NAMES`), preset dump, and last `MIDIST` (not in the manual) | documented; measured (the quoted labels, 30 Nov 2026) |
| S10 | `globals.edit` | the value | VALUE hold, VALUE push | the value (VALUE turn): TRUE or BUFFERED bypass; CH 1–16; ON/OFF; THRU/MERGE/OFF; BNK 1–99; PEDAL/TAP/BANK/PRESET; NORMAL/KILL; OFF/ON; OFF/ON/SCROLL; preset dump EXIT, ALL or one preset 0A–99C (sends at once) | documented; inferred (that a push opens the value, as in PARAMS) |

### Saving, power-on and service

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S11 | `save` | the save page, at the current location | TYPE hold | the destination bank (VALUE turn) | documented |
| S12 | `reinit` | `REINIT` | power-on: A+C | nothing: the 300 presets are replaced by the factory set | documented |
| S13 | `bootloader` | not documented (Strymon's update instructions picture a loading message without giving its text) | remote: private reset then enable recovery | nothing: the boot loader takes SysEx only | code |
| S14 | `test-mode` | not documented | unknown | a level test (1.15 release notes); the rest unknown | documented |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `play.bank` | the last active bank | none | documented |
| M2 | `off` | power-on: A+C | `reinit` | keep holding 5 s after start-up | none | documented |
| M3 | `reinit` | wait | `play.bank` | | none | inferred |
| M4 | `off` | power-on: TYPE | `play.bank` | every global back to its default | none | documented ([Strymon FAQ](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/)) |
| M5 | `play.*` | TYPE push | next, wraps | | none | documented |
| M6 | `play.*` | VALUE turn | same | another preset (bank or name shown); finer decay (time shown) | program change; CC 0 for the MIDI bank | documented |
| M7 | `play.*` | A | same | engage or bypass preset A of the bank (B and C likewise) | CC 80 (B 82, C 81) | documented |
| M8 | `play.*` | A+B | same | previous bank (B+C: next bank) | none | documented |
| M9 | `play.*` | TYPE turn | same | another machine | CC 19 | documented |
| M10 | `play.*` | VALUE push | `params.list` | | none | documented |
| M11 | `params.list` | VALUE push | `params.edit` | a value parameter is shown | none | documented |
| M12 | `params.edit` | VALUE push | `params.list` | | none | inferred |
| M13 | `params.list` | VALUE push | `params.name` | Name is shown | none | documented |
| M14 | `params.name` | VALUE push | `params.list` | then TYPE hold to keep the name | none | documented |
| M15 | `params.list` | VALUE push | `params.ep-heel` | `EP SET` is shown | none | documented |
| M16 | `params.ep-heel` | VALUE turn | `params.ep-toe` | turned right | none | documented |
| M17 | `params.list` | VALUE+PARAM 1 | same | the shown parameter goes on PARAM 1 (PARAM 2 likewise) | none | documented |
| M18 | `play.*`, `params.*` | TYPE hold | `save` | | none | documented |
| M19 | `save` | TYPE push | `play.bank` | saved to the location shown | none | documented |
| M20 | `save` | A | `play.bank` | saved to slot A of the chosen bank (B, C likewise) | none | documented |
| M21 | `save` | VALUE push | back | cancelled | none | documented |
| M22 | `play.*` | VALUE hold | `globals.list` | | none | documented |
| M23 | `globals.list` | VALUE push | `globals.edit` | | none | inferred |
| M24 | `globals.edit` | VALUE push | `globals.list` | | none | inferred |
| M25 | `play.*` | remote: private reset then enable recovery | `bootloader` | enable recovery within ~300 ms of the reset | `F0 00 01 55 12 03 1B F7`, then `F0 00 01 55 42 11 F7` repeated | code |
| M26 | `bootloader` | remote: leave boot code | `play.bank` | | `F0 00 01 55 42 01 F7` | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Save an edited preset where it is | `save` | TYPE push | documented |
| T2 | Save to another slot | `save` | VALUE turn to the bank, then A, B or C | documented |
| T3 | Set the MIDI channel | `globals.edit` | on the MIDI channel item, VALUE turn | documented |
| T4 | Use it on an effects send (wet only) | `globals.edit` | dry signal KILL; MIX becomes the effect level | documented |
| T5 | Back up every preset over MIDI | `globals.edit` | preset dump ALL, with a SysEx recorder on MIDI OUT | documented |
| T6 | Put a parameter on a knob | `params.list` | show it, hold VALUE and turn PARAM 1 or 2 | documented |
| T7 | Set an expression pedal's sweep | `params.ep-heel` | set knobs, VALUE turn right, set knobs for the toe | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `reinit` | all user presets are replaced by the factory set | documented |
| K2 | M4 | all Globals return to their defaults (MIDI channel included) | documented |
| K3 | `save`, M19, M20 | overwrites the preset in the destination slot | documented |
| K4 | `bootloader` | a firmware update in progress; interrupted, the pedal is left to the boot loader's recovery | code; inferred (the consequence) |

## Remote navigation

Partly. No screen read and no key press are known, so a script can't move between menu pages or see where the unit
is. It doesn't need to for most things: program change and CC 0 choose any preset, CCs set every knob, machine and
machine parameter and the footswitches, and SysEx reads and writes whole presets (see
[midi-undocumented.md](midi-undocumented.md)). Globals have no remote control except by the private commands,
whose data is not known.

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `bootloader` | the application isn't running: no CC, program change or preset SysEx is answered | yes (M25) | `F0 00 01 55 42 01 F7` (M26); a power cycle presumably also restarts the active bank | code; inferred (the power cycle) |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the PARAMS and Globals menus are left (a TYPE push, a timeout, VALUE hold?) |
| Q2 | The display labels of the Globals items not yet recorded, and the order of the PARAMS list |
| Q3 | How the test mode is entered, and its pages |
| Q4 | What CC 20 (VALUE encoder, 0–1) does |
| Q5 | What the display shows in the boot loader |


# Strymon BigSky: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | BigSky user manual | Rev D, May 2019 | [strymon.net](https://www.strymon.net/manuals/BigSky_UserManual_RevD.pdf), linked from the [BigSky support page](https://www.strymon.net/support/bigsky/) | controls, Globals, power-on keys, MIDI specification, specifications |
| D2 | BigSky factory preset settings | March 2014 | [strymon.net](https://www.strymon.net/documents/BIGSKY_Factory_Presets.pdf) | the factory set (not reproduced here) |
| D3 | BigSky firmware revision release notes | page as of 20 Dec 2026 | [strymon.net](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/) | builds, dates, changes, the test mode's level test |
| D4 | Firmware Update Procedure (TimeLine, Mobius, BigSky) | 2014, inside the 1.49 update zip | [bigsky_firmware_1v49.zip](https://www.strymon.net/downloads/bigsky/bigsky_firmware_1v49.zip) | the update route |
| D5 | How to perform a factory reset on BigSky, TimeLine and Mobius | support FAQ | [strymon.net](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/) | the Globals reset (TYPE at power-on) |
| D6 | Using MIDI to control your Strymon pedals | blog article | [strymon.net](https://www.strymon.net/using-midi-control-pedals-2/) | default channel; the `MIDIST` item on sibling pedals |
| D7 | BigSky product page; "DSP anyway" | web pages | [product page](https://www.strymon.net/product/bigsky/), [DSP anyway](https://www.strymon.net/dsp-anyway/) | the SHARC and its clock |
| D8 | Strymon Update | 2.0.4.8 (June 2026) | [Strymon Update support page](https://www.strymon.net/support/strymon-update-2/) | the current updater; its bundled BigSky file |

## Firmware builds read

All issued by Strymon. Read for their message framing only. The file-store links are Strymon's own public bucket
(`https://strymon.s3.amazonaws.com/pkgs/`), which its updaters use.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| W1 | 1.11 | 372,554 | `0d03c42860a50f37c2471e5478cb47cfaf1cdc55bb1f32a12166967818ab4c9b` | [1203_0111_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_fw.syx) |
| W2 | 1.15 | 376,159 | `965f3dc0bccedc18342bc9adb4d4497cf437a6caaa950e94856d9eb17837168f` | [1203_0115_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0115_fw.syx) |
| W3 | 1.19 | 376,159 | `03b8f043d25806fca8e66745d826b82b312ad1fff62a320d00cb3d48cfe455f4` | [1203_0119_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0119_fw.syx) |
| W4 | 1.23 | 377,371 | `5f1f767c86d4211c6881b5c581c981e8bfd04fdea430200f70e8d71d3a797bcf` | [1203_0123_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0123_fw.syx) |
| W5 | 1.44 | 390,298 | `7c6387cb83e8ad658715c99b2ee05013ba0101ea91c2360995277f56101f5431` | [1203_0144_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0144_fw.syx); also [bigsky_firmware_1v44.syx](https://strymon.s3.amazonaws.com/human_fw/bigsky_firmware_1v44.syx) (same file) |
| W6 | 1.49 | 391,662 | `964584b9075d76cac9e3725beb1319c54c6baffd62b9e45a485620a29a36377b` | [1203_0149_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0149_fw.syx); the same file is `BIGSKY 1v49.syx` in the [1.49 zip](https://www.strymon.net/downloads/bigsky/bigsky_firmware_1v49.zip) and `1203_0149_fwu.syx` inside Strymon Update 2.0.4.8 |
| W7 | factory presets (with 1.11) | 65,000 | `c78d9fbe9f4d8b64c0baff206f842255d026341de3fb1786e0305e97885ae205` | [1203_0111_fp.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_fp.syx); also in the 1.49 zip. Read for its framing and checksums only |
| W8 | user presets (with 1.11) | 195,000 | `43e56e8ee2542add07d590af90bc69f6f628b11d4a78592a008c6eed8a749175` | [1203_0111_up.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_up.syx); also in the 1.49 zip. Read for its framing and checksums only |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [strymon/spl](https://github.com/strymon/spl), Strymon Librarian 0.9.4.x (Qt, Apache 2.0 headers) | the source of every SysEx opcode on these pages |
| T2 | Strymon Nixie 1.0.0.3 and Strymon Librarian 0.9.4.44 installers, from Strymon's file store | checked for bundled firmware: none |
| T3 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) SHARC module, built from [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc) (ADSP-214xx, with a loader for Analog Devices boot streams) | ready for the image; not yet used |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [strymon/spl](https://github.com/strymon/spl) | Strymon's own librarian for TimeLine, Mobius and BigSky, open source: identity, preset read and write, private commands, the boot loader and updater |
| A2 | [keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) | a browser decoder of TimeLine, Mobius and BigSky preset dumps, with a byte-by-byte layout of every machine |
| A3 | [gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) | a Windows editor (C#, 2014) for the three pedals: preset fetch and push, a per-machine BigSky parameter map |
| A4 | [willdaly/BigSky](https://github.com/willdaly/BigSky) | a `.midnam` file of the factory preset names for sequencers |
| A5 | [LeeAllenAF/cygnusX2 TimeLine notes](https://github.com/LeeAllenAF/cygnusX2/blob/main/docs/hardware/devices/strymon-timeline.md) | a TimeLine time-set SysEx from Strymon support and a request list quoted from a BigSky forum thread |
| A6 | [levinelson/bigskymx-mcp](https://github.com/levinelson/bigskymx-mcp) | the **BigSky MX**'s USB SysEx protocol and preset format: a different platform, listed for comparison |
| A7 | [gravestench/pd-bigsky-reverb](https://github.com/gravestench/pd-bigsky-reverb) | a Pure Data reverb modelled on the BigSky's sound: not about the firmware |

No teardown, board photo, service document or ROM dump of the BigSky was found (searched 20 Dec 2026, including
[DBWBP's EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) and
[The Synth Dump](https://thesynthdump.com/)).
