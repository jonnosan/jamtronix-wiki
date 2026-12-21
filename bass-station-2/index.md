# Bass Station II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation (Focusrite) |
| I2 | Model(s) covered | Bass Station II (also sold as AFX Station and Bass Station II Swifty Edition — same hardware, variant firmware) |
| I3 | Firmware studied | AFX-era build **4.14.19 (675)** read in full (the AFX feature set), with **4.14 (673)** and **4.15 (696)** compared, and a **pre-AFX build (reports v1.605)** as the baseline that shows what AFX added. Addresses are for build 675 unless noted |
| I4 | Units examined | none — all read from the firmware images, nothing tried on hardware |
| I5 | Findings as of | 17 December 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete (CC/NRPN, program change, patch & AFX SysEx, tuning) | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | the SysEx message-class architecture, several undocumented commands, the Identity Reply, the AFX overlay body format — all code-read | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | ARM Cortex-M3 / STM32F1-class, from the code (no schematic found) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | SysEx-streamed update into a separate bootloader; reboot-to-loader command found | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | patch dump, AFX overlay slot/bank, tuning tables | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the running synth, from the code and the guide: all 25 keys' pages, recording, overlays, the power-on calibration; the bootloader's menu is only reported; no remote navigation, but every page can be set by message | [menu-map.md](menu-map.md) |

## Main findings

- **Every BS2 SysEx message is `F0 00 20 29 00 <class> …`**, and the byte after the `00` protocol byte is a
  **message-class selector** the maker never documents: `0x33` is the whole documented command set, but the
  firmware also serves `0x70` (version query), **`0x71` (reboot into the firmware-update bootloader)**, `0x74`
  (**analogue calibration and key-velocity tables**, read and write) and `0x75` (**write the analogue calibration to flash**).
  **Do not send `0x74` or `0x75`: they are not tuning messages, and together they replace the factory calibration.** [code]
- **A single SysEx reboots the synth into its update bootloader**: `F0 00 20 29 00 71 00 33 F7` sets a
  battery-backed flag and triggers a CPU reset. A firmware file starts with the same command, with a version field added. [code]
- Under class `0x33`, alongside the documented patch/AFX commands there are **undocumented commands**: a write of the
  16-byte globals block, **which includes the pitch and mod wheel calibration**, and a partial read (`0x04`/`0x44`; **do not
  send `0x04`**), a panel-report mode (`0x45`), an LED and display lamp test (`0x46`), a SysEx bank-select (`0x50`, AFX), and
  in 4.15 an **eight-command overlay-editor block (`0x51`–`0x58`)** with read-back of the 16-byte overlay records and the
  MIDI channel. [code]
- The BS2 **answers a Universal Device Identity Inquiry** (`F0 7E … 06 01`) — undocumented — with manufacturer
  `00 20 29`, family `0x0033`. [code]
- The **AFX overlay format** is byte-mapped here for the first time: each overlay is an 81-byte slot, 8 banks of
  25 in flash, and the 106-byte export/import frame is standard MIDI 7-bit packing of that slot. [code]
- The AFX overlay commands `0x49`–`0x4F` were **added in the v4.14 update** (absent in the pre-AFX build); the
  `0x51`–`0x58` editor commands were **added in v4.15** — both dated by comparing the images. [code]
- **No remote front panel**: nothing reads the 7-segment display or injects a key press over MIDI. Pitch and
  mod wheel calibration is in the separate bootloader's power-on menu; an **automatic analogue calibration is in the
  application**, started by holding both LFO waveform buttons at power-on ([menu-map.md](menu-map.md), H6). [code / reported]

Provenance tags are explained in the [top-level README](../README.md#provenance).

## Sources

[sources.md](sources.md).


# Bass Station II: documented MIDI implementation

What Novation documents, restated in our own words. The byte-level SysEx below is from Novation's own
"New Features" guides (v2.5 and v4.14); the base synth CC/NRPN list is from the user guide. Where a documented
message behaves differently in the code, that is under "Where the unit differs".

## Sources

User Guide v5.0; the v2.5 and v4.14 "New Features" guides (byte-level SysEx and the added NRPNs). Details and
links in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Manufacturer ID | `00 20 29` (Novation / Focusrite) |
| V2 | Product SysEx frame | `F0 00 20 29 00 33 00 <cmd> … F7` — `00 33` = BS2 product id, the `00` after it = message-protocol version |
| V3 | Channel | one channel 1–16 for both transmit and receive, stored |
| V4 | 14-bit controllers | MSB:LSB CC pairs for the finer parameters |
| V5 | Patch value encoding (in a patch dump) | an 8-bit value splits across two 7-bit bytes: byte1 = value÷2, byte2 = 0 (even) or 0x40 (odd); decode value = byte1×2 + byte2÷64 |
| V6 | Program change | patches 0–127 (0–63 factory, 64–127 user); bank select not documented |

## Messages

### CC and NRPN (base synth)

Nearly every panel control has a CC or NRPN (full list: user guide pp. 71–74). The most useful:

| ID | CC | parameter | ID | CC | parameter |
|---|---|---|---|---|---|
| M1 | 5 | portamento time | M2 | 7 | patch volume |
| M3 | 16:48 | filter frequency | M4 | 82 | filter resonance |
| M5 | 83 / 84 / 106 | filter type / shape / slope | M6 | 85 | filter mod-env depth |
| M7 | 20:52 / 21:53 / 22:54 | osc1 / osc2 / sub level | M8 | 23:55 / 24:56 / 25:57 | noise / ring / ext level |
| M9 | 70 / 75 | osc1 / osc2 range | M10 | 27:59 / 30:62 | osc1 / osc2 coarse |
| M11 | 90–93 | amp env A/D/S/R | M12 | 102–105 | mod env A/D/S/R |
| M13 | 18:50 / 19:51 | LFO1 / LFO2 speed | M14 | 88 / 89 | LFO1 / LFO2 wave |
| M15 | 108 / 109 | arp on / latch | M16 | 119 / 118 / 111 | arp rhythm / note mode / octaves |
| M17 | 64 | sustain | M18 | 94 / 114 | distortion / filter overdrive |

Aftertouch (channel pressure) and pitch bend are both received and sent. Many further parameters are NRPNs
(MSB 0): oscillator waveforms, LFO sync values, envelope triggering, mod-wheel/aftertouch routing, sequencer
retrigger.

### SysEx command set (class `0x33`)

Frame `F0 00 20 29 00 33 00 <cmd> … F7`. "Since" is the firmware the command was first documented/present in
(see [midi-undocumented.md](midi-undocumented.md) for how the version was dated).

| ID | cmd | message | since |
|---|---|---|---|
| S1 | `40` | request current patch → device replies with the patch dump (`00`) | v1.x |
| S2 | `41 nn` | request patch nn → device replies with a patch dump (`01`) | v1.x |
| S3 | `47` | set greeting/splash text (`01` + ASCII) or disable (`00`) | v2.5 |
| S4 | `48` | save the tuning tables | v2.5 |
| S5 | `49` | AFX: clear current overlay bank | v4.14 |
| S6 | `4A` | AFX: save current overlay bank | v4.14 |
| S7 | `4B nn mm` | AFX: copy overlay (dest nn, src mm) | v4.14 |
| S8 | `4C nn` | AFX: clear single overlay | v4.14 |
| S9 | `4D nn mm` | AFX: move overlay (dest nn, src mm; source cleared) | v4.14 |
| S10 | `4E nn <data>` | AFX: import overlay nn (106-byte frame) | v4.14 |
| S11 | `4F nn` | AFX: export/dump overlay nn → 106-byte reply (import format) | v4.14 |

The patch dump itself (`00` current, `01 nn` for patch nn) is emitted by the On-Key Global Dump too. Novation does
not publish the patch dump's byte layout; it is in [file-formats.md](file-formats.md) (from [francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx) + the code).

### Tuning (MIDI Tuning Standard)

| ID | message | function | since |
|---|---|---|---|
| T1 | `F0 7F <id> 08 02 tt ll [kk xx yy zz] …` | real-time single-note retuning into table tt (0–8), ll notes | v2.5 |
| T2 | `B0 64 03 65 00 06 tt …` | select the current tuning table by RPN (tt 0–8; 9 is taken as 8, though Novation's note says 0–9) | v2.5 |

9 tuning tables, the last 8 saveable. Scala-style retuning is possible.

### NRPN additions by version

| ID | NRPN (MSB 0) | parameter | since |
|---|---|---|---|
| N1 | 0:107 / 0:108 / 0:109 / 0:110 / 0:111 | paraphonic / filter tracking / amp-env retrigger / mod-env retrigger / osc tuning error | v2.5 |
| N2 | 0:112 / 0:116 | AFX overlay bank select / overlay write-protect | v4.14 |
| N3 | 0:113 / 0:114 / 0:115 / 0:117 / 0:118 | glide divergence / fixed-duration amp env / fixed-duration mod env / amp-env retrigger count / mod-env retrigger count | v4.14 |
| N4 | 0:77 / 0:84 | sub-oscillator fine / coarse tune (extended sub) | v4.14 |

## Where the unit differs from the documents

| ID | Point | Detail | Tag |
|---|---|---|---|
| W1 | SysEx `48` | stores tuning tables 1–8, as documented; the panel's SAVE on the tuning page runs the same code | code |
| W2 | The documented AFX overlay set stops at `0x4F` | The firmware has a further command `0x50` (SysEx bank-select) and, in v4.15, `0x51`–`0x58` — none documented ([midi-undocumented.md](midi-undocumented.md)) | code |
| W3 | Transport | The guide does not mention Start/Stop/Continue or Song Position; the arp/sequencer is started by notes, and neither transport nor SPP is acted on. The unit can send it: FUNCTION + ARP ON sends Start or Stop, and clock while started | documented; code |
| W4 | Panel transmit | Every panel edit is transmitted as the CC or NRPN that sets it (CC via `B0`, NRPN via CC 98 then 6), plus pitch bend and channel pressure | code |


# Bass Station II: undocumented MIDI

What the firmware does on MIDI beyond Novation's documents. **All read from the firmware images; none tried on a
unit.** Anchored on the AFX build **4.14.19 (675)**, with the pre-AFX build (reports v1.605), **4.14 (673)** and
**4.15 (696)** compared to date each feature. "Since (diff)" means the version was pinned by comparing those
images; "Since (guide)" means the oldest image read already had it, so the date is Novation's, not ours.

> **Three of these messages can do lasting harm.** Class `0x75` and command `04` overwrite the synth's calibration in flash
> at once, with no check, and class `0x74` changes what `0x75` stores. None of them is for tuning. Don't send them. [code]

## Summary

| ID | Find | Since | Tag |
|---|---|---|---|
| X1 | The SysEx dispatcher reads **byte[5] as a message-CLASS selector**: `0x33`, `0x70`, `0x71`, `0x74`, `0x75` — the documents only ever show `0x33` | ≤pre-AFX | code |
| X2 | **`F0 00 20 29 00 71 00 33 F7` reboots the synth into its update bootloader** (sets a battery-backed flag, then a CPU reset); a firmware file starts with the same command, with a version field added | ≤pre-AFX | code |
| X3 | Class `0x70` = a **version query**: the bootloader's and the application's version words, five nibbles each | ≤pre-AFX | code |
| X4 | Class `0x74` = **analogue calibration and key-velocity tables** (read, set one, load), class `0x75` = **write the calibration to flash**. Not tuning; **do not send** | ≤pre-AFX | code |
| X5 | Undocumented class-`0x33` commands: **`04`/`44`** globals block write/read (**`04` overwrites the wheel calibration**), **`45`** panel-report mode, **`46`** LED and display lamp test | ≤pre-AFX | code |
| X6 | **`50`** = set the AFX overlay bank over SysEx (the SysEx twin of NRPN 0:112) | v4.14 (diff) | code |
| X7 | v4.15 adds an **eight-command overlay-editor block `51`–`58`**, including **read-back** commands (`54` reads a 16-byte config slot, `58` reads the MIDI channel) | v4.15 (diff) | code |
| X8 | The BS2 **answers a Universal Device Identity Inquiry** (undocumented) | ≤pre-AFX | code |
| X9 | The AFX overlay commands `49`–`4F` were **added in v4.14** (absent in the pre-AFX image); their 106-byte body decodes to an 81-byte slot ([file-formats.md](file-formats.md)) | v4.14 (diff) | code |
| X10 | **No remote front panel**: nothing reads the 7-segment display or injects a panel key over MIDI | all | code |

## Messages

### The message-class selector (byte[5])

Every frame is `F0 00 20 29 00 <class> …`. After matching the 5-byte prefix `F0 00 20 29 00`, the dispatcher
switches on byte[5]. The set is byte-identical across the pre-AFX and all AFX builds [code]:

| ID | byte[5] | what it does | tag |
|---|---|---|---|
| C1 | `0x33` `'3'` | the documented patch/config/overlay command set (byte[6] = proto 0, byte[7] = command) | code |
| C2 | `0x70` `'p'` | version query → a `0x70` reply, 19 bytes: bootloader version word, then application version word (five nibbles each; build 675 = `00 00 06 07 05`), then `0C 01` | code |
| C3 | `0x71` `'q'` | **reboot into the bootloader** (see X2 and [boot-and-firmware.md](boot-and-firmware.md)); gated on length ≥ 9, byte[6] = 0, byte[7] = `0x33` | code |
| C4 | `0x74` `'t'` | **analogue calibration.** Length 7 = read (31-byte reply, 24 of the 32 calibration bytes); 9 = set one calibration byte (`nn` 0–31, `vv`), effective at once; 264 = load one of two 128-value tables that turn key speed into velocity (RAM only). **Not tuning. Do not send the 9- or 264-byte form** | code |
| C5 | `0x75` `'u'` | **writes the 32-byte analogue calibration from RAM to flash**, replacing what the factory stored. No arguments, no check. **Do not send** | code |

Any other byte[5] value is dropped.

### Undocumented class-`0x33` commands (byte[7])

Alongside the documented commands ([midi-documented.md](midi-documented.md)), these are present but undocumented
[code]:

| ID | cmd | behaviour | since |
|---|---|---|---|
| D1 | `04 00 <16 bytes>` | overwrites the **globals block** and stores it: MIDI channel, master tune, input gain, two settings not identified, and the **pitch and mod wheel calibration** (bytes 6–15). The length is not checked, so a short message stores leftovers from the receive buffer. The calibration needs bytes above `7F`, which SysEx cannot carry. **Do not send** | ≤pre-AFX |
| D2 | `44` | reads the globals block; the 18-byte reply holds only the first 8 of its 16 bytes, so it is not a backup | ≤pre-AFX |
| D3 | `45 01 01` / `45 01 00` | panel-report mode on / off (RAM only). While on, controls that have no CC are sent as `F0 00 20 29 00 33 00 45 00 cc hh ll F7`, and SAVE does nothing on the unit | ≤pre-AFX |
| D4 | `46 01` / `46 02` / `46 00` | lamp test: every LED and display segment lit / a changing pattern / off | ≤pre-AFX |
| D5 | `50 nn` | set the AFX overlay bank (internal parameter 0x68 = NRPN 0:112 over SysEx) | v4.14 (diff) |
| D6 | `51`–`58` | v4.15 overlay-editor block over a table of 16-byte records, numbered 1–25 and stored per bank by `4A`: `51` clear-all, `52` clear-one, `53` write-16, **`54` read-16 back** (26-byte reply, sent as command `53`), `55`/`56` set one value each in the overlay in use, `57` select, **`58` returns the MIDI channel** (10-byte reply) | v4.15 (diff) |

The patch-dump commands also accept **two body lengths** — 122 bytes (`0x7a`) and 154 bytes (`0x9a`) — the longer
being the current form; both are parsed [code]. Commands `0x42`/`0x43` are unimplemented in every build.

### Universal SysEx

| ID | message | behaviour | tag |
|---|---|---|---|
| U1 | **Device Identity Inquiry** `F0 7E <dev> 06 01 F7` (dev `0x7F` = broadcast) | the synth **replies** with a 17-byte Identity Reply `F0 7E 00 06 02 00 20 29 33 00 00 00 vv vv vv vv F7` — manufacturer `00 20 29`, **family `0x0033`**, member `0x0000`, the last four bytes are the build number, one digit each (675 = `00 06 07 05`). Undocumented | code (template read directly) |
| U2 | **MTS real-time single-note tuning** `F0 7F <id> 08 02 …` | accepted into the 9 tuning tables (see midi-documented T1); `7F 7F 7F` = no-change is skipped, table ≥ 9 rejected | code |
| U3 | master volume (`7F … 04 01`), GM on/off, MMC, non-real-time tuning (`7E … 08 xx`) | **not handled** — only U1 and U2 on the universal path | code |

## How it was found

Four firmware images were decoded from their SysEx-stream distribution files and placed as ARM Cortex-M3 images
at `0x08003020` ([boot-and-firmware.md](boot-and-firmware.md)), then disassembled and decompiled. The receive
path was followed from the generic MIDI byte parser (which buffers `F0`…`F7` and hands each complete frame to a
callback) to the SysEx dispatcher, and the class/command switches read off directly.

Each feature's **version** was dated by comparing the images: the AFX overlay commands `49`–`4F` and the bank-
select `50` are absent in the pre-AFX image and present from build 673 (v4.14); the editor block `51`–`58` is
absent in 675 and present in 696 (v4.15). Features already in the oldest (pre-AFX) image — the message-class
architecture, the Identity Reply, the config/settings commands — can only be dated to "≤ pre-AFX" from the images;
where Novation's own guides name a version (greeting, microtuning, the v2.5 NRPNs) that is used instead.

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the Identity Reply on a unit |
| Q3 | What globals bytes 2 (NRPN 64:7, 0–12) and 4 (NRPN 64:20) do |
| Q6 | Whether sending `71` actually drops a unit into the loader (risky — recovery is the loader itself) |


# Bass Station II: hardware

No service manual or schematic for the Bass Station II was found, and the MCU part number is in no primary source
(the published teardown photos are too low-resolution to read the markings). The facts below are from the firmware
image unless tagged otherwise.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **ARM Cortex-M3** (Thumb-2 throughout; the vector table and reset handler are textbook Cortex-M) | code |
| H2 | CPU class | **STM32F1-class**: 48 KB SRAM, flash at `0x08000000`, the F1 backup domain and peripheral layout | code; inferred (exact part) |
| H3 | Synth | fully analogue monophonic (paraphonic mode) voice: 2 oscillators + sub, noise, ring mod, external in, multimode filter, amp/mod envelopes, 2 LFOs, distortion/overdrive | documented |
| H4 | Controls | 25-key velocity keyboard with aftertouch; arpeggiator; 32-step sequencer; near-complete CC/NRPN control surface | documented |
| H5 | Ports | 5-pin DIN MIDI In/Out (no Thru); class-compliant USB-B (MIDI + power, no USB audio; MIDI does not bridge USB↔DIN) | documented |
| H6 | Variants | Bass Station II, AFX Station, Bass Station II Swifty Edition — same hardware, variant firmware/panel graphics | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F1-class MCU | host CPU, MIDI, panel, voice control | flash `0x08000000`; SRAM `0x20000000` (48 KB; initial SP `0x2000C000`) | code; inferred (part) |
| C2 | Backup domain | holds the bootloader-entry flag | BKP_DR1 `0x40006C04`, PWR_CR `0x40007000` | code |
| C3 | Cortex-M system control | the reset used by the reboot-to-loader command | SCB AIRCR `0xE000ED0C` (key+SYSRESETREQ `0x05FA0004`) | code |
| C4 | Analogue voice | the oscillators, filter and VCAs are analogue, controlled by the MCU ("digital modulators" for the LFOs); no separate sound DSP in the image | documented; code (no DSP code) |

## Memory map

The application starts at flash `0x08003000`, above the bootloader. Offsets below are offsets in the decoded file, whose
first byte belongs at `0x08003020`; the file's last 32 bytes are the start of the vector table and belong at `0x08003000`.

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `0x08003000`–`0x08010A9F` | the application (build 675; 673 ends at `0x08010A7F`, 696 at `0x0801077F`, the pre-AFX build at `0x0801015F`) | code |
| A2 | `0x08003020`–`0x0800312F` (image `+0x000`–`+0x10F`) | the live vector table from entry 8 on. Entries 0 to 7, with the SP and reset vector, are the file's last block | code |
| A3 | `0x08003130` (image `+0x110`) | the version word, which is the build number: 605 = `0x0605`, 673 = `0x0673`, 675 = `0x0675`, 696 = `0x0696` | code |
| A4 | `0x08003134` (image `+0x114`) | ASCII `"Main"` — the application-partition name | code |
| A5 | `0x08003138` (image `+0x118`) | a second copy of the vector table: initial SP `0x2000C000`, reset handler (675 `0x080034C1`; 696 `0x080032C5`). In the live table at `0x08003000` the reset entry is `0x08003475` (696: `0x08003271`) | code |
| A6 | SRAM `0x20000000` | 48 KB; the stack top is `0x2000C000`; the MIDI parser keeps two per-port receive structs here | code |
| A7 | flash above the app | not part of the firmware file: `0x0801A800` analogue calibration; `0x0801B000` patches, 128 × 128 bytes; `0x0801F000` globals; `0x0801F800` the four sequences; `0x08020000` tuning tables 1–8; `0x08020800` greeting | code |
| A8 | flash, AFX overlays | 8 banks at `(bank+0x41)*0x800`, bank 1–8, so `0x08021000`–`0x08024FFF`, 2,048 bytes each, 25 overlay slots of 81 bytes per bank ([file-formats.md](file-formats.md)); v4.15 adds a 400-byte table per bank at `(bank+0x49)*0x800` | code |

The SysEx header templates and the Identity-Reply template are constant data in flash (the Identity template reads
directly in every build).

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | The firmware images (pre-AFX v1.605, 4.14/673, 4.14.19/675, 4.15/696), decoded and disassembled | every address |
| Z2 | Novation, Bass Station II User Guide and the v2.5 / v4.14 New-Features guides | specifications, the documented surface |

Details in [sources.md](sources.md).


# Bass Station II: boot and firmware update

Read from the firmware images; nothing tried on a unit. The **application** is here; a separate **bootloader**
(not contained in the application image, so not read) receives updates and holds the service menu with the pitch and mod wheel
calibration. The analogue calibration is in the application (B5).

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Distribution | Firmware is **not published as a standalone file**. A pre-AFX build is bundled inside Novation's legacy "Librarian & Firmware Updater" desktop app; the AFX builds are served by Novation Components, which downloads the image and streams it to the synth over MIDI SysEx | reported |
| F2 | Builds read | pre-AFX (reports **v1.605**), **v4.14 (673)**, **v4.14.19 (675)**, **v4.15 (696)**. 4.14 and 4.14.19 are near-identical (first difference a few bytes into the vector area, same reset vector); 4.15 is a recompile. Sizes and SHA-256 in [sources.md](sources.md) | measured; reported |
| F3 | Container | the distribution file is a **stream of SysEx messages**, `F0 00 20 29 00 <type> … F7`, addressed to **bootloader** function ids (not the running OS's `0x33`): `0x71` start (carries a per-build version field), `0x72` data, `0x73` final data (the first 32 bytes of the application: initial SP and reset vector), `0x76` end (ASCII `"Firmware"` + a 32-bit checksum/signature, nibble-packed) | code (from the files) |
| F4 | Packing | each `0x72`/`0x73` message carries **32 image bytes** packed as a continuous **MSB-first 7-bit bitstream** (37 payload bytes = 259 bits; unpacked per message). The decode is validated by the ARM Cortex-M vector table it produces — a default handler address repeated across ~100 aligned slots | code |
| F5 | Image format | a flat ARM Cortex-M image for an application at `0x08003000`; the file's first byte belongs at `0x08003020`. Header at offset `0x110` (version word, ASCII `"Main"`), a second vector table at `0x118` ([hardware.md](hardware.md)) | code |

## Boot sequence

| ID | Step | Detail | Tag |
|---|---|---|---|
| B1 | Loader first | A bootloader (outside the application image) runs at reset, checks a battery-backed flag, and either stays in loader mode to receive an update stream or launches the application | inferred (from the flag + the reset handler); code |
| B2 | Launch app | the application's vector table is at `0x08003000` (SP `0x2000C000`, then the reset entry) | code |
| B3 | Power-on service menu | Holding **Save + Patch-Value-Left + Patch-Value-Right at power-on** shows `btl` (bootloader); pressing the right arrow three times reaches `cAL`, a pitch/mod-wheel calibration routine | reported (maker support article) |
| B4 | Service menu not in the app | The application contains no `btl`/`cAL` strings, so B3 is inferred to live in the bootloader. The application reads the wheel calibration from its globals block, and SysEx `04` overwrites it ([midi-undocumented.md](midi-undocumented.md)) | code; inferred |
| B5 | Analogue calibration | holding **both LFO waveform buttons at power-on** runs an automatic calibration in the application. **It replaces the stored calibration even if it fails**, and ends only at the power switch. Flash is written only at the end, so switching off before `End` or `Err` shows keeps the old one | code |

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Entry | The **only** path into update mode in the application is a single SysEx, **`F0 00 20 29 00 71 00 33 F7`** (message class `0x71`, gated on length ≥ 9, byte[6] = 0, byte[7] = `0x33`). It sets bit 0 of the battery-backed register BKP_DR1 (after unlocking it via PWR_CR), runs a short transmit-drain delay, then performs an ARM `SYSRESETREQ` (`0x05FA0004` → SCB AIRCR) and spins | code |
| U2 | Then | the reboot hands control to the bootloader, which reads the flag, stays in loader mode and consumes the `0x72`/`0x73`/`0x76` stream (F3). There is no power-on key combo for this in the application | code; inferred |
| U3 | Stream | the update is sent as the SysEx container in F3; the end message carries a 32-bit checksum/signature over the transfer (not identified) | code |
| U4 | Clearing the flag | the application sets the flag but no caller clears it, implying the bootloader clears it after a successful update (so a failed update does not trap the unit) | inferred |

## Custom firmware feasibility

The application image is understood to the point of judging feasibility, and no further (checksums are not solved).
The image format, load base and vector layout are known; the update **checksum/signature in the end message is not
identified** and was not pursued. The bootloader itself was not dumped, so the loader's acceptance checks are
unknown. Building and flashing a modified image is therefore **not established** — it would need the bootloader's
image and its verification logic.

## Open questions

| ID | Question |
|---|---|
| Q1 | The bootloader image: the `btl`/`cAL` menu and the end-message checksum — needs a chip or boot dump |
| Q2 | Whether sending the `71` SysEx actually reboots a unit into the loader (recovery is the loader itself) |
| Q3 | Whether `0x73` is sent last so that an interrupted update leaves no valid start (inferred), and what the loader does then |


# Bass Station II: file and filesystem formats

The user data the synth stores and how. The firmware container is in
[boot-and-firmware.md](boot-and-firmware.md); the SysEx that carries these over the wire is in the midi-* files.

## Storage

All user data lives in the MCU's on-chip flash (there is no removable media and no USB mass storage). The firmware
update rewrites only the lower application region; the pages above it hold persistent user data and survive an
update [code].

| ID | Item | Where | Reached by | Tag |
|---|---|---|---|---|
| S1 | Patches | flash patch store, 128 patches (0–63 factory, 64–127 user) | Program Change; On-Key Dump; SysEx `40`/`41`/`00`/`01` | code; documented |
| S2 | AFX overlays | 8 banks in flash at `(bank+0x41)*0x800`, 2,048 bytes/bank | AFX SysEx `49`–`4F`; key recall; NRPN 0:112 bank-select | code |
| S3 | Tuning tables | 9 tables in RAM, 1–8 stored in flash | MTS SysEx; saved by `48` or SAVE on the tuning page | code; documented |
| S4 | Globals: MIDI channel, tune, input gain, wheel calibration | 16-byte records at `0x0801F000` | the On-Key global pages, NRPN 64:n, SysEx `04`/`44` (**don't send `04`**, [midi-undocumented.md](midi-undocumented.md)) | code |
| S5 | Greeting | `0x08020800` | SysEx `47` | code; documented |
| S6 | Analogue calibration | 32 bytes at `0x0801A800` | the power-on calibration; SysEx classes `0x74`/`0x75` (**do not send**) | code |

## Formats

### Patch dump

The patch SysEx is `F0 00 20 29 00 33 00 <00|01> … F7`. The firmware accepts **two body lengths — 122 and 154
bytes** — the 154-byte form being the current one; the current-patch dump the synth emits is 154 bytes [code].
Novation does not document the byte layout. The **byte-by-byte parameter offset table is prior art**
([francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx)): a fixed-offset bitfield map (not CC/NRPN-indexed), a 16-byte
ASCII patch name near the end, and the two-byte value encoding (byte1 = value÷2, byte2 = 0 or 0x40) confirmed in
the dump builder here [reported; code (the two lengths and the encoding)].

### AFX overlay slot

New here — Novation's documents give the `4E`/`4F` SysEx frame ([midi-documented.md](midi-documented.md), S10 and S11) but not the body. Read from the code [code; the per-field
parameter names are inferred]:

| ID | Field | Detail |
|---|---|---|
| O1 | Slot size | **81 bytes** (`0x51`): byte[0] = occupied flag (`0x00` written, `0xFF` empty), then 80 bytes of patch-parameter image |
| O2 | Payload grouping | the 80 bytes are blitted from three contiguous live-patch RAM regions (52 + 20 + 8 bytes); the groups correspond to the guide's "overlay parameter list" (osc sync/waves/ranges/tunings, mixer, filter, envelopes, LFOs, arp, fx) but are not named field-by-field in the code |
| O3 | SysEx body | the `4E`/`4F` frame is **106 bytes**: 8-byte header + **96 bytes of standard MIDI 7-bit packing** (12 blocks of [1 high-bits byte + 7 data bytes]) + `F7`, decoding to the 81-byte slot |
| O4 | Bank layout | 8 banks, 25 slots each (25 × 81 = 2,041 ≤ 2,048); current bank in RAM, loaded on bank change; bank select = NRPN 0:112 / SysEx `50`, write-protect = NRPN 0:116 |
| O5 | Key recall | MIDI notes 48–72 (C2–C4, 25 keys) map to overlay 0–24; an empty slot is initialised from the current patch |
| O6 | Index quirk | export accepts slots 0–25; import, copy, move and clear do **not check** the number, and above 24 they write past the bank in RAM. Use 0–24 only |

### v4.15 overlay-config table

v4.15 adds a separate **25 × 16-byte overlay-config table** (400 bytes) managed by SysEx `51`–`58`: clear-all,
clear-one, write-16, read-16-back, set one value, select, read the MIDI channel (see [midi-undocumented.md](midi-undocumented.md),
D6) [code].

### Tuning tables

9 tables of per-note retuning, written by MTS real-time SysEx; tables 1–8 are saved to flash by `48` or by SAVE on the
tuning page. Table 0 is reset at every power-on [code; documented].


# Novation Bass Station II: menu map

How to reach every page and mode of the front panel, for the AFX firmware **v4.14** (build 675). The pages and their
order were read from the firmware and compared with the user guide and the v2.5 and v4.14 feature notes; builds 673
(v4.14) and 696 (v4.15) have the same pages, and a pre-AFX build has all but the ones marked v4.14. The map is complete
for the running synth. The bootloader's own menu is known only from a support article. **Nothing here has been tried on
a unit.**

There are no menus: the 25 keys are the menu. **Hold FUNCTION and press a key to open its page**, and press the same key
again, with FUNCTION still held, for the second, third and fourth page that some keys have. Only one thing is printed
above each key; the extra pages are not. The format is explained in [the template](../TEMPLATE/menu-map.md);
`python3 menumap.py route bass-station-2 STATE` prints a route.

## Panel

The display has three seven-segment characters. Keys are numbered from the left, black keys included: KEY 1 is the
lowest C, KEY 13 middle C, KEY 25 the top C.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PATCH <, PATCH > | (PATCH/VALUE) previous and next patch; on a page, the value; in a save, the destination | program change; the page's message | documented |
| C2 | SAVE | stores the patch, on the second press. On the pages `o` and `t` it stores overlays or tuning tables; on any other page it does nothing | a patch dump sent with its number is stored there (N4) | documented; code (the other pages) |
| C3 | FUNCTION | (FUNCTION/EXIT) held with a key: opens its page. Alone: leaves a page, aborts a save. Pressing it alone in `patch` shows nothing | none | documented; code (the last point) |
| C4 | KEY 1 to KEY 25 | play; with FUNCTION, the pages; with TRANSPOSE, the shift. The key that opens a page makes no sound, and then the keyboard plays again | notes play, but don't open pages | documented |
| C5 | OCTAVE -, OCTAVE + | keyboard up or down an octave | CC 117 | documented; code (the CC) |
| C6 | TRANSPOSE | held with a key: shift in semitones | none | documented |
| C7 | ARP ON | arpeggiator or sequencer on and off; LEGATO while recording; with FUNCTION, MIDI Start and Stop | CC 108 | documented; code (Start, Stop) |
| C8 | LATCH | holds the notes; REST while recording; with FUNCTION, arp MIDI routing | CC 109 | documented; code (routing) |
| C9 | ARP MODE | 8 positions: UP, DOWN, UPDN, UPDN2, PLAYED, RANDOM, RECORD, PLAY | CC 118: 0 to 3; 4 PLAYED, 5 RANDOM, **6 PLAY, 7 RECORD** | documented; code (the values) |
| C10 | ARP OCTAVES | 4 positions: octaves, or (SEQ) which of the four sequences | CC 111 | documented |
| C11 | TEMPO, RHYTHM | 40 to 240 BPM; 32 patterns. While an external clock runs, turning TEMPO shows the clock's BPM instead | none; CC 119 | documented |
| C12 | COARSE, FINE | oscillator tuning; with FUNCTION, the sub-oscillator's (v4.14) | CC 27:59, 26:58 or 30:62, 29:61; NRPN 0:84, 0:77 | documented |
| C13 | OSC SELECT, LFO DELAY/SPEED, ENV SELECT, NOISE/RING/EXT, pulse width source | switches that choose what the shared knobs edit. They change neither sound nor display | none, but see N9 | documented; code |
| C14 | The other knobs, buttons and faders | edit the sound directly | their CC or NRPN, see [midi-documented.md](midi-documented.md) | documented |
| C15 | ORG. VALUE | two arrow LEDs: which way to turn to get back to the stored value | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> patch: power-on
    patch --> save: SAVE
    save --> patch: SAVE writes, FUNCTION aborts
    patch --> onkey: FUNCTION + a key
    onkey --> patch: FUNCTION, or 10 s
    onkey --> onkey: the same key again
    patch --> dump: FUNCTION + top C
    dump --> patch: FUNCTION
    patch --> arp_pattern: ARP ON
    arp_pattern --> patch: ARP ON
    arp_pattern --> seq_play: ARP MODE to PLAY
    seq_play --> arp_pattern: ARP MODE to UP
    patch --> seq_record: ARP MODE to RECORD
    seq_record --> seq_play: ARP MODE to PLAY, stores
    patch --> overlay: FUNCTION + TRANSPOSE
    overlay --> patch: release
    off --> bootloader: SAVE and both PATCH buttons held
    patch --> bootloader: SysEx
    off --> calibration: both LFO WAVEFORM buttons held
```

The pages, saving, dumping and the overlay copy work the same from `arp_pattern` and `seq_play`, and the arpeggiator
keeps running under them. From `seq_record` none of them opens.

## States

"You see": a page **flashes its value**; only the later pages of a key start with a letter. The letter and a one-digit
value stand apart with a blank between (`P 0`), where the documents print a dash (`P-0`): documented and code disagree.
Other things that show for a moment are in N10.

In "Path", `FUNCTION+KEY 16 x3` means: hold FUNCTION, press KEY 16 three times, then let go of both. "Since" is the
firmware that brought the page. A setting is stored with the patch when you save the patch, unless the row says global.

| ID | State | You see | Path | Set here | Set by MIDI | Since | Tag |
|---|---|---|---|---|---|---|---|
| S1 | `patch` | the patch number, `0` to `127`, steady | (home) | every knob, switch and fader edits the sound at once | program change | all | documented |
| S2 | `save` | a patch number, flashing | SAVE | the place to save to, `0` to `127` | none | all | documented |
| S3 | `arp.pattern` | the patch number; ARP ON lit, ARP MODE at UP to RANDOM | ARP ON | RHYTHM (`1` to `32`), ARP OCTAVES (`1` to `4`), TEMPO (`40` to `240`) | CC 108 = 1 and CC 118 = 0 to 5; CC 119; CC 111; tempo has none | all | documented; code |
| S4 | `seq.play` | the patch number; ARP ON lit, ARP MODE at PLAY | ARP ON, ARP MODE=PLAY | SEQ picks the sequence (`1` to `4`), RHYTHM its timing | CC 108 = 1 and CC 118 = 6; CC 111 | all | documented; code (that ARP ON must be lit) |
| S5 | `seq.record` | `rEC` (the guide: `rec`), then `S-1` to `S-4`, then the number of steps, `0` to `32`; a dash after it = that step is tied to the next; `rSt` for a moment after a rest. **ARP ON and LATCH blink together** | ARP MODE=RECORD | notes, rests and ties of the sequence chosen with SEQ | CC 118 = 7 | all | documented; code (`S-n`, `rSt`, the blinking) |
| S6 | `onkey.mod-wheel-filter.amount` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 1 | (C, Mod Wh: Filter Freq) how far the mod wheel moves the filter frequency | NRPN 0:94 | all | documented; code (the NRPN) |
| S7 | `onkey.mod-wheel-filter.tracking` | `F 0` to `F 7` | FUNCTION+KEY 1 x2 | filter key tracking: 0 full, 7 none | NRPN 0:108 | v2.5 | documented; code |
| S8 | `onkey.mod-wheel-lfo1-pitch` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 2 | (C#, Mod Wh: LFO 1 to Osc Pitch) mod wheel to LFO 1 vibrato | NRPN 0:70 | all | documented; code |
| S9 | `onkey.mod-wheel-lfo2-filter` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 3 | (D, Mod Wh: LFO 2 to Filter Freq) mod wheel to LFO 2 filter sweep | NRPN 0:71 | all | documented; code |
| S10 | `onkey.mod-wheel-osc2-pitch` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 4 | (D#, Mod Wh: Osc 2 Pitch) mod wheel to oscillator 2 pitch | NRPN 0:78 | all | documented; code |
| S11 | `onkey.aftertouch-filter` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 5 | (E, Aftertouch: Filter Freq) aftertouch to filter frequency | NRPN 0:74 | all | documented; code |
| S12 | `onkey.aftertouch-lfo1-pitch` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 6 | (F, Aftertouch: LFO 1 to Osc Pitch) aftertouch to LFO 1 vibrato | NRPN 0:75 | all | documented; code |
| S13 | `onkey.aftertouch-lfo2-speed` | -64 to 63 (the guide: -63 to +63) | FUNCTION+KEY 7 | (F#, Aftertouch: LFO 2 Speed) aftertouch to LFO 2 speed | NRPN 0:76 | all | documented; code |
| S14 | `onkey.keysync-lfo1` | `OFF` or `On` | FUNCTION+KEY 8 | (G, LFO: Keysync LFO 1) LFO 1 restarts with every key | NRPN 0:89 | all | documented; code |
| S15 | `onkey.keysync-lfo2` | `OFF` or `On` | FUNCTION+KEY 9 | (G#, LFO: Keysync LFO 2) LFO 2 restarts with every key | NRPN 0:93 | all | documented; code |
| S16 | `onkey.speed-sync-lfo1` | `SPd` or `SYc` (the guide: `Snc`) | FUNCTION+KEY 10 | (A, LFO: Speed/Sync LFO 1) whether the LFO 1 knob sets a free speed or a clock division | NRPN 0:88 (the guide gives 0:87, which is the division itself) | all | documented; code (`SYc`, the NRPN) |
| S17 | `onkey.speed-sync-lfo2` | `SPd` or `SYc` (the guide: `Snc`) | FUNCTION+KEY 11 | (A#, LFO: Speed/Sync LFO 2) the same for LFO 2 | NRPN 0:92 (the guide gives 0:91, the division itself) | all | documented; code (`SYc`, the NRPN) |
| S18 | `onkey.slew-lfo1` | `0` to `127` | FUNCTION+KEY 12 | (B, LFO: Slew LFO 1) rounds off the LFO 1 waveform | NRPN 0:86 | all | documented; code |
| S19 | `onkey.slew-lfo2` | `0` to `127` | FUNCTION+KEY 13 | (middle C, LFO: Slew LFO 2) the same for LFO 2 | NRPN 0:90 | all | documented; code |
| S20 | `onkey.pitch-bend.range` | `-24` to `24` | FUNCTION+KEY 14 | (C#, Oscillator: Pitch Bend Range) pitch wheel range in semitones; negative turns the wheel round. 12 in an init patch | CC 107 | all | documented; code |
| S21 | `onkey.pitch-bend.osc-error` | `E 0` to `E 7` | FUNCTION+KEY 14 x2 | random tuning error per note: 0 none, 7 most | NRPN 0:111 | v2.5 | documented; code |
| S22 | `onkey.osc-sync.sync` | `OFF` or `On`; the SYNC 1-2 LED follows | FUNCTION+KEY 15 | (D, Oscillator: Osc 1-2 Sync) oscillator 2 synced to oscillator 1 | CC 110 | all | documented; code |
| S23 | `onkey.osc-sync.paraphonic` | `P 0` or `P 1` | FUNCTION+KEY 15 x2 | paraphonic mode: the two oscillators play two keys | NRPN 0:107 | v2.5 | documented; code |
| S24 | `onkey.velocity-amp.amount` | `-63` to `63` | FUNCTION+KEY 16 | (D#, Velocity: Amp Env) velocity to amp envelope depth | CC 112 | all | documented; code |
| S25 | `onkey.velocity-amp.retrigger` | `r 0` or `r 1` | FUNCTION+KEY 16 x2 | the amp envelope starts again when its decay ends | NRPN 0:109 | v2.5 | documented; code |
| S26 | `onkey.velocity-amp.count` | `c 0` to `c16` | FUNCTION+KEY 16 x3 | how many times it repeats; 0 = for ever. Needs retrigger at 1 | NRPN 0:117 | v4.14 | documented; code |
| S27 | `onkey.velocity-amp.fixed` | `d 0` or `d 1` | FUNCTION+KEY 16 x4 | fixed-length sustain, set by the decay fader; overrides retrigger | NRPN 0:114 | v4.14 | documented; code |
| S28 | `onkey.velocity-mod.amount` | `-63` to `63` | FUNCTION+KEY 17 | (E, Velocity: Mod Env) velocity to mod envelope depth | CC 113 | all | documented; code |
| S29 | `onkey.velocity-mod.retrigger` | `r 0` or `r 1` | FUNCTION+KEY 17 x2 | the mod envelope starts again when its decay ends | NRPN 0:110 | v2.5 | documented; code |
| S30 | `onkey.velocity-mod.count` | `c 0` to `c16` | FUNCTION+KEY 17 x3 | how many times it repeats; 0 = for ever. Needs retrigger at 1 | NRPN 0:118 | v4.14 | documented; code |
| S31 | `onkey.velocity-mod.fixed` | `d 0` or `d 1` | FUNCTION+KEY 17 x4 | fixed-length sustain, set by the decay fader; overrides retrigger | NRPN 0:115 | v4.14 | documented; code |
| S32 | `onkey.vca-limiter` | `0` to `127` | FUNCTION+KEY 18 | (F, VCA: Limiter) output limiter | CC 95 | all | documented; code |
| S33 | `onkey.arp-swing.swing` | `3` to `97` (the guide: 1 to 99); 50 is straight | FUNCTION+KEY 19 | (F#, Arp: Swing) arpeggiator and sequencer swing | CC 116 | all | documented; code; documented and code disagree on the range |
| S34 | `onkey.arp-swing.overlay-bank` | `o 0` to `o 8` | FUNCTION+KEY 19 x2 | the AFX overlay bank on top of this patch; 0 = none. SAVE here writes the bank | NRPN 0:112 | v4.14 | documented; code |
| S35 | `onkey.arp-seq-retrig.retrig` | `OFF` or `On` | FUNCTION+KEY 20 | (G, Arp: Seq Retrig) the sequence starts again every two bars | NRPN 0:106 | all | documented; code |
| S36 | `onkey.arp-seq-retrig.overlay-protect` | `r 0` or `r 1` | FUNCTION+KEY 20 x2 | 1 = overlays can be played but not changed | NRPN 0:116 | v4.14 | documented; code |
| S37 | `onkey.midi-channel` | `1` to `16` | FUNCTION+KEY 21 | (G#, Global: MIDI Channel) the one channel used for sending and receiving. **Global**, stored when you leave the page, if the last press changed it (H12) | NRPN 64:4 (undocumented) | all | documented; code (the NRPN, when it is stored) |
| S38 | `onkey.local` | `On` or `OFF` | FUNCTION+KEY 22 | (A, Global: Local) whether keys and panel play the sound. Global, **never stored**: On at every power-on | CC 122, value 99 = On, 33 = Off; other values ignored | all | documented; code (the CC values) |
| S39 | `onkey.tune.fine` | `-50` to `50` | FUNCTION+KEY 23 | (A#, Global: Tune) master tuning in cents. **Global**, stored when you leave the page, if the last press changed it (H12) | NRPN 64:6, 0 to +50 only (undocumented) | all | documented; code (the NRPN, when it is stored) |
| S40 | `onkey.tune.table` | `t 0` to `t 8` | FUNCTION+KEY 23 x2 | the tuning table used by this patch; 0 = normal. SAVE here stores the tables 1 to 8 (N8) | RPN 3 (`t` number as the value) | v2.5 | documented; code |
| S41 | `onkey.input-gain.gain` | the guide: `-10` to `60` dB, 0 = unity; the code shows `0` to `62` in steps of 2 | FUNCTION+KEY 24 | (B, Global: Input Gain) gain of EXT IN. **Global**, stored when you leave the page, if the last press changed it (H12) | NRPN 64:28 (undocumented) | all | documented; code; documented and code disagree on the range |
| S42 | `onkey.input-gain.glide-divergence` | `g 0` to `g15` | FUNCTION+KEY 24 x2 | how much slower oscillator 2 glides than oscillator 1 | NRPN 0:113 | v4.14 | documented; code |
| S43 | `dump.one` | `onE`, flashing | FUNCTION+KEY 25 | (top C, Global: Dump) ready to send the patch being edited | SysEx `40` (N4) | all | documented; code |
| S44 | `dump.all` | `ALL`, flashing (the guide: `All`) | FUNCTION+KEY 25, PATCH > | ready to send all 128 patches | SysEx `41`, 128 times (N4) | all | documented; code |
| S45 | `overlay.copy` | no text of its own: the display stays as it was | FUNCTION+KEY 19 x2, PATCH >, FUNCTION, FUNCTION+TRANSPOSE | copy and paste of AFX overlays, while FUNCTION and then TRANSPOSE are held and a bank is selected | none | v4.14 | documented; code |
| S46 | `overlay.source` | `CPY` | FUNCTION+KEY 19 x2, PATCH >, FUNCTION, FUNCTION+TRANSPOSE, hold KEY | the key held is the overlay to copy | SysEx `4B` copies (N6) | v4.14 | documented; code |
| S47 | `overlay.pasted` | `PSt` (the guide: `PST`) | FUNCTION+KEY 19 x2, PATCH >, FUNCTION, FUNCTION+TRANSPOSE, hold KEY, second KEY | pasted to the key just pressed; more keys can follow | SysEx `4B` copies (N6) | v4.14 | documented; code |
| S48 | `bootloader.btl` | `btl` | power-on: SAVE+PATCH <+PATCH > | nothing | none | not known | reported (maker support article) |
| S49 | `bootloader.cal` | `cAL` | power-on: SAVE+PATCH <+PATCH >, PATCH > x3 | pitch and mod wheel calibration | none | not known | reported (maker support article) |
| S50 | `bootloader.update` | not known | remote: reboot into the updater | waits for a firmware file | SysEx class `71` (M87) | all | code; inferred (that it waits) |
| S51 | `calibration.running` | numbers, changing by themselves | power-on: LFO 1 WAVEFORM+LFO 2 WAVEFORM | nothing: an automatic analogue calibration | none; the unit sends `F2 step value` as it goes | all builds read | code |
| S52 | `calibration.result` | `End`, or `Err` taking turns with the number of the failed step | power-on: LFO 1 WAVEFORM+LFO 2 WAVEFORM, wait | nothing; only the power switch leaves it | none | all builds read | code |

There is no page for factory reset, for an init patch or for the firmware version [code]. Patches 64 to 127 leave the
factory as copies of the init patch, and the factory sounds come back from Novation Components [documented].

## Moves

"Remote" is for MIDI channel 1. Messages can set any value, but none opens a page.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | off | power-on | `patch` | patch 0 is loaded and its edit buffer is fresh. A greeting text scrolls first if one is stored (v2.5 on) | none | documented |
| M2 | `patch`, `arp.pattern`, `seq.play` | PATCH > | same | next patch; stops at 127; held = faster. Drops unsaved edits | a program change picks any patch | documented; code (the stop) |
| M3 | `patch`, `arp.pattern`, `seq.play` | PATCH < | same | previous patch; stops at 0 | a program change picks any patch | documented; code (the stop) |
| M4 | `patch` | remote: select patch 0 | same | the last byte is the patch, `00` to `7F`; drops unsaved edits | `C0 00` | documented |
| M5 | `patch`, `arp.pattern`, `seq.play` | SAVE | `save` | not while ARP MODE is at RECORD | none | documented; code (the exception) |
| M6 | `save` | PATCH > | same | next destination; its patch can be played to hear what would be lost, and knobs do nothing | none | documented; code (the knobs) |
| M7 | `save` | PATCH < | same | previous destination | none | documented |
| M8 | `save` | SAVE | `patch` | **writes** the sound to the number shown, then selects that patch; a short animation runs. No question | none | documented; code (what is selected) |
| M9 | `save` | FUNCTION | `patch` | nothing written; the edited sound is back | none | documented |
| M10 | `save` | wait | `patch` | about 7 s without a press; as FUNCTION | none | code (1000 ticks); inferred (the seconds) |
| M11 | `patch` | ARP ON | `arp.pattern` | ARP MODE at UP to RANDOM | `B0 6C 01` | documented; code |
| M12 | `patch` | ARP ON | `seq.play` | ARP MODE at PLAY | `B0 6C 01 B0 76 06` | documented; code |
| M13 | `arp.pattern`, `seq.play` | ARP ON | `patch` | switches off; the LED goes out | `B0 6C 00` | documented; code |
| M14 | `arp.pattern` | ARP MODE=PLAY | `seq.play` | a key starts the sequence; the key of its first note gives the original pitch | `B0 76 06` | documented; code |
| M15 | `seq.play` | ARP MODE=UP | `arp.pattern` | any of UP, DOWN, UPDN, UPDN2, PLAYED, RANDOM; remote 0 to 5, PLAYED is 4 | `B0 76 00` | documented; code |
| M16 | `patch`, `arp.pattern`, `seq.play`, `save`, `onkey.*`, `dump.*` | ARP MODE=RECORD | `seq.record` | closes a page and cancels a save; the message starts Record but leaves the page or the save open. Nothing is erased yet | `B0 76 07` | documented; code (the closing, the erasing) |
| M17 | `seq.record` | KEY | same | records a step, up to 32. **The first one after entering, or after turning SEQ, erases the old sequence** | a note, if arp routing is `In` and ARP ON is on (N7) | documented; code (the erasing) |
| M18 | `seq.record` | LATCH | same | (marked REST) records a rest; the first one erases too | `B0 6D 01`, which also switches LATCH on in the patch | documented; code (the erasing, the message) |
| M19 | `seq.record` | ARP ON | same | (marked LEGATO) ties the last step to the next, or unties it; needs a step | `B0 6C 01`, which also switches ARP ON on in the patch | documented; code |
| M20 | `seq.record` | ARP OCTAVES | same | (marked SEQ) another of the four sequences; the one just recorded is stored | `B0 6F 02` for sequence 2; the value is the number | documented; code (the storing); inferred (the value) |
| M21 | `seq.record` | ARP MODE=PLAY | `patch` | ARP ON was off before; **this is when the recording is stored**. Any other position stores too | `B0 76 06` | documented; code (the storing) |
| M22 | `seq.record` | ARP MODE=PLAY | `seq.play` | ARP ON was lit before | `B0 76 06` | documented; code (the storing) |
| M23 | `seq.record` | PATCH > | `patch` | loads the next patch and leaves Record **without storing** the recording. PATCH < likewise | none | code |
| M24 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 1 | `onkey.mod-wheel-filter.amount` | key C | none | documented |
| M25 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 1 x2 | `onkey.mod-wheel-filter.tracking` | key C; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M26 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 2 | `onkey.mod-wheel-lfo1-pitch` | key C# | none | documented |
| M27 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 3 | `onkey.mod-wheel-lfo2-filter` | key D | none | documented |
| M28 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 4 | `onkey.mod-wheel-osc2-pitch` | key D# | none | documented |
| M29 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 5 | `onkey.aftertouch-filter` | key E | none | documented |
| M30 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 6 | `onkey.aftertouch-lfo1-pitch` | key F | none | documented |
| M31 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 7 | `onkey.aftertouch-lfo2-speed` | key F# | none | documented |
| M32 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 8 | `onkey.keysync-lfo1` | key G | none | documented |
| M33 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 9 | `onkey.keysync-lfo2` | key G# | none | documented |
| M34 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 10 | `onkey.speed-sync-lfo1` | key A | none | documented |
| M35 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 11 | `onkey.speed-sync-lfo2` | key A# | none | documented |
| M36 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 12 | `onkey.slew-lfo1` | key B | none | documented |
| M37 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 13 | `onkey.slew-lfo2` | key middle C | none | documented |
| M38 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 14 | `onkey.pitch-bend.range` | key C# | none | documented |
| M39 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 14 x2 | `onkey.pitch-bend.osc-error` | key C#; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M40 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 15 | `onkey.osc-sync.sync` | key D | none | documented |
| M41 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 15 x2 | `onkey.osc-sync.paraphonic` | key D; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M42 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 16 | `onkey.velocity-amp.amount` | key D# | none | documented |
| M43 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 16 x2 | `onkey.velocity-amp.retrigger` | key D#; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M44 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 16 x3 | `onkey.velocity-amp.count` | key D#; hold FUNCTION, press the key three times without letting go of FUNCTION; v4.14 on | none | documented |
| M45 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 16 x4 | `onkey.velocity-amp.fixed` | key D#; hold FUNCTION, press the key four times without letting go of FUNCTION; v4.14 on | none | documented |
| M46 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 17 | `onkey.velocity-mod.amount` | key E | none | documented |
| M47 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 17 x2 | `onkey.velocity-mod.retrigger` | key E; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M48 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 17 x3 | `onkey.velocity-mod.count` | key E; hold FUNCTION, press the key three times without letting go of FUNCTION; v4.14 on | none | documented |
| M49 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 17 x4 | `onkey.velocity-mod.fixed` | key E; hold FUNCTION, press the key four times without letting go of FUNCTION; v4.14 on | none | documented |
| M50 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 18 | `onkey.vca-limiter` | key F | none | documented |
| M51 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 19 | `onkey.arp-swing.swing` | key F# | none | documented |
| M52 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 19 x2 | `onkey.arp-swing.overlay-bank` | key F#; hold FUNCTION, press the key twice without letting go of FUNCTION; v4.14 on | none | documented |
| M53 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 20 | `onkey.arp-seq-retrig.retrig` | key G | none | documented |
| M54 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 20 x2 | `onkey.arp-seq-retrig.overlay-protect` | key G; hold FUNCTION, press the key twice without letting go of FUNCTION; v4.14 on | none | documented |
| M55 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 21 | `onkey.midi-channel` | key G# | none | documented |
| M56 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 22 | `onkey.local` | key A | none | documented |
| M57 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 23 | `onkey.tune.fine` | key A# | none | documented |
| M58 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 23 x2 | `onkey.tune.table` | key A#; hold FUNCTION, press the key twice without letting go of FUNCTION; v2.5 on | none | documented |
| M59 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 24 | `onkey.input-gain.gain` | key B | none | documented |
| M60 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 24 x2 | `onkey.input-gain.glide-divergence` | key B; hold FUNCTION, press the key twice without letting go of FUNCTION; v4.14 on | none | documented |
| M61 | `onkey.mod-wheel-filter.*`, `onkey.pitch-bend.*`, `onkey.osc-sync.*`, `onkey.velocity-amp.*`, `onkey.velocity-mod.*`, `onkey.arp-swing.*`, `onkey.arp-seq-retrig.*`, `onkey.tune.*`, `onkey.input-gain.*` | the same KEY again | next, wraps | FUNCTION still held from opening the page. A new press of FUNCTION starts at the first page. Before v4.14 the rows marked v4.14 are left out | none | documented; code (the wrap) |
| M62 | `onkey.*` | PATCH > | same | value up; held = faster | the message of the page | documented; code (the repeat) |
| M63 | `onkey.*` | PATCH < | same | value down | the message of the page | documented |
| M64 | `onkey.*` | FUNCTION | `patch` | the value stays. Global pages store now, with the exception in H12 | none | documented; code (the storing) |
| M65 | `onkey.*` | wait | `patch` | 10 s; every PATCH press and every key restarts it. The v2.5 notes say the tuning table page never times out; no exception was found in the code | none | documented; code; documented and code disagree (table page) |
| M66 | `onkey.tune.table` | SAVE | same | stores tuning tables 1 to 8 if they were changed; nothing shows it | `F0 00 20 29 00 33 00 48 F7` | documented; code (nothing shows it) |
| M67 | `onkey.arp-swing.overlay-bank` | SAVE | `patch` | writes all 25 overlays of the bank shown, if any were changed; same animation as a patch save | `F0 00 20 29 00 33 00 4A F7` | documented; code (leaves the page, the animation) |
| M68 | `patch`, `save`, `arp.pattern`, `seq.play`, `onkey.*` | FUNCTION+KEY 25 | `dump.one` | key top C | none | documented |
| M69 | `dump.one` | PATCH > | `dump.all` |  | none | documented |
| M70 | `dump.all` | PATCH < | `dump.one` |  | none | documented; code (which button) |
| M71 | `dump.one`, `dump.all` | FUNCTION+KEY 25 | `patch` | **sends**, from USB and MIDI OUT together, and leaves the page | none | documented; code (leaving) |
| M72 | `dump.one`, `dump.all` | FUNCTION | `patch` | press and release it once more without the key | none | code |
| M73 | `dump.one`, `dump.all` | wait | `patch` | 10 s | none | code |
| M74 | `patch`, `arp.pattern`, `seq.play` | FUNCTION+TRANSPOSE | `overlay.copy` | FUNCTION first, then TRANSPOSE, both held; an overlay bank must be selected | none | documented |
| M75 | `overlay.copy` | hold KEY | `overlay.source` | one of the 25 keys, at octave 0 without transposition | none | documented; code |
| M76 | `overlay.source`, `overlay.pasted` | second KEY | `overlay.pasted` | the first key still held. **Replaces** that key's overlay; refused when overlay-protect is 1 | none | documented; code |
| M77 | `overlay.source`, `overlay.pasted` | release KEY | `overlay.copy` | the key to copy from | none | code |
| M78 | `overlay.copy`, `overlay.source`, `overlay.pasted` | release TRANSPOSE | `patch` |  | none | documented |
| M79 | `patch` | FUNCTION+ARP ON | same | `Srt`: sends MIDI Start and then MIDI clock at the TEMPO setting. Again, `StP`: sends Stop and ends the clock | none | code |
| M80 | `patch` | FUNCTION+LATCH | same | `In` or `Out`: arp MIDI routing (N7) | none | code |
| M81 | `patch`, `arp.pattern`, `seq.play` | LATCH | same | hold on or off: notes go on after the keys are released, with the arpeggiator off too | CC 109, 1 or 0 | documented |
| M82 | `patch` | FUNCTION+COARSE | same | turn: sub-oscillator coarse tuning; FUNCTION+FINE for fine. v4.14 on | NRPN 0:84, 0:77 | documented |
| M83 | `patch`, `arp.pattern`, `seq.play` | OCTAVE | same | + or -: shows the shift, `-4` to `5`; both together = 0. Saved in the patch | CC 117 | documented; code (the patch, the CC) |
| M84 | `patch`, `arp.pattern`, `seq.play` | TRANSPOSE+KEY | same | shift = distance from middle C (KEY 13), up to 12 semitones; the code takes KEY 2 to KEY 24 only, so 11. TRANSPOSE alone shows it. Not saved | none | documented; code; documented and code disagree on the limit |
| M85 | off | power-on: SAVE+PATCH <+PATCH > | `bootloader.btl` |  | none | reported |
| M86 | `bootloader.btl` | PATCH > x3 | `bootloader.cal` | what the pages between are is not known | none | reported |
| M87 | `patch`, `arp.pattern`, `seq.play`, `save`, `onkey.*`, `dump.*`, `seq.record` | remote: reboot into the updater | `bootloader.update` | reboots at once | `F0 00 20 29 00 71 00 33 F7` | code |
| M88 | off | power-on: LFO 1 WAVEFORM+LFO 2 WAVEFORM | `calibration.running` | keep both held until the greeting text has run: they are read once, just after the start | none | code |
| M89 | `calibration.running` | wait | `calibration.result` | flash is written only at the very end: switching off **before** `End` or `Err` keeps the old calibration | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Store the sound you made | `save` | choose the number with PATCH < and PATCH >, play a key to hear what is there now, SAVE | documented |
| T2 | Start from a blank sound | `patch` | pick a number from 64 up that was never overwritten; copy it with T1 | documented |
| T3 | Set the MIDI channel | `onkey.midi-channel` | PATCH < and PATCH >, then FUNCTION (that stores it) | documented; code (the storing) |
| T4 | Play the synth from another keyboard or a computer only | `onkey.local` | `OFF`. It is On again after every power-on | documented |
| T5 | Tune to other instruments | `onkey.tune.fine` | cents, then FUNCTION | documented |
| T6 | Play two notes at once | `onkey.osc-sync.paraphonic` | `P 1`; save the patch to keep it | documented |
| T7 | Make an envelope loop, or play a set number of times | `onkey.velocity-amp.retrigger` | `r 1`; the number on `onkey.velocity-amp.count`. KEY 17 for the mod envelope | documented |
| T8 | Lock an LFO to the clock | `onkey.speed-sync-lfo1` | `SYc`, then the LFO 1 knob picks the division, with LFO DELAY/SPEED at SPEED | documented |
| T9 | Record a sequence | `seq.record` | choose SEQ first, play up to 32 notes, REST and LEGATO as needed, then **ARP MODE to PLAY to store it** | documented; code (the storing) |
| T10 | Play it | `seq.play` | hold a key, or LATCH; the key sets the pitch, RHYTHM the timing | documented |
| T11 | Give one key its own sound | `onkey.arp-swing.overlay-bank` | a bank, 1 to 8; FUNCTION; hold the key and turn the controls; then back to this page and SAVE | documented |
| T12 | Copy that sound to another key | `overlay.source` | press the other key while the first is held; SAVE the bank afterwards | documented |
| T13 | Use another tuning | `onkey.tune.table` | a table, 1 to 8; save the patch. Tables are changed over MIDI ([midi-documented.md](midi-documented.md), T1), and SAVE on this page keeps them | documented |
| T14 | Back up over MIDI | `dump.all` | record on the computer, then FUNCTION held and KEY 25 again; the display goes back to the patch number. This doesn't include overlays, tunings or sequences | documented (the dump); code (what it leaves out) |
| T15 | Run other gear from the synth's clock | `patch` | FUNCTION+ARP ON: `Srt`. The same again stops it | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M8 | overwrites the patch number shown, factory sounds included, with no question. While choosing the number you **hear the patch that would be lost**, not your own | documented |
| H2 | M17, M18 | the first note or rest after entering Record, or after turning SEQ there, erases the whole sequence in that slot. The stored copy goes only when ARP MODE or SEQ is turned, so switching off while still in Record keeps the old one. Entering and leaving erases nothing. The four sequences are shared by all patches | code; documented (shared) |
| H3 | M23, switching off, a program change or a patch dump received while in Record | the recording isn't stored. Turn ARP MODE or SEQ first. After M23 it still plays, until power-off | code |
| H4 | M76 | replaces the other key's overlay. Until the bank is saved, selecting another bank throws the copy away | documented; code |
| H5 | Anything that loads a patch | drops unsaved edits without asking: PATCH < and PATCH >, a program change over MIDI, a received patch dump without a number (one with a number is stored and leaves the edit alone). If the new patch uses another overlay bank, **unsaved overlays go too** | documented |
| H6 | `calibration.*`, M88 | sets the analogue calibration back to its middle, measures, and **writes the new one whether or not it succeeded**; what the factory stored is lost. Switching off before `End` or `Err` keeps it. It never returns to the synth. Don't hold the two LFO WAVEFORM buttons at power-on | code |
| H7 | `bootloader.*`, M85, M87 | the updater, outside the synth's own program. The SysEx reboots a playing unit without a question, and how to leave other than by a firmware file or the power switch is not known | reported; code |
| H8 | A complete patch library sent to the synth | overwrites all 128 patches, without asking. One patch dump with a number overwrites that patch | documented; code (one patch) |
| H9 | SysEx classes 74 and 75, and 33 … 04 (hex) | **not for tuning, and not for backups.** 74 changes the analogue calibration or the key velocity curve, at once; 75 makes the calibration change permanent. `04` overwrites the globals, which **include the pitch and mod wheel calibration**, and stores them without checking the length ([midi-undocumented.md](midi-undocumented.md)) | code |
| H10 | A sustain pedal held down at power-on | its type is sensed then, so it works the wrong way round until the next power-on | documented; inferred (how long) |
| H11 | Local off | the keyboard makes no sound. It looks like a fault; switching off and on cures it | documented |
| H12 | MIDI channel, tune and input gain pages | nothing is lost, but the setting may not be: it is stored only if the **last** press changed the value. One more press at the end of the range (channel 1 or 16, tune 50 either way) and it is forgotten at power-off | code |
| H13 | Overlay SysEx 4B to 4E (hex) with a slot above 24 | the number isn't checked, and the message writes past the bank in memory. Use 0 to 24 | code |

## Remote navigation

**No.** No message presses a button or opens a page, and nothing reads the display back [code]. **It is hardly needed**:
every page has a message that sets it ("Set by MIDI"), the current sound can be read back, and patches, overlays and
tuning tables can be stored by message too. Only the tempo, TRANSPOSE and the arp MIDI routing need a hand.

| ID | Rule | Tag |
|---|---|---|
| N1 | **Set a page without opening it** with its CC or NRPN. NRPN 0:112 = 3 on channel 1 is `B0 63 00 62 70 06 03` | documented |
| N2 | NRPN 64:n are the globals, with 64 (hex `40`) as the first number: `B0 63 40 62 04 06 vv` is the MIDI channel. They are stored when any On-Key or dump page is left or times out, and lost at power-off without that; sending the same value twice also loses it. **Don't use SysEx `04` for this: it also overwrites the wheel calibration** (H9) | code |
| N3 | **Local over MIDI is odd**: CC 122 works with exactly 99 (On) and 33 (Off), so the standard 0 and 127 do nothing | code |
| N4 | **Read the sound back**: `F0 00 20 29 00 33 00 40 F7` returns the sound being edited, `F0 00 20 29 00 33 00 41 nn F7` patch nn. **To store it**, send it back with the bytes after `00 33 00` changed from `00 00` to `01 nn`: that writes patch nn at once. Layout in [file-formats.md](file-formats.md) | code |
| N5 | **Know which patch is selected**: choosing one on the panel sends a program change. The number itself can't be asked for; send one to be sure. After power-on it is 0 | documented (0 at power-on); code |
| N6 | **Overlays**: choose the bank with NRPN 0:112, then SysEx `4B` copies, `4E` and `4F` load and read one, `4A` saves the bank ([midi-documented.md](midi-documented.md)) | documented |
| N7 | **Arp MIDI routing** (FUNCTION+LATCH): at `Out` the arpeggiator's notes are sent and incoming notes bypass it; at `In` incoming notes go through it, and can be recorded while ARP ON is on; the keys' own notes are sent, and bypass the sequencer. `Out` after power-on | code; inferred (after power-on) |
| N8 | Table 0 is set to normal tuning at every power-on and can't be stored; the other eight can | documented |
| N9 | **Watch the panel**: `F0 00 20 29 00 33 00 45 01 01 F7` makes the unit report the controls that have no CC (SAVE, FUNCTION, TRANSPOSE, TEMPO, the select switches) as SysEx; `45 01 00` ends it. `46 01` instead lights every LED and segment, `46 02` runs a changing pattern and `46 00` ends that lamp test. **While it is on, SAVE does nothing on the unit itself** | code |
| N10 | Seen in passing: a knob's value; `uP` `dn` `ud1` `ud2` `PLd` `rnd` `PLy` for ARP MODE; `---` when a patch arrives; a running pattern of segments while a patch or overlay bank is stored; `Srt`, `StP`, `In`, `Out` (FUNCTION with ARP ON or LATCH) | documented (values); code |
| N11 | **One sign, two meanings**: `r 0` and `r 1` are envelope retrigger (KEY 16, KEY 17) or overlay protect (KEY 20); `OFF` and `On` belong to five pages. The display never says which page it is; only the key pressed does | code |
| N12 | **Switches that lie**: ARP ON, LATCH, ARP MODE, OCTAVES, RHYTHM and OCTAVE are part of the patch. After loading a patch the sound follows the patch, not the position of the switch. A patch holding Record, which only a patch dump can make, comes back as Play | code |
| N13 | **In Record the ARP ON and LATCH LEDs blink** whatever their setting, and get their old state back afterwards | code |
| N14 | **KEY 15 and KEY 24 get mixed up** when pressed one after the other with FUNCTION held: KEY 24 after KEY 15 opens `g` instead of the input gain, KEY 15 after KEY 24 opens `P`. Let go of FUNCTION between them | code |
| N15 | **When lost**: take ARP MODE off RECORD, then press and release FUNCTION. The display then shows the patch number, steady | code; documented |

### Traps for a script

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `bootloader.update` | the synth's program is no longer running; the updater waits for a firmware file | **yes** | a firmware file, or the power switch (untried) | code; inferred |
| X2 | `calibration.running`, `calibration.result` | it never returns to the synth | no: buttons held at power-on | the power switch, before `End` or `Err` (H6) | code |
| X3 | Panel reports on (N9) | SAVE does nothing on the unit meanwhile; a person may be puzzled | **yes** | `45 01 00` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing has been tried on a unit. Most worth a look, and harmless: `P 0` or `P-0`, the input gain's range, the swing range, whether the tuning table page times out, FUNCTION+ARP ON and FUNCTION+LATCH |
| Q2 | The two pages between `btl` and `cAL`, and how to leave the bootloader |
| Q4 | Whether FUNCTION with the oscillator WAVEFORM or RANGE button does anything audible: the code has settings for the sub-oscillator there (NRPN 0:85, 0:81) that no document mentions |
| Q5 | At power-on only the select switches are read; the first readings of ARP MODE and ARP OCTAVES are thrown away, so those follow patch 0 [code]. Not seen on a unit |


# Bass Station II: sources

## Documents

| ID | Document | Version / date | From | Used for |
|---|---|---|---|---|
| Z1 | Novation Bass Station II User Guide | v5.0, 2025 | Novation/Focusrite download site | the base CC/NRPN list, controls, sync behaviour |
| Z2 | Bass Station II "New Features" guide | v2.5 (25th anniversary, 2018) | Novation/Focusrite download site | byte-level greeting (`47`) and MTS tuning SysEx; NRPN 0:107–0:111 |
| Z3 | Bass Station II "New Features" guide | v4.14 "AFX Mode" (2019) | Novation/Focusrite download site | the AFX overlay SysEx block `49`–`4F`; NRPN 0:112–0:118, 0:77, 0:84 |

## Firmware builds read

Images are never in this repo (the firmware is the maker's). Listed for identification only.

| ID | Build / version | Size | SHA-256 | From |
|---|---|---|---|---|
| B1 | pre-AFX, reports **v1.605** | 73,783 B | `99bed0913afdd59fcd92c635c134c5f762ff507a3890135ce60e95adc6c97a73` | bundled in Novation's legacy "Librarian & Firmware Updater" desktop app |
| B2 | **v4.14** (build 673) | 76,951 B | `0a3425f4688a4e44e1013c45b783e1e29bc92ed3a9c82ff7185257594d93dec4` | Novation Components firmware catalog |
| B3 | **v4.14.19** (build 675) | 76,995 B | `b7483b4c891ba52baede548072d667cf1113efcf61ddb317482d353f55a185e7` | Novation Components firmware catalog |
| B4 | **v4.15** (build 696) | 75,895 B | `d192776e3869ebe2cb52dd4641292540d1d97c31801ab38916a4f017fe873910` | Novation Components firmware catalog |

The distribution files are SysEx streams (see [boot-and-firmware.md](boot-and-firmware.md)); each decodes to a flat
ARM Cortex-M image at `0x08003020`. Novation Components exposes a public firmware catalogue over HTTPS that lists
every build and a per-build download; no account is needed to read it.

## Tools

Standard reverse-engineering tools only: a headless ARM:Cortex disassembler/decompiler for the placed image, and a
short script to split the SysEx stream and unpack the 7-bit payload per message.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [francoisgeorgy/BS2-SysEx](https://github.com/francoisgeorgy/BS2-SysEx) | the reverse-engineered **patch dump** format: the request `F0 00 20 29 00 33 00 40 F7`, a byte-by-byte parameter offset table (154-byte default dump), the two-byte value encoding, the constant bytes |
| P2 | [francoisgeorgy/BS2-Web](https://github.com/francoisgeorgy/BS2-Web) | a browser patch editor built on P1's format |
| P3 | [eclab/edisyn](https://github.com/eclab/edisyn) (Novation Bass Station II) | request/dump opcodes (`40`/`41`/`00`/`01`), the single 0–127 patch bank |

None of the prior art covers the firmware, the message-class architecture, the bootloader-entry command, the
Identity Reply, the undocumented class-`0x33` commands, or the AFX overlay body — those are from the firmware read
recorded here. The A-Station (a different Novation synth, in this repo) shares the `00 20 29` manufacturer ID but
**not** this SysEx format or CPU (it is an H8/300H; the BS2 is ARM Cortex-M3).
