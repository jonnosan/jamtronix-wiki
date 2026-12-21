# TASCAM Studio Bridge

A 24-track SD-card recorder and 24 × 24 USB audio interface. Its firmware (a variant of the Model 24 recorder's)
was de-substituted and disassembled, so its USB control channel, power-on service modes and memory map are mapped.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | TASCAM (TEAC) |
| I2 | Model(s) covered | the Studio Bridge, one of a family (US-16x08, Model 12 / 16 / 24 / 2400) that shares a USB control channel; its firmware is a `M24R_A` Model 24 recorder variant |
| I3 | Firmware studied | the unit runs **V1.00** (build 17, 19 Aug 2024); the official **V1.01** image (2 Apr 2026) was de-substituted and disassembled, not installed. The USB control channel was also read from TASCAM's own Mac apps (ModelMixer Settings Panel, Update Manager) |
| I4 | Units examined | one Studio Bridge on V1.00, probed over USB and at the panel 14–15 Dec 2026 |
| I5 | Findings as of | 15 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's and DAW-control manuals; the chart is wrong about Start/Stop | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI / USB control | the USB vendor channel's command dispatch mapped from the firmware; the virtual key press proven on a unit; no record-arm setter exists | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | CPU is a Blackfin; USB identity and interfaces measured; memory map from the image | [hardware.md](hardware.md) |
| S4 | Boot and firmware | image format (Blackfin LDR, byte-substituted), memory map, **power-on service combos** and the factory test mode | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the files the unit writes to the card: system file, song file, track WAVs | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete except the factory test's own pages, from the code and the manual; **a script can press the keys but can't read the screen** | [menu-map.md](menu-map.md) |

## Main findings

1. **An undocumented USB control channel** (vendor requests `1D` out / `1E` in on the ordinary USB cable), the same
   one [the Linux kernel's US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) uses. Its command dispatch is **fully mapped from the de-substituted
   firmware**: each id has a handler or is logged-and-ignored [code].
2. **A virtual front-panel key press** (command `1C`, a key code → one panel key): transport, MENU, ENTER, F1–F4
   and the dial — **proven on a unit**. So a computer can drive the transport and the menus [code; measured 15 Dec
   2026]. But **no key code reaches a track-REC, SHIFT or CLICK key**, and there is **no record-arm setter**, so
   per-track arming over USB is impossible [code].
3. **The channel can freeze the unit.** Probing beyond the safe reads hung it completely, and a MIDI Start left its
   MIDI OUT shortly before; a power cycle restored it unharmed [measured 14 Dec 2026]. Read the hazard note in
   [midi-undocumented.md](midi-undocumented.md) first.
4. **The firmware image is obfuscated by a fixed byte-substitution table** (not encryption, not a character set):
   de-substituted it is an ordinary Blackfin LDR boot stream, which disassembles whole and gives the memory map,
   the command handler and the service modes [code].
5. **Power-on key combinations** enter hidden modes: **track 1 + track 2 REC → factory test mode** (a 12-item
   production-test menu, entered on a unit); **STOP + REW → firmware update**; **STOP + REC + REW → downgrade**
   [code; test mode measured 15 Dec 2026].
6. **It is a MIDI master only** — it sends clock/SPP/MTC/transport and acts on no received MIDI (the chart's one
   error is that it *does* send Start/Stop) [code; documented; measured].
7. Command `3A` **sets the serial number**, gated by a `TEAC` magic, and writes flash [code].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Studio Bridge: documented MIDI implementation

What TASCAM document, restated in our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | TASCAM, *Studio Bridge Owner's Manual* (D01441320A) | §10-7 MIDI functions (p. 44), the MIDI chart (p. 58), USB (pp. 13, 50–57) |
| A2 | TASCAM, *Model Series DAW Control Mode Manual* (MA-3932A) | HUI / Mackie Control emulation and its own MIDI chart (p. 20) |

Details and links in [sources.md](sources.md).

## Conventions

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN and MIDI OUT (5-pin DIN); USB MIDI to a computer |
| V2 | Role | a sync **master** only: it generates clock, SPP and MTC and receives nothing |
| V3 | Thru | data from the computer leaves MIDI OUT; MIDI IN goes to the computer. MIDI IN never controls the unit |

## Messages

| ID | Message | Sent | Received | Detail |
|---|---|---|---|---|
| M1 | Clock (F8) | when MIDI CLOCK/SPP is on | no | during play and record only; follows the metronome tempo and time signature |
| M2 | Song Position Pointer | when MIDI CLOCK/SPP is on | no | on locate |
| M3 | Start / Stop / Continue | chart: no (but see D1) | no | |
| M4 | MTC quarter frames | when MIDI TIMECODE is on | no | 30 fps non-drop, during play and record |
| M5 | MTC full message | when MIDI TIMECODE is on | no | on locate |
| M6 | Notes, CC, PC, other | no | no | passed through only |
| M7 | Generated clock and MTC | to MIDI OUT and to the computer over USB at the same time | | |

**DAW control mode** (MENU > DAW CONTROLLER) [documented]: the unit becomes a HUI or Mackie Control surface for a
computer DAW; its transport drives the DAW, and its own recorder transport is out of use. In that mode it sends
key, fader (pitch bend), encoder (CC) and SysEx messages, and recognises only LED, switch and display feedback: no
transport, clock, SPP or MTC. The mode survives a power cycle.

## Where the unit differs from the documents

| ID | Topic | What the unit does | Tag |
|---|---|---|---|
| D1 | **Start / Stop** | **sent**, despite the chart: a drum machine on its MIDI OUT starts when PLAY is pressed. Which exact messages (Start vs Continue after a locate) is not yet logged | measured 26 Nov 2026 |
| D2 | Clock while stopped | none: clocked gear free-runs or holds when the recorder stops | measured 28 Nov 2026 |
| D3 | **USB MIDI cables** | the USB MIDI interface declares 16 jacks: **four cables**, named "Studio Bridge MIDI IN/OUT" and "DAW Control IN/OUT 1–3". **Cable 0 is the real MIDI port** (clock, SPP, transport, the DIN thru); 1–3 carry DAW control only (one HUI/Mackie surface each). A clock listener must open cable 0 | measured 14 Dec 2026 (descriptors) |
| D4 | STOP | one press only **pauses** (PLAY flashes); a second press stops. What a pause sends on MIDI is not yet logged | measured 14 Dec 2026 |
| D5 | REC | pressing REC alone **starts recording** (the manual says so; it is easy to miss) | documented; measured 14 Dec 2026 |
| D6 | Slaving | none at all: no sync input of any kind | documented |


# Studio Bridge: undocumented control (USB, and what MIDI doesn't do)

Nothing in TASCAM's documents describes a way to read or control the recorder from a computer except DAW control
mode (where the unit is the controller). The firmware has one: a **USB vendor channel**, shared with the rest of
TASCAM's mixer/recorder family. Its command set was first read from TASCAM's own host software, then read again —
and settled — from the unit's **de-substituted firmware image** (the command task in `..\src\uquest\async_tsk.c`),
so what each command *does* is now known, not just that it exists.

> **Hazard: this channel can freeze the unit.** On 14 Dec 2026, after about 250 context probes (`61 <block> 62
> <channel> <parameter as a flag>`, see "Grammar") on top of about 150 sweep messages, the Studio Bridge hung
> completely: no answer on USB (the host could not even read the sample rate), the display frozen, the armed tracks'
> REC lights out and STOP lit. A power cycle brought it back completely normal; nothing was changed or damaged.
>
> **A single MIDI Start (FA) left its MIDI OUT a few seconds before the first USB error**, with nobody touching the
> panel. So a unit entering this failure **can start everything clocked from it**. What triggered it at that moment
> is unknown: the last control message was one to three minutes earlier.
>
> **An immediate reply proves nothing**: every probe pass ended with the identity query answering normally, and the
> freeze came a minute or two later. Probe this channel only with someone at the unit who can power it off, and with
> anything it could start switched off. The four read queries below were run many times over hours without trouble
> and are the known-safe set [measured 14 Dec 2026].

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | A **USB vendor control channel** on the ordinary USB cable, working alongside audio and MIDI with no kernel driver detached | measured 14 Dec 2026 |
| X2 | Its command dispatch is **fully mapped from the firmware**: every id either has a handler or is logged-and-ignored | code |
| X3 | The one useful control write is a **virtual front-panel key press** (`1C`): transport, MENU, ENTER, F1–F4 and the dial — proven on a unit | code; measured 15 Dec 2026 |
| X4 | Four reads answer: **identity** (`31`), **sample rate** (`18`), a **per-channel level stream** (`71`) and the **24 tracks' record-arm state** (`3B`) | measured 14 Dec 2026 |
| X5 | There is **no record-arm setter** and **no key code for the track-REC, SHIFT or CLICK keys**, so per-track arming over USB is impossible | code |
| X6 | `3A` is a **set-serial-number** command, gated by a four-byte `TEAC` magic; it writes flash | code |
| X7 | Over MIDI the unit is **transmit-only** (clock/SPP/MTC/transport out); it acts on no received MIDI except LED/switch/display feedback in DAW control mode | code; documented |

## Messages

### The transport

| ID | Direction | Setup packet | Use |
|---|---|---|---|
| U1 | OUT | `bmRequestType 0x40`, `bRequest 0x1D`, value 0, index 0 | send a command message (≤ 64 bytes) |
| U2 | IN | `bmRequestType 0xC0`, `bRequest 0x1E`, value 0, index 0, length 64 | read the unit's reply queue |

A message is a list of entries `[id][type][payload]` ended by `00 00`. Types: 0 end, 1 flag (no payload), 2 u8,
3 u16 LE, 4 u32 LE, 5 blob (`[len][bytes]`). Replies carry entry `A1` = 1 when the unit is ready (TASCAM's app waits
for it before each command) and `12` for debug text [code; measured].

**The reply queue is a stream, not one answer per question.** A long answer takes many `1E` reads; a sweep that asks
the next question before draining the last answer credits the leftovers to the wrong id. Drain first [measured].

### What the firmware does with each command

Read from the V1.01 image's command task (`async_tsk.c`), which dispatches on each entry's id [code]. The last
column is what our unit (V1.00) did where it was tried.

| ID | id | What the firmware does | On the unit |
|---|---|---|---|
| C1 | `18` | reply `18` = the sample rate | **answers 48000** [measured 14 Dec 2026] |
| C2 | `1C` | **virtual key press** (see below) | **works** [measured 15 Dec 2026] |
| C3 | `1D` | nothing — the "key up" half is skipped | — |
| C4 | `21`, `25`, `26` | firmware-update steps (write-start, data transfer) — **never send** | not sent |
| C5 | `22`, `27` | reply flags for update status | not sent |
| C6 | `29` | writes a system-reset register and spins: **reboots the unit** — never send | not sent |
| C7 | `31` | identity reply (`32`–`37`: version, build, product name, date, time, signature) | **answers** [measured 14 Dec 2026] |
| C8 | `38` | reply `39` = the serial-number string | **answers** [measured 14 Dec 2026] |
| C9 | `3A` | **set serial number** (below) — never send | not sent |
| C10 | `3B` | reply `3B` = the 24-byte record-arm blob; **no setter exists** | **answers** [measured 14 Dec 2026] |
| C11 | `71` | start the per-channel level stream | **answers** [measured 14 Dec 2026] |
| C12 | every other id | **logged as unknown and ignored** — so `13` (all LEDs), `14`/`15` (power save), `17`, `41`–`62` (the family's mixer commands) and `A2` do nothing in this firmware | no reply [measured 14 Dec 2026] |

### The virtual key press (`1C`)

Command `1C` carries a u32 key code, which the firmware maps through a table to one internal key event posted to
the UI [code]. So a computer can drive the front panel. The map (V1.01 code; the verified subset was tried on a
V1.00 unit) [code; measured 15 Dec 2026]:

| ID | Key code | Panel key | Proven |
|---|---|---|---|
| P1 | 1 | MENU | yes |
| P2 | 2 | ENTER | yes |
| P3 | 6 | PLAY | yes |
| P4 | 7 | STOP | yes |
| P5 | 8 | locate to start (◀◀) | yes |
| P6 | 9 | locate to end (▶▶) | yes |
| P7 | 10 | REC | yes |
| P8 | 11 / 12 | dial one step back / forward | partly (the dial moved) |
| P9 | 26–29 | F1–F4 | yes |
| P10 | 0, 3–5, 13–25, and any code not above | nothing (NONE), except code 98: it posts an event that only the recording screen and the Meter let through, and no handler was found that acts on it | — |

**What it cannot reach:** the table has **no code that produces a track-REC button, SHIFT or CLICK**. Those keys
exist in the panel scanner (the factory key test reads all 24 track-REC, 24 INPUT and 24 MON switches), but the
`1C` table never emits them. Combined with there being no `3B` setter, **per-track record-arming from a computer
is not possible over this channel** [code]. The ready-made remote-transport route is instead the footswitch jack.

**Driving menus:** because `1C` reaches MENU, ENTER, F-keys and the dial, a computer can navigate the menus, not
just the transport: [menu-map.md](menu-map.md) has every page and the messages that lead there. It is open-loop,
since the screen cannot be read back over this channel. **DAW control mode can be left this way (F1, then F4) but
probably not started**: its last question acts when F4 is let go, and `1C` sends only a press [code; not tried].

### `3A`: set the serial number

Command `3A` carries an 11-character string. The firmware requires the first four bytes to be the ASCII magic
**`TEAC`**; the remaining seven become the unit's serial. It writes them into a 512-byte parameter block (header
`TASCAM_M`, the serial at offset 0x28 — the same field the `38`→`39` read returns), recomputes the block's
checksum and **saves it to flash**. A wrong length, a missing payload or the wrong magic each raise an assert and
change nothing. **Never send it** — it overwrites the unit's stored serial and writes flash [code].

### `3B`: record-arm and recording state

A 24-byte blob, byte *n*−1 = track *n*, following each track's REC button [measured 14 Dec 2026]:

| ID | Value | REC button | Meaning |
|---|---|---|---|
| A1 | `00` | unlit | not armed |
| A2 | `02` | blinking | armed, standby |
| A3 | `01` | lit | recording |

Steady across repeated reads. It does **not** show the transport: armed tracks stay `02` through play and stop.
The firmware raises only a reply flag for `3B`; **nothing else in the firmware touches the arm state over USB**,
so there is no way to set it [code].

### `71`: the per-channel stream

One `71` query returns about 160 reads' worth of entries: `61 <block>`, then per channel `62 <channel 1–24>` and
`72 <value>`, for four blocks [measured 14 Dec 2026]:

| ID | Block | Holds | Evidence |
|---|---|---|---|
| B1 | 4 | **level**, a linear peak: dBFS = 20·log10(value / 32767) | 0–1 on quiet channels, 29 (−61 dBFS) on idle gear noise, ~11,000–14,000 (about −9 dBFS) with sound in the room |
| B2 | 6 | **a level**, in the same scale; probably the signal feeding the recorder and monitor (inferred) | with a −30 dBFS tone played in on USB 21/22, both blocks read 1036 on 21 and 22; at rest they carry the levels of idle inputs. Measured 15 Dec 2026, one run |
| B3 | 7 | the same; it read the same as block 6 each time | the same |
| B4 | 3 | **the computer (USB playback) level** | the same tone read 1036 on 21 and 22, exactly −30 dBFS, and 0 elsewhere; all zeros when the computer plays nothing. Measured 15 Dec 2026 |

24 channels = the 22 inputs plus the main mix L/R. TASCAM's app reads only block 4, for its meter bridge. The values
are the **peak since the last `71` read** [measured 15 Dec 2026, one run]. Which tracks are armed: `3B`, above.

### Grammar

Read from TASCAM's host library's channel setters [code]: a request sets a context, then names a parameter.

    61 <block>   62 <channel>   <parameter id> [value]

The family's **mixer** commands (`41`–`62`: route, fader, pan, mute, EQ, compressor — digital faders on the Model
12/16/24) ride this grammar. On the Studio Bridge the firmware **logs and ignores them** (C12): the Studio Bridge's
mixer is analogue, so it has no such parameters [code]. [The Linux kernel's TASCAM US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) (2017,
reverse-engineered from USB captures) documents the same channel and grammar for the US-16x08 independently
[reported], which is where the parameter-id meanings come from.

### TEAC's control SysEx (ignored)

TASCAM's Update Manager can wrap the same messages in SysEx (`F0 4E 50 23 00`, the message's bytes repacked 7 bits
to a byte, `F7`) [code: Update Manager]. Sent to the Studio Bridge's DIN MIDI IN (proven to arrive — the unit
forwards MIDI IN to USB cable 0, where it echoed) and on all four USB MIDI cables, the identity and record queries
got **no reply** anywhere [measured 14 Dec 2026]. So **USB is the only way into this channel**; the DIN/USB MIDI
ports do not carry it.

### MIDI is transmit-only

Over MIDI the Studio Bridge sends sync and transport from its own clock and never follows: no clock/SPP/MTC/MMC
input, no CC or note handling [code; documented — see [midi-documented.md](midi-documented.md)]. The one receive
path is **DAW control mode**, where per TASCAM's DAW manual it recognises MCU/HUI **LED, switch and display
feedback** (lighting its buttons and updating its display from the DAW) — documented, not a hidden feature, and it
still takes no transport or sync even then.

## How it was found

The channel was read out of TASCAM's ModelMixer Settings Panel for Mac, which statically links TEAC's internal
`usctl` factory-test library (its `ustest/usctl.c`, `usmsg.c`, `usbdevs.c` source paths remain in the binary);
Ghidra decompiled every `usctl_*` function, and the Update Manager's build added the SysEx wrapping and the update
steps. Each query was then tried on the unit over USB. Later the firmware image itself was de-substituted and
disassembled, which gave the authoritative command handler, the `1C` key table, the `3A` serial write and the
absence of any arm setter. No other public work on the Studio Bridge or the Model series was found (searched
14 Dec 2026).

## Open questions

| ID | Question |
|---|---|
| Q1 | What, if anything, key code 98 does, and the dial codes 11/12 on the unit (one stepped unexpectedly) |
| Q2 | The host→device USB-MIDI path in full (the manual: passed to DIN OUT, does not control the unit) |
| Q3 | Building and testing the remote DAW ⇄ direct mode-switch macro on a unit |


# Studio Bridge: hardware

No teardown, board photo or service manual for any Model-series unit was found (searched 14 Dec 2026). What is
known comes from the manual, the USB descriptors and the firmware image (disassembled).

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | an **Analog Devices Blackfin** (BF5xx/BF60x-class): the de-substituted image is a Blackfin LDR boot stream that disassembles cleanly as Blackfin (function prologues, the Blackfin memory map), and the test mode names a `TI ADC` separately. The exact part is not pinned | code |
| H2 | Recorder | 24 tracks, 44.1 / 48 kHz × 16 / 24-bit, one mono BWF per track on SD/SDHC/SDXC | documented |
| H3 | Analogue I/O | 24 in, 24 out on DB-25 (TASCAM pinout), +4 dBu nominal, +24 dBu max; inputs ≥ 10 kΩ, outputs 200 Ω | documented |
| H4 | USB device | **TEAC `0644:8081`**; USB 2.0 High-Speed; UAC 2.0 audio (24 × 24), USB MIDI (16 jacks = 4 cables), mass storage (card mode), plus the vendor control channel | documented; measured 14 Dec 2026 |
| H5 | Linux | not in the kernel's per-device quirk table, only TEAC's vendor-wide entry | measured 14 Dec 2026 |
| H6 | MIDI | 5-pin DIN IN and OUT | documented |
| H7 | Other | click out (TRS), footswitch (TRS: two momentary inputs), headphones | documented |
| H8 | Family | the firmware identifies as `M24R_A`, a Model 24 recorder variant: about half the image's 16-byte blocks occur unchanged in the Model 24 V1.70 image, and the Model 24's documented service combos match the firmware's | code; documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Blackfin (BF5xx/BF60x-class) | main CPU | code |
| C2 | Texas Instruments ADC | audio A/D (named `TI ADC` on the test-mode screen) | code; measured 15 Dec 2026 |
| C3 | SDRAM | 1 Gbit (the test mode reads the part type from a tag at 0x07FFFFF0, e.g. `1G ES`) | code |
| C4 | EEPROM | settings store (the test mode has an EEPROM read/write test) | code |

## Memory map

From the firmware image's LDR load addresses and the disassembly [code]. Full table in
[boot-and-firmware.md](boot-and-firmware.md#memory-map-from-the-ldr-block-targets):

| ID | Region | Address |
|---|---|---|
| D1 | L1 instruction SRAM (RTOS, drivers) | 0xFFA00000 |
| D2 | L1 data SRAM | 0xFF800000 |
| D3 | SDRAM application | 0x00001000–0x001D88BC |
| D4 | LCD font/glyph data | 0x0666C004, 0x066A9580 |
| D5 | L2 SRAM data | 0xC808xxxx |
| D6 | SDRAM part-type tag | 0x07FFFFF0 |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | TASCAM, Studio Bridge Owner's Manual, §17 Specifications | H2–H7 |
| Z2 | The unit's own USB descriptors | H4 |
| Z3 | The V1.01 image (de-substituted and disassembled) and the Model 24 V1.70 image | H1, H8, the memory map |

Details in [sources.md](sources.md).


# Studio Bridge: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | V1.00 (first) and V1.01 (2 Apr 2026: fixes a white-screen start-up hang and a key lock-up after the DATE/TIME screen) | documented (release notes) |
| F2 | Image file | `StudioBrg_0018.101`, 2,525,216 bytes, inside TASCAM's update zip | code |
| F3 | Header | a 0x20-byte header: magic `M24R_A`; build number; date (big-endian year, month, day); file size (big-endian 32-bit) | code |
| F4 | Obfuscation | the image is **not plain**: every byte is passed through one **fixed 256-entry substitution table** (a byte-for-byte remap, the same for every position — no compression, no per-position key). Undo it and the file is an ordinary Blackfin LDR boot stream. The table belongs to the vendor's tooling, not the image | code |
| F5 | Format underneath | a **Blackfin LDR boot stream**: 16-byte block headers (block-code sign byte, header checksum, flags, DMA code, a 32-bit target address, a 32-bit byte count, an argument), little-endian, 1,728 blocks that tile with no gap, the last one carrying the final flag. Every header's 16 bytes XOR to zero, which is the check that the de-substitution is right | code |
| F6 | Version on the unit | read over USB (control id `31`): V1.00, build 17, 19 Aug 2024 | measured 14 Dec 2026 |

**Why it looks un-decodable at first:** a plain `strings` on the raw file finds nothing, because the substitution
moves ASCII out of its range. Run the file through the table and the whole debug-built source tree, the menu text
and the command names appear. The substitution table can be recovered from TASCAM's own update tool (which must
hold it to build an update file); the table is not reproduced here.

## Memory map (from the LDR block targets)

The LDR headers give each block's load address, so the runtime map falls straight out [code]:

| ID | Region | Load address | What |
|---|---|---|---|
| M1 | L1 instruction SRAM | 0xFFA00000 | fast code: the RTOS and drivers (no USB/MIDI command handling) |
| M2 | L1 data SRAM | 0xFF800000 | small data, jump tables, string constants |
| M3 | SDRAM (application) | 0x00001000–0x001D88BC | ~1.9 MB: the whole application (≈3,900 functions), strings, tables |
| M4 | SDRAM BSS | 0x001D88BC on | zeroed |
| M5 | font data | 0x0666C004, 0x066A9580 | ~507 KB of LCD glyph/font bitmaps (no code; the text renderer picks a font bank here) |
| M6 | L2 SRAM data | 0xC808xxxx | ~60 KB of initialised data and globals |
| M7 | DDR type tag | 0x07FFFFF0 | a `TEAC`-tagged word at the top of SDRAM holding the SDRAM part type, read at boot and shown in the test mode (`1G ES` / `1G PR` / `2Gbit`) |

The debug build carries `__FILE__`/line asserts, so the source paths (`..\src\uquest\...`) name the modules.

## Boot sequence

The boot ROM/loader (not in the file) loads the LDR blocks, then the application runs. Early in init the firmware
reads the held front-panel keys and, on certain combinations, enters a hidden mode (below). The application does
**not** construct addresses in the loader's own destination range, so the scatter-load is done by that external
loader, not by code in this image [code].

## Power-on key combinations

Held while the unit is switched on, specific key combinations enter hidden modes. Read from the boot combo matcher
in the V1.01 image, which compares the held keys against a table and rejects the combo if other keys are also down.
The key-identity mapping is cross-checked by the update combo matching TASCAM's documented Model 24 procedure.

| ID | Hold at power-on | Mode | Tag |
|---|---|---|---|
| K1 | **track 1 REC + track 2 REC** | **factory test mode** | code; **measured 15 Dec 2026** (entered a `TEST MODE` screen) |
| K2 | **STOP + REW** | firmware update (reads the SD card `UTILITY` folder; shows `No Update File` if none) | code; matches the documented Model 24 update combo |
| K3 | **STOP + REC + REW** | firmware downgrade | code; matches a reported Model 12 combo |
| K4 | PLAY + MENU; REC13 alone; (with an internal flag set) REC13 + REC15 | further entries in the table of combinations. Nothing in V1.01 was found to ask for the first two; what V1.00 does with them isn't known | code |

### The factory test mode (K1)

A full production-test suite with its own display task and a 12-item menu (navigate with the transport/dial, ENTER
to run a test). Read from the firmware and entered on a unit [code; measured 15 Dec 2026]:

| ID | Menu item | Tests |
|---|---|---|
| T1 | AUDIO1, AUDIO2 | audio paths |
| T2 | VOLUME | a level check |
| T3 | CARD | the SD card |
| T4 | USB | USB on/off |
| T5 | LCD | the display |
| T6 | RTC | the real-time clock |
| T7 | ROM | an EEPROM read/write test |
| T8 | SWITCH | a key test: shows each control pressed, by name |
| T9 | BG | the backlight |
| T10 | VERSION | model, firmware version, serial, date, time |
| T11 | MIDI | a MIDI send/receive test |

The main screen is a live monitor: the current key by name, the encoder value, an LED field, the SD-card presence
and ADC type, and the SDRAM part type. **The ROM test writes the EEPROM and the CARD test can write the card** —
viewing the menus is harmless, running those two is not.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | SD-card route | hold STOP + REW at power-on; the unit reads a firmware file from the card's `UTILITY` folder and shows a `PROGRAM UPDATE` screen | code; documented (the family's update guide) |
| U2 | USB route | the USB control channel carries firmware-update commands (write-start, data transfer, data check, status), which TASCAM's Update Manager drives. **Never send these** | code |
| U3 | What the app refuses | the running application logs-and-ignores most of the control channel; the update path is a distinct set of commands | code |
| U4 | Recovery | no recovery path beyond the two update routes is known | — |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the combinations of K4 do anything on V1.00 |
| Q2 | The boot loader itself (not in the image file) |


# Studio Bridge: file and filesystem formats

The unit records to an SD card as ordinary WAV files, one per track, next to a small song file of its own. This page
gives both, as read from songs a V1.00 unit recorded. The firmware image is in
[boot-and-firmware.md](boot-and-firmware.md); the USB control channel is in
[midi-undocumented.md](midi-undocumented.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | SD card | `MTR/` (songs), `MUSIC/` (files for import and SD PLAY, mix exports), `UTILITY/` (firmware updates), and `tascam_m.sys` at the root | the recorder; a computer over USB in storage mode, where the card is an ordinary USB drive | documented; measured 3 Dec 2026 |
| M2 | flash in the unit | a 512-byte parameter block: `TASCAM_M`, the serial number at 0x28, a byte-sum checksum at 0x1FC | the control channel reads the serial (`38`) and can set it (`3A`, never send); no other setter was found | code; measured 14 Dec 2026 (the read) |

There is no song index: the unit lists the folders it finds in `MTR/` [measured].

## Formats

### `tascam_m.sys`

2,360 bytes, starting with `TASCAM_M`. The name of the song last loaded is at 0x83C [measured 3 Dec 2026]. The rest is
not decoded.

### A song: `MTR/<NAME>/`

The folder's name is the song's name; the unit's own are `YYMMDD_NNNN`.

| ID | File | Contents | Tag |
|---|---|---|---|
| S1 | `song.sys` | 2,048 bytes, below | measured 3 Dec 2026 |
| S2 | `01_<NAME>_TR01.wav` to `…_TR24.wav` | one mono file per track, always all 24. An unused track is a header without samples (5,548 bytes). Tracks may differ in length | measured 3 Dec 2026 |
| S3 | `tempTr1_A.wav` to `tempTr24_A.wav` | empty | measured 3 Dec 2026 |

The song's length is stored nowhere; it follows from the WAVs. A folder built on a computer to this layout and copied into
`MTR/` was loaded and played [measured 3 Dec 2026].

#### `song.sys` (little-endian)

| ID | Offset | Value | Meaning | Tag |
|---|---|---|---|---|
| Y1 | 0x00 | `TASCAM_M`, then `04 00 02 00` | header | measured |
| Y2 | 0x20 | 0 or 1 | song protect | measured |
| Y3 | 0x36 | `03 01` in every song seen | probably 48 kHz, 24-bit | inferred |
| Y4 | 0x5C | 4 bytes | creation date, then time, in FAT form | measured |
| Y5 | 0xD0–0x25B | 99 × 32-bit | marks, as sample positions in order; `FFFFFFFF` = unused | measured |
| Y6 | 0x25C | 32-bit | tempo in BPM | measured |
| Y7 | 0x260–0x28E | the same in every song seen | perhaps the metronome settings | inferred |
| Y8 | 0x2E0 | 1 in songs recorded on the unit, 0 where tracks were only imported | not known; 0 loads | measured |

#### Track WAVs

Plain PCM, mono, with a 5,548-byte header; the songs read were 48 kHz, 24-bit.

| ID | Chunk | Size | Contents | Tag |
|---|---|---|---|---|
| W1 | `bext` | 1,116 | broadcast-WAV block, version 1: originator `TASCAM Studio Bridge`, date and time | measured |
| W2 | `cue ` | 2,380 | 99 cue points. A set mark has its number and position; an unused one has id `FF000000` + n and zeros | measured |
| W3 | `LIST` | 1,984 | `adtl` with 99 labels: `MARK_01` and so on for set marks | measured |
| W4 | `fmt ` | 16 | PCM, format tag 1 | measured |
| W5 | `data` | | the samples | measured |

Marks are copied into the cue points of tracks recorded after they were set. **TRACK IMPORT wants a plain header too**: a
24-bit file with the extensible format tag gives a file error [measured 3 Dec 2026].

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether marks are read from `song.sys`, from the WAVs, or both |
| Q2 | Files at 44.1 kHz or 16-bit, and what Y3, Y7 and Y8 hold then |


# Studio Bridge: menu map

How to reach every screen of the Studio Bridge. The menu tree and the labels come from the owner's manual; how each
screen treats MENU, F1–F4, ENTER and the dial was read from the **V1.01** firmware and is the part the manual leaves
out. The unit that was measured runs V1.00, so a row tagged `code` alone has not been seen on a unit. The map is
complete for the recorder, the menus, SD PLAY, storage and DAW control mode. The factory test pages are entered but
not walked, and two power-on combinations are not resolved.

The format is explained in [the template](../TEMPLATE/menu-map.md); `python3 menumap.py route studio-bridge STATE`
prints a route. Remote messages are from [midi-undocumented.md](midi-undocumented.md): read its hazard note and
"Remote navigation" below before sending any.

## Panel

The messages go to the **USB vendor control channel** (OUT, `bmRequestType 0x40`, `bRequest 0x1D`, value 0, index 0),
not over MIDI. Every remote cell on this page is one complete message.

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MENU | Meter to Home, Home to the MENU list, MENU list to Home. Inside the menus it depends on the page: see "Going back". Nothing on the recording screen | `1C 04 01 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| C2 | F1–F4 | do what the label above them says. **F1 is `EXIT`, `NO`, `STOP` or `HOME`** on every page but Home, Meter and the recording screen; F4 is `YES` or `OK` | `1C 04 1A 00 00 00 00 00`, `1C 04 1B 00 00 00 00 00`, `1C 04 1C 00 00 00 00 00`, `1C 04 1D 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| C3 | JOG | the MULTI JOG dial. In a list: moves the highlight, stopping at both ends. On Home: the song position | right `1C 04 0C 00 00 00 00 00`, left `1C 04 0B 00 00 00 00 00`, one step each | documented; code. Measured 15 Dec 2026 on V1.00: `0C` then `0D` moved one step; `0C` and `0B` alone are not proven |
| C4 | ENTER | press the MULTI JOG dial: opens the highlighted item, stores the highlighted value, clears a message | `1C 04 02 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| C5 | SHIFT | turns the second functions on; its LED shows it. It can **stay on**, also from power-on: then F1–F4 on Home read `NEW` `ALL` `SOLO` `MONI` | none | documented; measured 15 Dec 2026 |
| C6 | ▶/II (PLAY) | plays or pauses. Works on Home, Meter, AUTO PUNCH, SOLO MONITOR and SD PLAY; **ignored in the other menus** | `1C 04 06 00 00 00 00 00` | documented; code; measured 15 Dec 2026 (Home) |
| C7 | ■ (STOP) | pressed once while playing: pauses; twice: stops. Works on most pages; not while a message or question is up, on the Home position editor, or while a card job runs. In DAW control mode it goes to the DAW. Pressed when already stopped, it goes to the start | `1C 04 07 00 00 00 00 00` | documented; code; measured 15 Dec 2026 (pause, stop) |
| C8 | ● (REC) | starts recording. Works only on Home and Meter. With nothing armed: the message `No Armed Track` | `1C 04 0A 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| C9 | ◀◀, ▶▶ | previous or next point: song start and end, punch points, marks. Held: search. With STOP held: where recording last started or stopped | `1C 04 08 00 00 00 00 00`, `1C 04 09 00 00 00 00 00` (a press, not a hold) | documented; code; measured 15 Dec 2026 |
| C10 | REC 1–24 | one per track: arms it. With SHIFT: solo monitoring. On SOLO MONITOR: solo on or off | none | documented; code |
| C11 | CLICK START/STOP | starts and stops the metronome on any page; taps the tempo on the TEMPO page | none | documented |
| C12 | POWER | on the back. Switch off only when stopped: what is being recorded can be lost | none | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> meter: power-on
    off --> daw: if it was off in DAW mode
    off --> card_dialog: card not usable
    off --> test: REC 1+REC 2 held
    off --> firmware_update: STOP+REW held
    meter --> home: MENU
    home --> meter: F1
    home --> menu: MENU
    menu --> home: MENU or F1
    home --> recording: REC
    recording --> home: STOP
    home --> message: something refused
    message --> home: ENTER only
    home --> phones: SHIFT+F4
    home --> solo_monitor: SHIFT+F3
    menu --> song: SONG
    menu --> click_metronome: CLICK
    menu --> mtr: MTR
    mtr --> track_edit: TRACK EDIT
    menu --> midi: MIDI
    menu --> auto_monitor: AUTO MONITOR
    menu --> phones: PHONES/MONITOR
    menu --> input_output: INPUT OUTPUT
    menu --> mix_export: STEREO MIX EXPORT
    menu --> sd_play: SD PLAY
    menu --> storage: STORAGE
    menu --> daw: DAW CONTROLLER
    menu --> system: SYSTEM
    system --> format: MEDIA FORMAT
```

## States

`meter` is where the unit starts, so every path begins there, with SHIFT off and the recorder stopped. **A list opens on
the item last used since power-on** (MENU, CLICK, MTR, TRACK EDIT, MIDI, PHONES/MONITOR, INPUT OUTPUT, SONG NAME and
SYSTEM; the others open on their first item), so the paths run the dial to one end first and count from there [code].
By hand, just look and turn. "Menu path" is the short form.

The `value-list` pages stand for every list of values. They look alike and differ only in what MENU does.

| ID | State | Menu path | You see | Path | Set here | Tag |
|---|---|---|---|---|---|---|
| S1 | `meter` |  | counter and level bars; F labels `SEL.` `1-8` `9-16` `17-24`. The four sources look alike but for a title: none (track levels), `ANALOG INPUT`, `USB RETURN`, `ANALOG OUTPUT` | (home) | which source (F1) and which eight channels (F2–F4) | documented; code; measured 15 Dec 2026 |
| S2 | `home` |  | song name, big counter; F labels `METR` `RPT` `UNDO`/`REDO`/blank `MARK`; with SHIFT on: `NEW` `ALL` `SOLO` `MONI` | MENU | the song position (JOG), repeat, record arming (with SHIFT) | documented; code; measured 15 Dec 2026 |
| S3 | `home-locate` |  | Home with one field of the counter highlighted | MENU, ENTER | the position: seconds, then minutes, then hours (bars and beats when `BAR DISP` is on) | documented; code |
| S4 | `undo` |  | box on Home: `UNDO last REC ?`, `UNDO TRACK CLEAR?`, `UNDO NORMALIZE?` or `REDO ?`; `NO` … `YES` | MENU, F3 |  | documented; code |
| S5 | `mark-clear` |  | box: `Mark Clear` / `Are you sure ?`; `NO` … `YES` | MENU, F4 |  | documented; code |
| S6 | `recording` |  | like Home, transport icon ●, REC lit; F labels `METR` blank blank `MARK` | MENU, REC | marks | documented; code |
| S7 | `message` |  | box with an (i) icon and an `ENTER` label, for example `No Armed Track` | MENU, REC |  | documented; code; measured 15 Dec 2026 |
| S8 | `value-list.menu` |  | a list of values, the present one highlighted; title = the setting; `EXIT` on F1. Opened from any list but the next two | MENU, MENU, JOG left x11, JOG right x3, ENTER, ENTER | the setting named in the title | documented; code |
| S9 | `value-list.monitor` |  | a list of values, the present one highlighted; title = the setting; `EXIT` on F1. Opened from PHONES/MONITOR or STEREO MONITOR | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG left x3, ENTER | the setting named in the title | documented; code |
| S10 | `value-list.footsw` |  | a list of values, the present one highlighted; title = the setting; `EXIT` on F1. Opened from FOOTSW1 or FOOTSW2 | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x3, ENTER, ENTER, ENTER | the setting named in the title | documented; code |
| S11 | `home-new` |  | the NEW page, opened from Home | MENU, SHIFT+F1 | the same as `song.new` | documented; code |
| S12 | `home-new-name` |  | the NAME EDIT page, opened from there | MENU, SHIFT+F1, F2 | the new song's name | documented; code |
| S13 | `menu.song` | MENU > SONG | `MENU`; SONG highlighted; `HOME` on F1 | MENU, MENU, JOG left x11 |  | documented; code |
| S14 | `menu.click` | MENU > CLICK | `MENU`; CLICK highlighted; `HOME` on F1 | MENU, MENU, JOG left x11, JOG right |  | documented; code |
| S15 | `menu.mtr` | MENU > MTR | `MENU`; MTR highlighted; `HOME` on F1 | MENU, MENU, JOG left x11, JOG right x2 |  | documented; code |
| S16 | `menu.midi` | MENU > MIDI | `MENU`; MIDI highlighted; `HOME` on F1 | MENU, MENU, JOG left x11, JOG right x3 |  | documented; code |
| S17 | `menu.auto-monitor` | MENU > AUTO MONITOR | `MENU`; AUTO MONITOR highlighted; `HOME` on F1 | MENU, MENU, JOG left x11, JOG right x4 |  | documented; code |
| S18 | `menu.phones-monitor` | MENU > PHONES/MONITOR | `MENU`; PHONES/MONITOR highlighted; `HOME` on F1 | MENU, MENU, JOG left x11, JOG right x5 |  | documented; code |
| S19 | `menu.input-output` | MENU > INPUT OUTPUT | `MENU`; INPUT OUTPUT highlighted; `HOME` on F1 | MENU, MENU, JOG right x11, JOG left x5 |  | documented; code |
| S20 | `menu.stereo-mix-export` | MENU > STEREO MIX EXPORT | `MENU`; STEREO MIX EXPORT highlighted; `HOME` on F1 | MENU, MENU, JOG right x11, JOG left x4 |  | documented; code |
| S21 | `menu.sd-play` | MENU > SD PLAY | `MENU`; SD PLAY highlighted; `HOME` on F1 | MENU, MENU, JOG right x11, JOG left x3 |  | documented; code |
| S22 | `menu.storage` | MENU > STORAGE | `MENU`; STORAGE highlighted; `HOME` on F1 | MENU, MENU, JOG right x11, JOG left x2 |  | documented; code |
| S23 | `menu.daw-controller` | MENU > DAW CONTROLLER | `MENU`; DAW CONTROLLER highlighted; `HOME` on F1 | MENU, MENU, JOG right x11, JOG left |  | documented; code |
| S24 | `menu.system` | MENU > SYSTEM | `MENU`; SYSTEM highlighted; `HOME` on F1 | MENU, MENU, JOG right x11 |  | documented; code |
| S25 | `song.list` | MENU > SONG | `SONG`: the songs on the card; `EXIT` `DATE` `SIZE` `NEW` | MENU, MENU, JOG left x11, ENTER | list shows dates (F2) or sizes (F3) | documented; code |
| S26 | `song-actions.load` | MENU > SONG > a song | pop-up list over the songs; `LOAD` (`SAVE` for the current song) highlighted | MENU, MENU, JOG left x11, ENTER, ENTER |  | documented; code |
| S27 | `song-actions.information` | MENU > SONG > a song | pop-up list over the songs; `INFORMATION` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right |  | documented; code |
| S28 | `song-actions.clr-all-marks` | MENU > SONG > a song | pop-up list over the songs; `CLR ALL MARKS` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x2 |  | documented; code |
| S29 | `song-actions.delete` | MENU > SONG > a song | pop-up list over the songs; `DELETE` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x3 |  | documented; code |
| S30 | `song-actions.protect` | MENU > SONG > a song | pop-up list over the songs; `PROTECT` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x4 |  | documented; code |
| S31 | `song-actions.unprotect` | MENU > SONG > a song | pop-up list over the songs; `UNPROTECT` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x5 |  | documented; code |
| S32 | `song-actions.rename` | MENU > SONG > a song | pop-up list over the songs; `RENAME` highlighted | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x6 |  | documented; code |
| S33 | `song.information` |  | `INFORMATION`: name, format, size, date; a turn further `Create: Model 24/16/12` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right, ENTER |  | documented; code |
| S34 | `song.clear-marks` |  | `CLR ALL MARKS` / `Are you sure?`; `NO` … `YES` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x2, ENTER |  | documented; code |
| S35 | `song.delete` |  | `DELETE` / `Are you sure?`; `NO` … `YES` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x3, ENTER |  | documented; code |
| S36 | `song.protect` |  | `PROTECT` / `Are you sure?` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x4, ENTER |  | documented; code |
| S37 | `song.unprotect` |  | `UNPROTECT` / `Are you sure?` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x5, ENTER |  | documented; code |
| S38 | `song.rename` |  | `RENAME`: name and a row of characters; `EXIT` `←` `→` `OK` | MENU, MENU, JOG left x11, ENTER, ENTER, JOG right x6, ENTER | the name, up to 11 characters | documented; code |
| S39 | `song.new` | MENU > SONG > F4 NEW | `NEW`: name and format; `EXIT` `NAME` blank `OK` | MENU, MENU, JOG left x11, ENTER, F4 | format: 44.1/48 kHz, 16/24 bit | documented; code |
| S40 | `song.new-name` |  | `NAME EDIT`; `EXIT` `←` `→` `OK` | MENU, MENU, JOG left x11, ENTER, F4, F2 | the new song's name | documented; code |
| S41 | `click.setting` | MENU > CLICK > SETTING | `CLICK`; SETTING highlighted | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2 |  | documented; code |
| S42 | `click.metronome` | MENU > CLICK > METRONOME | `CLICK`; METRONOME highlighted | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, JOG right |  | documented; code |
| S43 | `click.count-in` | MENU > CLICK > COUNT IN | `CLICK`; COUNT IN highlighted | MENU, MENU, JOG left x11, JOG right, ENTER, JOG right x2 |  | documented; code |
| S44 | `click-setting` |  | `CLICK SETTING`; one item, `CLICK OUT` | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, ENTER |  | documented; code |
| S45 | `click-out` |  | `CLICK OUT`: `MODE`, `VOLUME` | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, ENTER, ENTER | via a value list: when the click sounds (OFF, COUNT IN+REC, REC, REC&PLAY); volume 0–50 | documented; code |
| S46 | `metronome` |  | `METRONOME`: `BAR DISP`, `TEMPO`, `SIGNATURE`, `SOUND`, `ACCENT` | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, JOG right, ENTER | via a value list: all but the tempo | documented; code |
| S124 | `metronome-tempo` |  | `METRONOME` with `TEMPO` highlighted | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, JOG right, ENTER, JOG right |  | code |
| S47 | `tempo` |  | `TEMPO`: a number and `TAP`; `EXIT` … `CLIC` | MENU, MENU, JOG left x11, JOG right, ENTER, JOG left x2, JOG right, ENTER, JOG right, ENTER | 20–250 BPM by JOG or by tapping CLICK; the click sounds (F4) | documented; code |
| S48 | `mtr.track-edit` | MENU > MTR > TRACK EDIT | `MTR`; TRACK EDIT highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2 |  | documented; code |
| S49 | `mtr.auto-punch` | MENU > MTR > AUTO PUNCH | `MTR`; AUTO PUNCH highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, JOG right |  | documented; code |
| S50 | `mtr.pre-roll` | MENU > MTR > A.PUNCH PRE ROLL | `MTR`; A.PUNCH PRE ROLL highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG right x2 |  | documented; code |
| S51 | `auto-punch` |  | `AUTO PUNCH`: counter, `IN:`, `OUT:`; `EXIT` `CLR` `I/O` `ON`/`OFF` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, JOG right, ENTER | punch points, punch on or off | documented; code |
| S52 | `pre-roll` |  | `A.PUNCH PRE ROLL` / `AMOUNT:` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG right x2, ENTER | OFF or 1–10 s; takes effect at once | documented; code |
| S53 | `track-edit.track-clear` | MENU > MTR > TRACK EDIT > TRACK CLEAR | `TRACK EDIT`; TRACK CLEAR highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3 |  | documented; code |
| S54 | `track-edit.import` | MENU > MTR > TRACK EDIT > IMPORT | `TRACK EDIT`; IMPORT highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, JOG right |  | documented; code |
| S55 | `track-edit.track-swap` | MENU > MTR > TRACK EDIT > TRACK SWAP | `TRACK EDIT`; TRACK SWAP highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG right x3, JOG left |  | documented; code |
| S56 | `track-edit.normalize` | MENU > MTR > TRACK EDIT > NORMALIZE | `TRACK EDIT`; NORMALIZE highlighted | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG right x3 |  | documented; code |
| S57 | `track-clear.pick` |  | `TRACK CLEAR` / `TRACK(S):`; `EXIT` `ALL` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, ENTER | the track, or one of 23 neighbouring pairs, cleared together | documented; code |
| S58 | `track-clear.ask` |  | `TRACK` n / `Are you sure?`; `NO` … `YES` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, ENTER, ENTER |  | documented; code |
| S59 | `track-clear.ask-all` |  | `ALL TRACKS CLEAR` / `Are you sure?` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, ENTER, F2 |  | documented; code |
| S60 | `import.files` |  | `TRACK IMPORT`: files of the card's `MUSIC` folder; `EXIT` `←` blank `OK` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, JOG right, ENTER | which file | documented; code |
| S61 | `import.bit-depth` |  | box `Conv. bitlength` / `Import 16bit file into 24bit song.` (or the reverse); `NO` … `YES` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, JOG right, ENTER, F4 |  | documented; code |
| S62 | `import.target` |  | `TRACK IMPORT` / `TARGET` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG left x3, JOG right, ENTER, F4 | the empty track or pair to fill | documented; code |
| S63 | `track-swap` |  | `TRACK SWAP`: `A :`, `B :`, `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG right x3, JOG left, ENTER | tracks A and B (ENTER moves between them) | documented; code |
| S64 | `normalize` |  | `NORMALIZE`: `TRACK:`, `LEVEL:`, `Are you sure ?`; `NO` … `YES`; afterwards `Process done` | MENU, MENU, JOG left x11, JOG right x2, ENTER, JOG left x2, ENTER, JOG right x3, ENTER | track; level 0 to −20 dB (ENTER moves between them) | documented; code |
| S65 | `midi` | MENU > MIDI | `MIDI`: `MIDI TIMECODE`, `MIDI CLOCK/SPP` | MENU, MENU, JOG left x11, JOG right x3, ENTER | via a value list: both OFF or ON | documented; code |
| S66 | `auto-monitor` | MENU > AUTO MONITOR | `AUTO MONITOR`: `ON`, `OFF` | MENU, MENU, JOG left x11, JOG right x4, ENTER | ON or OFF | documented; code |
| S67 | `phones.mix-mode` | MENU > PHONES/MONITOR > MIX MODE | `PHONES/MONITOR`; MIX MODE highlighted | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG left x3 | via a value list | documented; code |
| S68 | `phones.mix-level-pad` | MENU > PHONES/MONITOR > MIX LEVEL PAD | `PHONES/MONITOR`; MIX LEVEL PAD highlighted | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG left x3, JOG right | via a value list | documented; code |
| S69 | `phones.stereo-monitor` | MENU > PHONES/MONITOR > STEREO MONITOR | `PHONES/MONITOR`; STEREO MONITOR highlighted | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG right x3, JOG left |  | documented; code |
| S70 | `phones.solo-monitor` | MENU > PHONES/MONITOR > SOLO MONITOR | `PHONES/MONITOR`; SOLO MONITOR highlighted | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG right x3 |  | documented; code |
| S71 | `stereo-monitor` |  | `STEREO MONITOR`: `TRACK 1/2` and so on, 12 pairs | MENU, MENU, JOG left x11, JOG right x5, ENTER, JOG right x3, JOG left, ENTER | via a value list: MONO or STEREO for each pair | documented; code |
| S72 | `solo-monitor` |  | `SOLO MONITOR`: 24 boxes and a level dial | MENU, SHIFT+F3 | solo level (JOG); tracks in solo (the REC buttons) | documented; code |
| S73 | `input-output.input-phase` | MENU > INPUT OUTPUT > INPUT PHASE | `INPUT OUTPUT`; INPUT PHASE highlighted | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG left x2 |  | documented; code |
| S74 | `input-output.gain-boost` | MENU > INPUT OUTPUT > INPUT GAIN BOOST | `INPUT OUTPUT`; INPUT GAIN BOOST highlighted | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG left x2, JOG right |  | documented; code |
| S75 | `input-output.output-pad` | MENU > INPUT OUTPUT > OUTPUT PAD | `INPUT OUTPUT`; OUTPUT PAD highlighted | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG right x2 |  | documented; code |
| S76 | `input-phase` |  | `INPUT PHASE`: a list of channels | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG left x2, ENTER | via a value list: NORMAL or INVERT for each channel | documented; code |
| S77 | `gain-boost` |  | `INPUT GAIN BOOST`: a list of channels | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG left x2, JOG right, ENTER | via a value list: OFF to +12 dB, for ALL or one channel | documented; code |
| S78 | `output-pad` |  | `OUTPUT PAD`: a list of channels | MENU, MENU, JOG right x11, JOG left x5, ENTER, JOG right x2, ENTER | via a value list: OFF to −24 dB, for ALL or one channel | documented; code |
| S79 | `mix-export.ask` | MENU > STEREO MIX EXPORT | `STEREO MIX EXPORT` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG right x11, JOG left x4, ENTER |  | documented; code |
| S80 | `mix-export.overwrite` |  | box `OVERWRITE` / `File exists` / `Overwrite it?`; `NO` blank **`YES` on F3** | MENU, MENU, JOG right x11, JOG left x4, ENTER, F4 |  | documented; code |
| S81 | `mix-export.working` |  | the same page with a progress box; `STOP` on F1 | MENU, MENU, JOG right x11, JOG left x4, ENTER, F4 |  | documented; code |
| S82 | `sd-play.files` | MENU > SD PLAY | `SD PLAY`: files of the `MUSIC` folder; `EXIT` `←` blank `PLAY` | MENU, MENU, JOG right x11, JOG left x3, ENTER | which file | documented; code |
| S83 | `sd-play.playing` |  | `SD PLAY` on a Home-like page; `EXIT` `RPT` `<<` `>>` | MENU, MENU, JOG right x11, JOG left x3, ENTER, F4 | repeat mode, position. The first time after power-on a message comes up first and takes an ENTER (M78) | documented; code |
| S84 | `storage.ask` | MENU > STORAGE | `STORAGE` / `Switch to storage mode.` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG right x11, JOG left x2, ENTER |  | documented; code |
| S85 | `storage.connected` |  | `STORAGE` / `USB` / `connected`; `EXIT` on F1 | MENU, MENU, JOG right x11, JOG left x2, ENTER, F4 |  | documented; code |
| S86 | `daw.modes` | MENU > DAW CONTROLLER | `MODE`: nine DAW names, such as `MCU - Live` and `HUI - Pro Tools` | MENU, MENU, JOG right x11, JOG left, ENTER | which DAW | documented; code |
| S87 | `daw.ask` |  | `DAW CONTROLLER` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG right x11, JOG left, ENTER, ENTER |  | documented; code |
| S88 | `daw.marker` |  | `DAW CONTROLLER`, the DAW's name, `MARKER` over F2–F4 | MENU, MENU, JOG right x11, JOG left, ENTER, ENTER, F4 | the DAW, not the unit | documented; code |
| S89 | `daw.track` |  | `DAW CONTROLLER`, the DAW's name, a repeat icon and `TRACK` over F2–F4 | MENU, MENU, JOG right x11, JOG left, ENTER, ENTER, F4 | the DAW, not the unit | documented; code |
| S90 | `daw.exit` |  | box `DAW CONTROLLER` / `Are you sure to exit?`; `NO` … `YES` | MENU, MENU, JOG right x11, JOG left, ENTER, ENTER, F4, F1 |  | documented; code |
| S91 | `system.information` | MENU > SYSTEM > INFORMATION | `SYSTEM`; INFORMATION highlighted | MENU, MENU, JOG right x11, ENTER, JOG left x8 |  | documented; code |
| S92 | `system.manuals` | MENU > SYSTEM > MANUALS | `SYSTEM`; MANUALS highlighted | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right |  | documented; code |
| S93 | `system.date-time` | MENU > SYSTEM > DATE/TIME | `SYSTEM`; DATE/TIME highlighted | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x2 |  | documented; code |
| S94 | `system.song-name` | MENU > SYSTEM > SONG NAME | `SYSTEM`; SONG NAME highlighted | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x3 |  | documented; code |
| S95 | `system.display` | MENU > SYSTEM > DISPLAY | `SYSTEM`; DISPLAY highlighted | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x4 |  | documented; code |
| S96 | `system.footsw` | MENU > SYSTEM > FOOTSW | `SYSTEM`; FOOTSW highlighted | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x3 |  | documented; code |
| S97 | `system.usb-audio` | MENU > SYSTEM > USB AUDIO | `SYSTEM`; USB AUDIO highlighted | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x2 |  | documented; code |
| S98 | `system.initialize` | MENU > SYSTEM > INITIALIZE | `SYSTEM`; INITIALIZE highlighted | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left |  | documented; code |
| S99 | `system.media-format` | MENU > SYSTEM > MEDIA FORMAT | `SYSTEM`; MEDIA FORMAT highlighted | MENU, MENU, JOG right x11, ENTER, JOG right x8 |  | documented; code |
| S100 | `information.card` |  | `CARD`: total, used and remaining size | MENU, MENU, JOG right x11, ENTER, JOG left x8, ENTER |  | documented; code |
| S101 | `information.song` |  | `SONG` / `TOTAL SONG` | MENU, MENU, JOG right x11, ENTER, JOG left x8, ENTER, JOG right |  | documented; code |
| S102 | `information.system` |  | `SYSTEM`: `SERIAL No.`, `FIRMWARE` | MENU, MENU, JOG right x11, ENTER, JOG left x8, ENTER, JOG right x2 |  | documented; code |
| S103 | `manuals` |  | `DOCUMENT PAGE` and a 2D code; the backlight goes bright | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right, ENTER |  | documented; code |
| S104 | `date-time` |  | `DATE/TIME`; `EXIT` `←` `→` `SET` | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x2, ENTER | date and time; the clock display stands still while you edit | documented; code |
| S105 | `song-name` |  | `SONG NAME`: `TYPE`, and `EDIT` when the type is WORD | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x3, ENTER | via a value list: DATE or WORD | documented; code |
| S125 | `song-name-edit` |  | `SONG NAME` with `EDIT` highlighted; there only when the type is WORD | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x3, ENTER, JOG right |  | code |
| S106 | `word-edit` |  | `WORD EDIT`; `EXIT` `←` `→` `OK` | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x3, ENTER, JOG right, ENTER | the 6-character start of new song names | documented; code |
| S107 | `display` |  | `DISPLAY`: `CONTRAST:`, `DIMMER :` | MENU, MENU, JOG right x11, ENTER, JOG left x8, JOG right x4, ENTER | contrast 22–45, dimmer HIGH or LOW; take effect at once | documented; code |
| S108 | `footsw.pick` |  | `FOOTSW`: `FOOTSW1`, `FOOTSW2` | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x3, ENTER |  | documented; code |
| S109 | `footsw.settings` |  | `FOOTSW1` or `FOOTSW2`: `MODE`, `POLARITY` | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x3, ENTER, ENTER | via a value list: function, polarity | documented; code |
| S110 | `usb-audio` |  | `USB AUDIO` / `PC CH1/2` | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left x2, ENTER | via a value list: where the computer's channels 1/2 go (channels 1/2 or 23/24) | documented; code |
| S111 | `initialize` |  | `INITIALIZE` / `Restore factory setup` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG right x11, ENTER, JOG right x8, JOG left, ENTER |  | documented; code |
| S112 | `format.method` |  | `MEDIA FORMAT`: `QUICK`, `ERASE` | MENU, MENU, JOG right x11, ENTER, JOG right x8, ENTER |  | documented; code |
| S113 | `format.ask` |  | `QUICK` or `ERASE` / `All data erased` / `Are you sure ?`; `NO` … `YES` | MENU, MENU, JOG right x11, ENTER, JOG right x8, ENTER, ENTER |  | documented; code |
| S114 | `setup.language` |  | `LANGUAGE`: a list | power-on: nothing held | the display language | code |
| S115 | `setup.date-time` |  | `DATE/TIME` before the start-up screen | power-on: nothing held | date and time | documented; code |
| S116 | `card-dialog.system-file` |  | box `No sys file` / `Make sys file` / `Are you sure ?`, or `Invalid sys file`; every key but ENTER is ignored; also when such a card is put in | power-on: nothing held |  | documented; code |
| S117 | `card-dialog.format` |  | box `MBR error` / `Init card`, or `Format error` / `Are you sure ?`; every key but ENTER is ignored; also when such a card is put in. `Invalid card` and `Card protected`, with `Change card`, ignore ENTER too | power-on: nothing held |  | documented; code |
| S118 | `test.main` |  | `TEST MODE`: `KEY [ ]`, `ENC`, `LED`, `CARD`, `DDR` | power-on: REC 1+REC 2 |  | code; measured 15 Dec 2026 |
| S119 | `test.menu` |  | `TEST MENU`: AUDIO1, AUDIO2, VOLUME, CARD, USB, LCD, RTC, ROM, SWITCH, BG, VERSION, MIDI | power-on: REC 1+REC 2, MENU |  | code |
| S120 | `test.running` |  | one test's own page | power-on: REC 1+REC 2, MENU, ENTER |  | code |
| S121 | `firmware-update` |  | `PROGRAM UPDATE`; `No Update File` if the card's `UTILITY` folder has none | power-on: STOP+◀◀ |  | code |
| S122 | `firmware-downgrade` |  | `PROGRAM UPDATE`, the same page as `firmware-update` | power-on: STOP+REC+◀◀ |  | code |
| S123 | `boot-mode` |  | not known. The combinations stand in the table of power-on keys, but nothing in V1.01 was found to ask for them, so there they probably do nothing | power-on: PLAY+MENU |  | code; inferred |

## Going back

F1 always goes **one step back**. MENU doesn't: the firmware treats it page by page [code].

| ID | Page | MENU goes to | F1 goes to |
|---|---|---|---|
| G1 | most menu pages, at any depth | the MENU list | one step back |
| G2 | the MENU list | Home | Home |
| G3 | the SONG list, its pop-up and its questions | **Home** | one step back |
| G4 | RENAME, NEW, NAME EDIT, WORD EDIT | one step back, dropping the change | the same |
| G5 | DATE/TIME, USB AUDIO, FOOTSW and the pages under it | the SYSTEM list | one step back |
| G6 | PHONES/MONITOR and SOLO MONITOR | where they were opened from | the same |
| G7 | STEREO MONITOR and the value lists of PHONES/MONITOR | one step back | the same |
| G8 | SD PLAY (both pages), TRACK IMPORT, USB storage connected | **nothing** | one step back (storage: Home) |
| G9 | a message | nothing | nothing: **only ENTER clears it** |
| G10 | a small yes/no box (Mark Clear, bit depth) | nothing | closes it: no |
| G11 | the undo box on Home | closes it without undoing, and opens the MENU list | closes it: no |
| G12 | DAW control mode | swaps the MARKER and TRACK pages | the exit question |
| G13 | the recording screen | nothing | the Meter; MENU there comes back |

**What is refused while recording:** all menus. MENU does nothing on the recording screen, and on the Meter it returns
to it; only the Meter, SOLO MONITOR and PHONES/MONITOR open [code]. **While playing** the menus do open [code], although
the manual tells you to stop first. Inside them PLAY and REC are ignored, STOP works, and three things silently don't
open unless the recorder is stopped: CLICK OUT `MODE`, `TEMPO` and `SIGNATURE` [code].

## Moves

Moves that act and stay are listed where they matter. A cell `back` means the page it was opened from.

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on: nothing held | `meter` | normally | none | documented; code |
| M2 | `off` | power-on: nothing held | `daw.marker` | if it was switched off in DAW control mode | none | documented; code |
| M3 | `off` | power-on: nothing held | `daw.track` | the same, if that page was shown last | none | code |
| M4 | `off` | power-on: nothing held | `setup.language` | no language stored yet | none | code |
| M5 | `off` | power-on: nothing held | `setup.date-time` | first start, or the clock has lost its time | none | documented; code |
| M6 | `off` | power-on: nothing held | `card-dialog.system-file` | the card has no system file, or a bad one | none | documented; code |
| M7 | `off` | power-on: nothing held | `card-dialog.format` | the card can't be read | none | documented; code |
| M8 | `off` | power-on: REC 1+REC 2 | `test.main` | track REC buttons 1 and 2, no other key | none | code; measured 15 Dec 2026 |
| M9 | `off` | power-on: STOP+◀◀ | `firmware-update` |  | none | code; documented for the Model 24 |
| M10 | `off` | power-on: STOP+REC+◀◀ | `firmware-downgrade` |  | none | code; reported for the Model 12 |
| M11 | `off` | power-on: PLAY+MENU | `boot-mode` |  | none | code |
| M12 | `card-dialog.system-file` | ENTER | `meter` | writes a system file to the card. For a card put in while the unit is on: Home, or the Meter if that was showing | `1C 04 02 00 00 00 00 00` | documented; code |
| M13 | `card-dialog.format` | ENTER | `meter` | **formats the card**; then as M12 | `1C 04 02 00 00 00 00 00` | documented; code |
| M14 | `setup.language` | ENTER | `meter` | takes the highlighted language; the start-up goes on | `1C 04 02 00 00 00 00 00` | code; inferred (the next screen) |
| M15 | `setup.date-time` | F4 | `meter` | start-up goes on. On V1.01 F1 or MENU do the same, keeping the date shown; **on V1.00 F1 can lock the keys** (H11) | `1C 04 1D 00 00 00 00 00` | documented; code |
| M16 | `meter` | MENU | `home` | not recording | `1C 04 01 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M17 | `meter` | MENU | back | while recording: the recording screen | `1C 04 01 00 00 00 00 00` | code |
| M18 | `meter` | F1 | same | next of the four sources, going round | `1C 04 1A 00 00 00 00 00` | documented; code |
| M19 | `meter` | F2 | same | channels 1–8 | `1C 04 1B 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M20 | `meter` | F3 | same | channels 9–16 | `1C 04 1C 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M21 | `meter` | F4 | same | channels 17–24 | `1C 04 1D 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M22 | `meter` | REC | same | starts recording if a track is armed; the Meter stays | `1C 04 0A 00 00 00 00 00` | code |
| M23 | `home` | MENU | `menu.*` | also while playing; opens on the item last used | `1C 04 01 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M24 | `home` | F1 | `meter` | SHIFT off | `1C 04 1A 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M25 | `home` | F2 | same | repeat: off, play once, loop; nothing while auto punch is on | `1C 04 1B 00 00 00 00 00` | documented; code |
| M26 | `home` | F3 | `undo` | only when the label `UNDO` or `REDO` shows | `1C 04 1C 00 00 00 00 00` | documented; code |
| M27 | `home` | F3 | `message` | `UNDO not available` | `1C 04 1C 00 00 00 00 00` | code |
| M28 | `home` | F4 | same | playing: adds a mark | `1C 04 1D 00 00 00 00 00` | documented; code |
| M29 | `home` | F4 | `mark-clear` | stopped or paused exactly on a mark | `1C 04 1D 00 00 00 00 00` | documented; code |
| M30 | `home` | ENTER | `home-locate` | stopped, with a song loaded | `1C 04 02 00 00 00 00 00` | documented; code |
| M31 | `home` | JOG right | same | moves the position on | `1C 04 0C 00 00 00 00 00` | documented; code |
| M32 | `home` | JOG left | same | moves the position back | `1C 04 0B 00 00 00 00 00` | documented; code |
| M33 | `home`, `meter` | SHIFT+F3 | `solo-monitor` |  | none | documented; code |
| M34 | `home`, `meter` | SHIFT+F4 | `phones.*` |  | none | documented; code |
| M35 | `home` | SHIFT+F1 | `home-new` | SHIFT can be latched: then F1 alone does this | none | documented; code |
| M36 | `home` | SHIFT+F2 | same | arms or disarms all tracks | none | documented; code |
| M37 | `home`, `meter` | SHIFT+REC n | `solo-monitor` | puts track n in solo | none | documented; code |
| M38 | `home` | REC | `recording` | a track is armed and the song and card can be written | `1C 04 0A 00 00 00 00 00` | documented; code |
| M39 | `home`, `meter` | REC | `message` | refused: `No Armed Track`, `Song is not loaded`, `Song protected` and others | `1C 04 0A 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M40 | `home-locate` | ENTER | same | next field | `1C 04 02 00 00 00 00 00` | documented; code |
| M41 | `home-locate` | ENTER | `home` | after the last field | `1C 04 02 00 00 00 00 00` | documented; code |
| M42 | `home-locate` | MENU | `home` | drops it | `1C 04 01 00 00 00 00 00` | code |
| M43 | `undo` | F4 | `home` | does it; the same button then offers the reverse | `1C 04 1D 00 00 00 00 00` | documented; code |
| M44 | `undo` | F1 | `home` | no | `1C 04 1A 00 00 00 00 00` | documented; code |
| M45 | `undo` | MENU | `menu.*` | closes the box without undoing, and opens the MENU list | `1C 04 01 00 00 00 00 00` | code |
| M46 | `mark-clear` | F4 | `home` | clears the mark | `1C 04 1D 00 00 00 00 00` | documented; code |
| M47 | `mark-clear` | F1 | `home` | no; MENU and ENTER do nothing here | `1C 04 1A 00 00 00 00 00` | documented; code |
| M48 | `recording` | F1 | `meter` | recording goes on | `1C 04 1A 00 00 00 00 00` | documented; code |
| M49 | `recording` | F4 | same | adds a mark | `1C 04 1D 00 00 00 00 00` | documented; code |
| M50 | `recording` | STOP | `home` | ends the recording | `1C 04 07 00 00 00 00 00` | documented; code |
| M51 | `recording` | SHIFT+F3 | `solo-monitor` |  | none | documented; code |
| M52 | `recording` | SHIFT+F4 | `phones.*` |  | none | documented; code |
| M53 | `message` | ENTER | back | some messages also go by themselves | `1C 04 02 00 00 00 00 00` | documented; code; measured 15 Dec 2026 |
| M54 | `menu.*`, `song-actions.*`, `click.*`, `mtr.*`, `track-edit.*`, `phones.*`, `input-output.*`, `system.*`, `information.*` | JOG right | next | a list stops at its ends | `1C 04 0C 00 00 00 00 00` | documented; code |
| M55 | `menu.*`, `song-actions.*`, `click.*`, `mtr.*`, `track-edit.*`, `phones.*`, `input-output.*`, `system.*`, `information.*` | JOG left | prev | a list stops at its ends | `1C 04 0B 00 00 00 00 00` | documented; code |
| M56 | `menu.*` | JOG left x11 | `menu.song` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M57 | `menu.*` | JOG right x11 | `menu.system` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M58 | `click.*` | JOG left x2 | `click.setting` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M59 | `click.*` | JOG right x2 | `click.count-in` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M60 | `mtr.*` | JOG left x2 | `mtr.track-edit` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M61 | `mtr.*` | JOG right x2 | `mtr.pre-roll` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M62 | `input-output.*` | JOG left x2 | `input-output.input-phase` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M63 | `input-output.*` | JOG right x2 | `input-output.output-pad` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M64 | `track-edit.*` | JOG left x3 | `track-edit.track-clear` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M65 | `track-edit.*` | JOG right x3 | `track-edit.normalize` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M66 | `phones.*` | JOG left x3 | `phones.mix-mode` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M67 | `phones.*` | JOG right x3 | `phones.solo-monitor` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M68 | `system.*` | JOG left x8 | `system.information` | from whatever item it opened on | `1C 04 0B 00 00 00 00 00` | code |
| M69 | `system.*` | JOG right x8 | `system.media-format` | from whatever item it opened on | `1C 04 0C 00 00 00 00 00` | code |
| M70 | `menu.song` | ENTER | `song.list` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M71 | `menu.click` | ENTER | `click.*` | opens on the item last used | `1C 04 02 00 00 00 00 00` | documented; code |
| M72 | `menu.mtr` | ENTER | `mtr.*` | opens on the item last used | `1C 04 02 00 00 00 00 00` | documented; code |
| M73 | `menu.midi` | ENTER | `midi` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M74 | `menu.auto-monitor` | ENTER | `auto-monitor` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M75 | `menu.phones-monitor` | ENTER | `phones.*` | opens on the item last used | `1C 04 02 00 00 00 00 00` | documented; code |
| M76 | `menu.input-output` | ENTER | `input-output.*` | opens on the item last used | `1C 04 02 00 00 00 00 00` | documented; code |
| M77 | `menu.stereo-mix-export` | ENTER | `mix-export.ask` | a song is loaded; otherwise a message | `1C 04 02 00 00 00 00 00` | documented; code |
| M78 | `menu.sd-play` | ENTER | `sd-play.files` | first time since power-on: message `Plays on 23/24 channel` | `1C 04 02 00 00 00 00 00` | documented; code |
| M79 | `menu.storage` | ENTER | `storage.ask` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M80 | `menu.daw-controller` | ENTER | `daw.modes` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M81 | `menu.system` | ENTER | `system.*` | opens on the item last used | `1C 04 02 00 00 00 00 00` | documented; code |
| M82 | `menu.*` | F1 | `home` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M83 | `menu.*` | MENU | `home` |  | `1C 04 01 00 00 00 00 00` | code |
| M84 | `song.list`, `click.*`, `mtr.*`, `midi`, `auto-monitor`, `input-output.*`, `mix-export.ask`, `mix-export.overwrite`, `sd-play.files`, `storage.ask`, `daw.modes`, `system.*` | F1 | `menu.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M85 | `click.*`, `click-setting`, `click-out`, `metronome`, `metronome-tempo`, `tempo`, `mtr.*`, `track-edit.*`, `track-clear.*`, `track-swap`, `normalize`, `auto-punch`, `pre-roll`, `midi`, `auto-monitor`, `input-output.*`, `input-phase`, `gain-boost`, `output-pad`, `mix-export.ask`, `mix-export.overwrite`, `storage.ask`, `daw.modes`, `daw.ask`, `system.*`, `information.*`, `manuals`, `song-name`, `song-name-edit`, `display`, `initialize`, `format.method`, `format.ask` | MENU | `menu.*` | straight there, whatever the depth | `1C 04 01 00 00 00 00 00` | code |
| M252 | `usb-audio` | MENU | `system.*` | one step back, as F1 | `1C 04 01 00 00 00 00 00` | code |
| M86 | `song.list`, `song-actions.*`, `song.information`, `song.clear-marks`, `song.delete`, `song.protect`, `song.unprotect` | MENU | `home` | the SONG pages go to Home, not to the menu | `1C 04 01 00 00 00 00 00` | code |
| M87 | `sd-play.files`, `sd-play.playing`, `import.files`, `import.bit-depth`, `import.target`, `storage.connected`, `daw.exit`, `message`, `mark-clear`, `recording` | MENU | same | **MENU does nothing here** | `1C 04 01 00 00 00 00 00` | code |
| M88 | `value-list.*` | ENTER | back | stores the highlighted value | `1C 04 02 00 00 00 00 00` | documented; code |
| M89 | `value-list.*` | F1 | back | leaves the old value, **but not for** METRONOME `SOUND` and `ACCENT`, CLICK OUT volume, INPUT GAIN BOOST and OUTPUT PAD: there the dial changes the value at once, and neither F1 nor MENU brings the old one back | `1C 04 1A 00 00 00 00 00` | documented; code |
| M90 | `value-list.menu` | MENU | `menu.*` |  | `1C 04 01 00 00 00 00 00` | code |
| M91 | `value-list.monitor` | MENU | `phones.*` | from `STEREO MONITOR` it goes back to that list | `1C 04 01 00 00 00 00 00` | code |
| M92 | `value-list.footsw` | MENU | `system.*` |  | `1C 04 01 00 00 00 00 00` | code |
| M93 | `auto-monitor` | ENTER | `menu.*` | stores the highlighted value | `1C 04 02 00 00 00 00 00` | documented; code |
| M94 | `song.list` | ENTER | `song-actions.load` | on a song | `1C 04 02 00 00 00 00 00` | documented; code |
| M95 | `song.list` | F2 | same | show dates | `1C 04 1B 00 00 00 00 00` | documented; code |
| M96 | `song.list` | F3 | same | show sizes | `1C 04 1C 00 00 00 00 00` | documented; code |
| M97 | `song.list` | F4 | `song.new` | fewer than 100 songs, card writable | `1C 04 1D 00 00 00 00 00` | documented; code |
| M98 | `song-actions.*` | F1 | `song.list` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M99 | `song-actions.load` | ENTER | `song.list` | loads the song (or saves the current one); the undo step is lost | `1C 04 02 00 00 00 00 00` | documented; code |
| M100 | `song-actions.information` | ENTER | `song.information` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M101 | `song-actions.clr-all-marks` | ENTER | `song.clear-marks` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M102 | `song-actions.delete` | ENTER | `song.delete` | not for the current song | `1C 04 02 00 00 00 00 00` | documented; code |
| M103 | `song-actions.protect` | ENTER | `song.protect` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M104 | `song-actions.unprotect` | ENTER | `song.unprotect` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M105 | `song-actions.rename` | ENTER | `song.rename` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M106 | `song.information`, `song.clear-marks`, `song.delete`, `song.protect`, `song.unprotect`, `song.rename` | F1 | `song.list` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M107 | `song.rename` | MENU | `song.list` | cancels | `1C 04 01 00 00 00 00 00` | code |
| M108 | `song.clear-marks` | F4 | `song.list` | clears all marks | `1C 04 1D 00 00 00 00 00` | documented; code |
| M109 | `song.delete` | F4 | `song.list` | deletes the song | `1C 04 1D 00 00 00 00 00` | documented; code |
| M110 | `song.protect`, `song.unprotect` | F4 | `song.list` | does it | `1C 04 1D 00 00 00 00 00` | documented; code |
| M111 | `song.rename` | F4 | `song.list` | stores the name | `1C 04 1D 00 00 00 00 00` | documented; code |
| M112 | `song.new` | F1 | `song.list` | the current song is loaded again | `1C 04 1A 00 00 00 00 00` | documented; code |
| M113 | `home-new` | F1 | `home` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M114 | `home-new` | MENU | `home` |  | `1C 04 01 00 00 00 00 00` | code |
| M115 | `home-new` | F2 | `home-new-name` |  | `1C 04 1B 00 00 00 00 00` | documented; code |
| M116 | `home-new` | F4 | `home` | creates and loads the song | `1C 04 1D 00 00 00 00 00` | code |
| M117 | `home-new-name` | F1 | `home-new` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M118 | `home-new-name` | MENU | `home-new` |  | `1C 04 01 00 00 00 00 00` | code |
| M119 | `home-new-name` | F4 | `home-new` | stores the name | `1C 04 1D 00 00 00 00 00` | documented; code |
| M120 | `song.new` | MENU | `song.list` | the same as F1 | `1C 04 01 00 00 00 00 00` | code |
| M121 | `song.new` | F2 | `song.new-name` |  | `1C 04 1B 00 00 00 00 00` | documented; code |
| M122 | `song.new` | F4 | `song.list` | creates and loads the song | `1C 04 1D 00 00 00 00 00` | documented; code |
| M123 | `song.new-name` | F1 | `song.new` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M124 | `song.new-name` | MENU | `song.new` |  | `1C 04 01 00 00 00 00 00` | code |
| M125 | `song.new-name` | F4 | `song.new` | stores the name | `1C 04 1D 00 00 00 00 00` | documented; code |
| M126 | `song.new-name`, `home-new-name`, `song.rename`, `word-edit` | ENTER | same | next character | `1C 04 02 00 00 00 00 00` | documented; code |
| M127 | `song.new-name`, `home-new-name`, `song.rename`, `word-edit`, `date-time` | F2 | same | cursor left | `1C 04 1B 00 00 00 00 00` | documented; code |
| M128 | `song.new-name`, `home-new-name`, `song.rename`, `word-edit`, `date-time` | F3 | same | cursor right | `1C 04 1C 00 00 00 00 00` | documented; code |
| M129 | `click.setting` | ENTER | `click-setting` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M130 | `click.metronome` | ENTER | `metronome` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M131 | `click.count-in` | ENTER | `value-list.menu` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M132 | `click-setting`, `metronome`, `metronome-tempo` | F1 | `click.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M133 | `click-setting` | ENTER | `click-out` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M134 | `click-out` | F1 | `click-setting` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M135 | `click-out` | ENTER | `value-list.menu` | `MODE` opens only when stopped; nothing opens when the song or card is protected | `1C 04 02 00 00 00 00 00` | documented; code |
| M136 | `metronome` | JOG right | `metronome-tempo` | the second item; the list opens on the first | `1C 04 0C 00 00 00 00 00` | documented; code |
| M137 | `metronome-tempo` | ENTER | `tempo` | only when stopped | `1C 04 02 00 00 00 00 00` | documented; code |
| M138 | `metronome` | ENTER | `value-list.menu` | cursor on any other item; `SIGNATURE` only when stopped | `1C 04 02 00 00 00 00 00` | documented; code |
| M139 | `tempo` | F1 | `metronome` | the new tempo stays | `1C 04 1A 00 00 00 00 00` | documented; code |
| M140 | `tempo` | ENTER | `metronome` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M141 | `tempo` | F4 | same | click on or off | `1C 04 1D 00 00 00 00 00` | documented; code |
| M142 | `mtr.track-edit` | ENTER | `track-edit.*` | a song is loaded and neither it nor the card is protected; otherwise a message | `1C 04 02 00 00 00 00 00` | documented; code |
| M143 | `mtr.auto-punch` | ENTER | `auto-punch` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M144 | `mtr.pre-roll` | ENTER | `pre-roll` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M145 | `track-edit.*` | F1 | `mtr.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M146 | `auto-punch`, `pre-roll` | F1 | `mtr.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M147 | `pre-roll` | ENTER | `mtr.*` |  | `1C 04 02 00 00 00 00 00` | code |
| M148 | `auto-punch` | ENTER | same | sets the point marked `*` to the present position | `1C 04 02 00 00 00 00 00` | documented; code |
| M149 | `auto-punch` | F2 | same | clears that point | `1C 04 1B 00 00 00 00 00` | documented; code |
| M150 | `auto-punch` | F3 | same | picks IN or OUT | `1C 04 1C 00 00 00 00 00` | documented; code |
| M151 | `auto-punch` | F4 | same | auto punch on or off | `1C 04 1D 00 00 00 00 00` | documented; code |
| M152 | `auto-punch` | PLAY | same | plays or pauses | `1C 04 06 00 00 00 00 00` | documented; code |
| M153 | `track-edit.track-clear` | ENTER | `track-clear.pick` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M154 | `track-edit.import` | ENTER | `import.files` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M155 | `track-edit.track-swap` | ENTER | `track-swap` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M156 | `track-edit.normalize` | ENTER | `normalize` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M157 | `track-clear.pick`, `import.files`, `track-swap`, `normalize` | F1 | `track-edit.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M158 | `track-clear.pick` | ENTER | `track-clear.ask` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M159 | `track-clear.pick` | F2 | `track-clear.ask-all` |  | `1C 04 1B 00 00 00 00 00` | documented; code |
| M160 | `track-clear.ask`, `track-clear.ask-all` | F1 | `track-clear.pick` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M161 | `track-clear.ask` | F4 | `track-clear.pick` | **clears** the track, or the pair | `1C 04 1D 00 00 00 00 00` | documented; code |
| M162 | `track-clear.ask-all` | F4 | `track-clear.pick` | clears all 24 | `1C 04 1D 00 00 00 00 00` | documented; code |
| M163 | `import.files` | ENTER | same | on a folder: opens it | `1C 04 02 00 00 00 00 00` | documented; code |
| M164 | `import.files` | F2 | same | up one folder | `1C 04 1B 00 00 00 00 00` | documented; code |
| M165 | `import.files` | ENTER | `import.target` | on a file with the song's bit depth | `1C 04 02 00 00 00 00 00` | code |
| M166 | `import.files` | F4 | `import.target` | same bit depth as the song | `1C 04 1D 00 00 00 00 00` | documented; code |
| M167 | `import.files` | F4 | `import.bit-depth` | another bit depth | `1C 04 1D 00 00 00 00 00` | documented; code |
| M168 | `import.bit-depth` | F4 | `import.target` |  | `1C 04 1D 00 00 00 00 00` | documented; code |
| M169 | `import.bit-depth` | F1 | `import.files` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M170 | `import.target` | F1 | `import.files` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M171 | `import.target` | F4 | `import.files` | imports; `STOP` on F1 meanwhile, and what was copied stays | `1C 04 1D 00 00 00 00 00` | documented; code |
| M172 | `track-swap`, `normalize` | ENTER | same | other field | `1C 04 02 00 00 00 00 00` | documented; code |
| M173 | `track-swap` | F4 | same | swaps the tracks | `1C 04 1D 00 00 00 00 00` | documented; code |
| M174 | `normalize` | F4 | same | normalises; `STOP` on F1 meanwhile | `1C 04 1D 00 00 00 00 00` | documented; code |
| M175 | `midi`, `input-phase`, `gain-boost`, `output-pad`, `usb-audio` | ENTER | `value-list.menu` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M176 | `stereo-monitor`, `phones.mix-mode`, `phones.mix-level-pad` | ENTER | `value-list.monitor` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M177 | `footsw.settings` | ENTER | `value-list.footsw` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M178 | `song-name` | ENTER | `value-list.menu` | cursor on `TYPE` | `1C 04 02 00 00 00 00 00` | documented; code |
| M179 | `phones.*` | F1 | back | closes PHONES/MONITOR: to where it was opened | `1C 04 1A 00 00 00 00 00` | documented; code |
| M180 | `phones.*` | MENU | back | the same as F1 | `1C 04 01 00 00 00 00 00` | code |
| M181 | `phones.stereo-monitor` | ENTER | `stereo-monitor` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M182 | `phones.solo-monitor` | ENTER | `solo-monitor` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M183 | `stereo-monitor` | F1 | `phones.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M184 | `stereo-monitor` | MENU | `phones.*` |  | `1C 04 01 00 00 00 00 00` | code |
| M185 | `solo-monitor` | F1 | back |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M186 | `solo-monitor` | MENU | back | the same as F1 | `1C 04 01 00 00 00 00 00` | code |
| M187 | `solo-monitor` | REC n | same | adds or removes track n | none | documented; code |
| M188 | `input-output.input-phase` | ENTER | `input-phase` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M189 | `input-output.gain-boost` | ENTER | `gain-boost` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M190 | `input-output.output-pad` | ENTER | `output-pad` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M191 | `input-phase`, `gain-boost`, `output-pad` | F1 | `input-output.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M192 | `mix-export.ask` | F4 | `mix-export.working` | the file is new | `1C 04 1D 00 00 00 00 00` | documented; code |
| M193 | `mix-export.ask` | F4 | `mix-export.overwrite` | the file exists | `1C 04 1D 00 00 00 00 00` | documented; code |
| M194 | `mix-export.overwrite` | F3 | `mix-export.working` | deletes the old file | `1C 04 1C 00 00 00 00 00` | documented; code |
| M195 | `mix-export.working` | F1 | `mix-export.ask` | a part file stays | `1C 04 1A 00 00 00 00 00` | documented; code (the next screen) |
| M196 | `sd-play.files` | ENTER | same | on a folder: opens it | `1C 04 02 00 00 00 00 00` | documented; code |
| M197 | `sd-play.files` | F2 | same | up one folder | `1C 04 1B 00 00 00 00 00` | documented; code |
| M198 | `sd-play.files` | F4 | `sd-play.playing` | on a file | `1C 04 1D 00 00 00 00 00` | documented; code |
| M199 | `sd-play.files` | PLAY | `sd-play.playing` | on a file | `1C 04 06 00 00 00 00 00` | documented; code |
| M200 | `sd-play.files` | ENTER | `sd-play.playing` | on a file | `1C 04 02 00 00 00 00 00` | code |
| M201 | `sd-play.playing` | F1 | `sd-play.files` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M202 | `sd-play.playing` | F2 | same | repeat: off, file, folder | `1C 04 1B 00 00 00 00 00` | documented; code |
| M203 | `sd-play.playing` | F3 | same | start of file, then the previous file | `1C 04 1C 00 00 00 00 00` | documented; code |
| M204 | `sd-play.playing` | F4 | same | next file | `1C 04 1D 00 00 00 00 00` | documented; code |
| M205 | `storage.ask` | F4 | `storage.connected` | the card is handed to the computer | `1C 04 1D 00 00 00 00 00` | documented; code |
| M206 | `storage.connected` | F1 | `home` | unmount it on the computer first | `1C 04 1A 00 00 00 00 00` | code; documented (two pages of the manual name different screens) |
| M207 | `daw.modes` | ENTER | `daw.ask` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M208 | `daw.ask` | F1 | `daw.modes` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M209 | `daw.ask` | F4 | `daw.marker` | if that page was shown last; the first time after power-on a message lies over it until ENTER; acts when F4 is let go | none: the key press alone isn't enough, see "Remote navigation" | documented; code (the release) |
| M210 | `daw.ask` | F4 | `daw.track` | if that page was shown last | none: the key press alone isn't enough, see "Remote navigation" | documented; code (the release) |
| M211 | `daw.marker` | MENU | `daw.track` |  | `1C 04 01 00 00 00 00 00` | documented; code |
| M212 | `daw.track` | MENU | `daw.marker` |  | `1C 04 01 00 00 00 00 00` | documented; code |
| M213 | `daw.marker`, `daw.track` | F1 | `daw.exit` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M214 | `daw.exit` | F1 | `daw.marker` | back to the page it came from | `1C 04 1A 00 00 00 00 00` | documented; code |
| M215 | `daw.exit` | F1 | `daw.track` | the same | `1C 04 1A 00 00 00 00 00` | documented; code |
| M216 | `daw.exit` | F4 | `daw.modes` | ends DAW control mode | `1C 04 1D 00 00 00 00 00` | documented; code |
| M217 | `daw.marker` | F2 | same | sets a marker in the DAW | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M218 | `daw.track` | F2 | same | the DAW's repeat | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M219 | `daw.marker` | F3 | same | previous marker | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M220 | `daw.marker` | F4 | same | next marker | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M221 | `daw.track` | F3 | same | previous track | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M222 | `daw.track` | F4 | same | next track | none: by the code a remote press stays in the unit and isn't sent to the DAW | documented; code |
| M223 | `system.information` | ENTER | `information.card` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M224 | `system.manuals` | ENTER | `manuals` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M225 | `system.date-time` | ENTER | `date-time` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M226 | `system.song-name` | ENTER | `song-name` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M227 | `system.display` | ENTER | `display` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M228 | `system.footsw` | ENTER | `footsw.pick` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M229 | `system.usb-audio` | ENTER | `usb-audio` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M230 | `system.initialize` | ENTER | `initialize` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M231 | `system.media-format` | ENTER | `format.method` | a card is in and not protected | `1C 04 02 00 00 00 00 00` | documented; code |
| M232 | `information.*`, `manuals`, `date-time`, `song-name`, `song-name-edit`, `display`, `footsw.pick`, `usb-audio`, `initialize`, `format.method` | F1 | `system.*` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M233 | `date-time`, `footsw.pick`, `footsw.settings` | MENU | `system.*` |  | `1C 04 01 00 00 00 00 00` | code |
| M234 | `system.*`, `song-name`, `song-name-edit`, `information.*`, `format.method` | ◀◀ | back | acts as F1 does, with the button only | none | code |
| M235 | `date-time` | ENTER | same | next field | `1C 04 02 00 00 00 00 00` | documented; code |
| M236 | `date-time` | F4 | `system.*` | sets the clock | `1C 04 1D 00 00 00 00 00` | documented; code |
| M237 | `song-name` | JOG right | `song-name-edit` | when the type is WORD | `1C 04 0C 00 00 00 00 00` | documented; code |
| M238 | `song-name-edit` | ENTER | `word-edit` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M239 | `word-edit` | F1 | `song-name` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M240 | `word-edit` | MENU | `song-name` |  | `1C 04 01 00 00 00 00 00` | code |
| M241 | `word-edit` | F4 | `song-name` | stores the word | `1C 04 1D 00 00 00 00 00` | documented; code |
| M242 | `display` | ENTER | same | other field | `1C 04 02 00 00 00 00 00` | documented; code |
| M243 | `footsw.pick` | ENTER | `footsw.settings` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M244 | `footsw.settings` | F1 | `footsw.pick` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M245 | `initialize` | F4 | `system.*` | resets every setting but the clock | `1C 04 1D 00 00 00 00 00` | documented; code |
| M246 | `format.method` | ENTER | `format.ask` |  | `1C 04 02 00 00 00 00 00` | documented; code |
| M247 | `format.ask` | F1 | `format.method` |  | `1C 04 1A 00 00 00 00 00` | documented; code |
| M248 | `format.ask` | F4 | `system.*` | **formats the card** | `1C 04 1D 00 00 00 00 00` | documented; code |
| M249 | `test.main` | MENU | `test.menu` |  | none | code |
| M250 | `test.menu` | MENU | `test.main` |  | none | code |
| M251 | `test.menu` | ENTER | `test.running` | runs the marked test | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Start a new song | `song.new` | JOG the format, F4. From Home, SHIFT+F1 opens the same page | documented; code |
| T2 | Load another song | `song-actions.load` | pick the song in the list first; ENTER on `LOAD`. Undo is lost | documented; code |
| T3 | Save marks set while playing | `song-actions.load` | on the current song the first item reads `SAVE`: ENTER. Marks set while recording are saved anyway | documented |
| T4 | Arm or disarm all tracks | `home` | SHIFT+F2 | documented; code |
| T5 | Undo the last recording, track clear or normalise | `undo` | F4; one step only | documented; code |
| T6 | Set the tempo | `tempo` | JOG or tap CLICK, then F1 | documented; code |
| T7 | Click during recording only | `click-out` | ENTER on `MODE`, choose `REC`, ENTER | documented; code |
| T8 | Show bars and beats on Home | `metronome` | ENTER on `BAR DISP`, `ON`, ENTER | documented |
| T9 | Send MIDI clock or timecode | `midi` | ENTER on the item, `ON`, ENTER. Both are off from the factory | documented |
| T10 | Punch in and out automatically | `auto-punch` | PLAY, ENTER at each point (F3 picks IN or OUT; 1 s apart at least), F4 on, F1 | documented; code |
| T11 | Put a WAV file on a track | `import.files` | pick the file, F4; pick the empty track, F4 | documented; code |
| T12 | Make a stereo file of tracks 23 and 24 | `mix-export.ask` | F4; the file goes to the card's `MUSIC` folder | documented; code |
| T13 | Copy songs to a computer | `storage.ask` | F4; afterwards unmount, then F1 | documented; code |
| T14 | Switch DAW control mode on | `daw.modes` | pick the DAW, ENTER, F4 | documented; code |
| T15 | Switch DAW control mode off | `daw.exit` | F4. The mode survives a power cycle | documented; code |
| T16 | See the firmware version | `information.system` | F1 twice to the MENU list | documented; code |
| T17 | Clear a message that blocks the keys | `message` | ENTER | documented; code; measured 15 Dec 2026 |

## Take care

States and moves named here are refused by `menumap.py route` unless it is told otherwise.

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | `card-dialog.format`, M13 | **a plain ENTER formats the card.** The box appears at power-on or when a card can't be read; its wording differs between the manual and the code. Take the card out instead. No key says no | documented; code |
| H2 | M12 | ENTER here makes a new system file on the card; the code has the same box for a system file it finds invalid | documented; code |
| H3 | `format.ask`, M248 | F4 erases everything on the card. F1 while `ERASE` runs doesn't rescue it: the unit does a quick format instead, and the way home below starts with F1 | documented; code |
| H4 | `initialize`, M245 | F4 puts every setting back to the factory's, without undo | documented; code |
| H5 | M109, M108, M194 | a deleted song, cleared marks and an overwritten export can't be brought back. The overwrite `YES` is on F3, not F4 | documented; code |
| H6 | M162 | clears all 24 tracks; only the last clear can be undone, and not after loading or saving a song or switching off | documented |
| H7 | `test.running`, M251 | the ROM test writes the EEPROM and the CARD test can write the card | code |
| H8 | `firmware-update`, `firmware-downgrade`, M9, M10 | replace the firmware from a file on the card | code; documented for the Model 24 |
| H9 | `boot-mode`, M11 | what these power-on combinations do is not known | code |
| H10 | the factory test mode as a whole | no button leads out of it: switch the unit off. Looking at its two main pages is harmless | code (no way out found); measured 15 Dec 2026 (entry) |
| H11 | the DATE/TIME page at power-on, on **V1.00** | leaving it with F1 (`EXIT`) without setting the date **can lock all the keys**, until the power is switched off. Set the date and press F4. Fixed in V1.01 | documented (release notes) |
| H12 | the SHIFT light | if it is on without your doing, F1 on Home opens the NEW page instead of the Meter; press SHIFT to clear it | code; measured 15 Dec 2026 (the latch) |
| H13 | switching off in the middle of recording, playing or writing | recordings can be lost | documented |
| H14 | the USB control channel as a whole | it has frozen a unit completely, and a MIDI Start went out just before: see below | measured 14 Dec 2026 |
| H15 | One press without a question | clears a mark (M46), a punch point (M149), a track or a pair of tracks (M161); swaps tracks (M173); normalises (M174); loads a song, which loses the undo step (M99). The route finder doesn't refuse these, since you are on their page by then | documented; code |
| H16 | Leaving METRONOME or CLICK OUT after a change, and AUTO PUNCH always | the unit saves the song's settings to the card, and keys pressed meanwhile are lost | code |

## Remote navigation

**A script can press MENU, ENTER, F1–F4, the dial, PLAY, STOP, REC, ◀◀ and ▶▶, but it can't read the screen.**
One message is one press; the unit needs no "key up" (V1.01 ignores `1D`; the runs on V1.00 sent `1D 04` and the same
code 80 ms later) [code; measured 15 Dec 2026]. SHIFT, the 24 track REC buttons and CLICK have no code, so whatever
needs them is out of reach [code].

### Before sending anything

- **This channel can freeze the unit.** On 14 Dec 2026, after about 250 context probes and 150 sweep messages, the unit
  hung completely: no USB answer, frozen display. A power cycle restored it, and nothing was damaged. A MIDI Start left
  its MIDI OUT a few seconds before, so **it can start everything clocked from it**. An immediate reply proves nothing:
  the freeze came a minute or two after the last good answer [measured].
- Use it only with someone at the unit who can power it off, and with everything it could start switched off. The reads
  `18`, `31`, `3B` and `71` are the known-safe set [measured 14 Dec 2026].
- **Never send ids `21` to `28` or `A2`.** `21`, `25` and `26` are firmware-update steps and `22` and `27` belong to the
  update; `23`, `24`, `28` and `A2` are logged and ignored by V1.01 [code], which is no promise for another version.
  **Nor `29`**, which reboots the unit, **nor `3A`**, which overwrites the serial number in flash [code].

### Back to Home from anywhere

No single key does it, and short sequences such as MENU, F1, MENU end in different places. This one,

    F1, F1, MENU, F1, F1, F1, MENU

**ends on Home from every page of this map** except those in the table below. It was worked out by following both keys
through every page handler of V1.01, and checked a second time from about 90 starting points [code]. **It has not been tried on a unit.** None
of its presses confirms a question, records, erases or formats: F1 is always "no" or "back". **Never send it to a V1.00 unit that has
just been switched on**: if it is showing DATE/TIME, the first F1 can lock the keys (H11). Its side effects: the Meter shows
another source; changes already made on a page such as TEMPO or AUTO PUNCH stay; F1 stops an import, export or normalise
that is running, and turns a running `ERASE` format into a quick one; leaving NEW loads the current song again, which by the manual's rule for loading loses the undo step
(inferred).

1. Send STOP twice if the recorder may be running: the menus are refused while recording, and one STOP only pauses. When
   it is already stopped, STOP moves the position to the start.
2. Send the seven presses, slowly. Some pages finish a job on the card before they change, and how long that takes was
   not measured; a second between presses is a guess.
3. If a message may be up, wait for it to go, or have someone look. **ENTER clears a message, but without one it acts
   on the page**: it can set a punch point, load a song, store a value, start a file or, on the card boxes, format the
   card. So send the seven presses first; only if you are then sure that just a message is in the way, send ENTER
   once and all seven again. From Home, an ENTER only opens the position editor, which the sequence leaves.

| ID | Where it fails | Why | What to do | Tag |
|---|---|---|---|---|
| N1 | a message is up | every key but ENTER is swallowed | step 3 | code; measured 15 Dec 2026 (the swallowing) |
| N2 | SHIFT is latched | F1 on Home means `NEW`, and no message clears SHIFT | a hand on SHIFT. Away from the start, ◀◀ then moves in small steps instead of to the mark or the start, which the MIDI song position shows | code; measured 15 Dec 2026 (the latch, the small steps) |
| N3 | DAW control mode | MENU swaps pages, F1 asks and takes back | F1, F4 from either page; then the sequence. The first time after power-on a message lies over the page: ENTER first. In the exit question already: F4 | code |
| N4 | the boxes about the card at power-on | only ENTER acts, and it can format the card or write to it | **never send ENTER to a unit whose card state is unknown**; look at it | documented; code |
| N5 | factory test, firmware update, a file job running | another part of the firmware has the keys | wait, or switch off | code; inferred |
| N10 | the DATE/TIME page at power-on, V1.00 | F1 can lock the keys (H11) | set the date by hand | documented |
| N11 | the language page at the first power-on | only ENTER and the dial act | choose the language by hand | code |

The short form STOP, MENU, F1 is no substitute: it ends on Home from Home and from many menu pages, but on the Meter
when it starts on the Meter, the MENU list or a SONG page, and on a list or elsewhere from USB AUDIO, DATE/TIME,
FOOTSW, NEW, RENAME, the name editors, SD PLAY and the import pages [code].

### From Home to a page

MENU opens the list on the item last used, so first send the dial left 11 times: that is `SONG` whatever it was before.
Then the dial right to the item, and ENTER. SYSTEM is the other end: right 11 times. The same holds for each sublist,
with the counts in the paths above. Whether one dial message moves one step is the weak point: **V1.01 says `0C` is one
step right and `0B` one step left; on a V1.00 unit only the pair `0C`, `0D` was seen to move it** [code; measured
15 Dec 2026]. Settle that first, on Home, where each step shows as a MIDI song position.

### Knowing where you are

Only by side effects:

| ID | Sign | What it tells you | Tag |
|---|---|---|---|
| N6 | song position on MIDI OUT after a dial step (MIDI clock on, a song loaded, stopped) | the dial moves the position on Home, and in AUTO PUNCH; in lists it doesn't. Read it a second or two after the step | code; measured 15 Dec 2026 (Home) |
| N7 | `3B` (arm and record state): `00` not armed, `02` armed, `01` recording | whether a REC press took, not the page | measured 14 Dec 2026 |
| N8 | Start, Continue and Stop on MIDI OUT | the transport | measured 15 Dec 2026 |
| N9 | the USB drive appearing or going | storage mode on or off | inferred |

### What can be entered but not left, or not entered

- **DAW control mode can probably not be switched on remotely.** Its last question starts the mode when F4 is **let
  go**, and the remote key press never produces a release [code; not tried]. Switching it off works on the press.
- **A recording can be started remotely but not armed**: arming needs the track's REC button or SHIFT+F2 [code].
- The factory test and the update need buttons held at power-on [code].

### Traps for a script

States and conditions that a script can't leave by itself. Never enter one with nobody at the unit.

| ID | Trap | Why | Can a script get in | Way out | Tag |
|---|---|---|---|---|---|
| X1 | `setup.date-time` | on V1.00, F1 without setting the date can lock every key (H11) | it is there at power-on when the clock has lost its time | power off and on, then set the date by hand | documented (the lock-up) |
| X2 | The unit frozen | too many probe messages can hang it, and nothing answers | **yes**, a minute or two after the last good answer | power cycle | measured 14 Dec 2026 |
| X3 | SHIFT latched | no message presses or clears SHIFT | no | a hand on SHIFT | code; measured 15 Dec 2026 (the latch) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the seven-press way home work on a unit, on V1.00 and on V1.01 (not from the power-on pages)? And how fast may the presses follow each other? |
| Q2 | Dial codes `0B` and `0C` on their own (see "From Home to a page") |
| Q3 | Does a remote F4 really fail to start DAW control mode? |
| Q4 | Everything tagged `documented` or `code` alone has not been seen on a unit: only Home, the Meter, a message, the MENU list and `TEST MODE` have |
| Q5 | Menu pages while playing: the code opens them, the manual says to stop first. What each does during playback was not tried |
| Q6 | Whether the phones mix and stereo lists also change at once, as those in M89 do |
| Q7 | The firmware has more pages without a way to them being found: `KEY FUNCTION` (another job for F4 on Home), `USB OUTPUT DELAY`, `LANGUAGE` from the menu, a second `MEDIA FORMAT`, and `VAMP`, a loop feature. The SYSTEM list stops before them |
| Q8 | The information pages can grow extra pages with a `XRI DELETE` function when a file carries such notes; this looks left over from a portable recorder and was not seen |
| Q9 | A button event opens the METRONOME page straight from Home or the Meter, with `HOME` on F1. Which button makes it is not known |
| Q10 | The test pages and, on V1.00, what PLAY+MENU and REC 13 at power-on do (see [boot-and-firmware.md](boot-and-firmware.md)) |


# Studio Bridge: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | TASCAM, *Studio Bridge Quick Start Guide / Owner's Manual* | D01441320A | tascam.com (Studio Bridge downloads) | MIDI chart and functions, USB, specifications, update procedure |
| W2 | TASCAM, *Model Series Multitrack Recorder DAW Control Mode Manual* | MA-3932A | [tascam.jp](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/studio_bridge_daw_control_om_e_va2.pdf) | DAW control mode and its MIDI chart |
| W3 | TASCAM, DAW control correspondence table | | [tascam.jp](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/e_studio_bridge_daw_control_correspondence_table.pdf) | which control works in which DAW |
| W4 | Linux kernel, `sound/usb/mixer_us16x08.c` / `.h` (TASCAM US-16x08 mixer driver, 2017) | mainline | [the kernel source on GitHub](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) | the family's control channel, independently |

## Firmware builds read

No firmware is in this repo.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | Studio Bridge V1.01 (update zip) | `studio_bridge_fw_v101.zip` | 1,482,464 | `a5edb7e576f9732690ce6d3f5dc2050815f5e253f5ba1fed5d5506f1399d9a81` | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/studio_bridge_fw_v101.zip) |
| R2 | its image | `StudioBrg_0018.101` | 2,525,216 | `ee320b2bcd888625fbdf69f0443860a409569048476b4cc968a8577e40e25b18` | inside R1 |
| R3 | Model 24 V1.70 (compared) | `model_24_fw_v170.zip` | 1,538,106 | `f17e1182ae1006c61c33ad1290aa76f83a28b1e38d1de7f6c50a915e5f9a9b61` | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/model_24/model_24_fw_v170.zip) |

Host software read (never installed or run):

| ID | Software | Where from | Used for |
|---|---|---|---|
| R4 | TASCAM ModelMixer Settings Panel V2.20 (Mac) | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/model_12/tascam_model_mixer_settings_panel_v220_mac.zip) | the `usctl` library: the control channel and its commands |
| R5 | TASCAM Update Manager V1.00 (Mac) | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/tascam_update_manager/tascam_update_manager_installer_v100_mac.zip) | the SysEx wrapping, date/time and update commands |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | Ghidra, with a Blackfin processor module | disassembling the de-substituted image (the application, L1 code and the service modes) and decompiling the `usctl` functions in R4 and R5 |
| T2 | Blackfin binutils (`bfin-elf` objdump) | reading the case bodies the decompiler gave up on |
| T3 | Our own Python over Linux `USBDEVFS_CONTROL` | every "measured" control-channel row |
| T4 | Our own Python | entropy, block comparison with R3, undoing the byte substitution, walking the LDR block chain |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Linux US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) (W4) | the same control channel for the US-16x08 |
| Y2 | [guysherman/tascam-util](https://github.com/guysherman/tascam-util) | the US-4x4: a **different** scheme (plain vendor requests), nothing transfers |
| Y3 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) | a prebuilt Ghidra Blackfin processor module (used for T1) |
