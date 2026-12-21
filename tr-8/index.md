# Roland TR-8 (AIRA Rhythm Performer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (2014) |
| I2 | Model(s) covered | the TR-8 (not the later TR-8S): modelled TR-808/909 drum voices (plus 606/707/727 with the 7X7-TR8 expansion), a 16-step sequencer, two assignable outs, USB audio and MIDI |
| I3 | Firmware studied | **system program v1.61** (`TR8_UPD.BIN`, application built 26 Sep 2018). The update file is a raw 4 MiB flash image carrying four modules; the main application runs at `0x60000000`, and addresses in this folder are for that build |
| I4 | Units examined | **one, for one fact** (which kit a Program Change selects, 12 Dec 2026). Everything else is an off-line read of the v1.61 image and of maker documents. Findings tagged *reported* were established on real units by the prior-art projects below (chiefly [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| I5 | Findings as of | 17 Dec 2026 |

## This device is already well documented elsewhere

Unusually, the TR-8's firmware has been reverse-engineered in depth by two public projects:
**[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)** (the v1.61 application — container, boot, memory
map, sequencer, controls, display, and a feature patcher) and **[enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng)** (the Roland
ESC/"BMC" DSP used as the TR-8's audio processor, in the SYSTEM-1/8). This folder does not duplicate them: it is an
**independent read of the v1.61 image focused on the MIDI/SysEx surface** — the part the maker's MIDI chart denies
entirely — and on the panel's states and power-on modes. Where a fact rests on their work it is
tagged *reported* and linked.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the maker's chart (notes, CCs, program change, clock) restated; the chart's claim of **no SysEx** is false | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | a SysEx receive path the chart denies: an **Identity Reply**, a stubbed Roland DT1/RQ1 with one live address range, and an undocumented `00 20 7F` control handler; read from the image, untested here | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | two Roland ESC2 processors, SDRAM and SPI flash; summary only (the memory map is covered fully by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the four-module update container, LZSS, byte-sum, no signature; USB-mass-storage update; a factory test mode in the image | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | kit/pattern backup over USB mass storage; on-chip layout not decoded here | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete for the panel and the power-on modes, from the manual, the update notes and the code; no remote navigation | [menu-map.md](menu-map.md) |

## Main findings

1. **The MIDI chart's "SysEx: not supported" is wrong.** The v1.61 firmware has a full SysEx receive path: a
   dispatcher tries three handlers in turn [code].
2. **The TR-8 answers a Universal Identity Request.** `F0 7E 7F 06 01 F7` → `F0 7E 10 06 02 41 7D 02 00 00 00 03
   01 00 F7` (Roland `41`, family `7D 02`, model `00 00`, version `00 03 01 00`); the reply is built from a fixed
   template in the image [code; confirmed on a unit by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), *reported*].
3. **A Roland DT1/RQ1 address protocol exists but is nearly empty** — `F0 41 10 00 00 7D …` (model id `00 00 7D`), commands
   `0x11` (RQ1) / `0x12` (DT1). Its parameter table holds only dummy entries. Messages to addresses `70 xx xx xx` go to a
   handler tied to the individual unit, not a general memory write; don't send to it [code].
4. **An undocumented `F0 00 20 7F cc … F7` handler**: `cc` `00` turns sync on and sends Start or Stop, `01` sets a second
   flag, `02` turns sync off. Not tried on a unit [code].
5. **A factory test mode**, not described by Roland: hold steps [14] + [16] at power-on. Nine pages; **the ninth is a factory
   reset that doesn't ask**. See [menu-map.md](menu-map.md) [code].
6. **Two Roland ESC2 processors**: a main application (ARMv7-M / Cortex-M3 class) and a second processor (the audio
   DSP, module strings `BSSESC2`), with SDRAM and a 4 MB SPI flash [reported: [2015 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html)].

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).


# Roland TR-8: documented MIDI implementation

What Roland documents for the TR-8, restated in our own words. The device's real behaviour that the documents get
wrong or omit is in the last section and in [midi-undocumented.md](midi-undocumented.md).

## Sources

Roland's TR-8 MIDI Implementation Chart (v1.11, 2014), the owner's manual (2014), and the firmware update notes
covering v1.10–1.60 (details in [sources.md](sources.md)). Facts are paraphrased, not quoted.

## Conventions

- One MIDI channel for transmit and receive, set in the power-on setup (OFF, 1–16, or OMNI; OMNI transmits on 10).
- Ports: 5-pin DIN IN and OUT, and USB (MIDI + audio; a Roland driver is required for USB audio). If clock arrives
  on both DIN and USB, USB wins.
- Note names follow the loaded kit; the note numbers below are for a unit with the 7X7-TR8 expansion.

## Messages

### Notes

| ID | Instrument | Note | Tag |
|---|---|---|---|
| N1 | Bass drum | 36 (BD2 = 35) | documented |
| N2 | Snare | 38 (SD2 = 40) | documented |
| N3 | Low / mid / high tom | 43 / 47 / 50 | documented |
| N4 | Rim shot (cowbell 56) | 37 | documented |
| N5 | Hand clap (tambourine 54) | 39 | documented |
| N6 | Closed / open hat | 42 / 46 | documented |
| N7 | Crash / ride | 49 / 51 | documented |

Note On is `9n`; Note Off is sent as `9n` with velocity 0. From v1.10 the firmware also maps the four effect
switches and their mutes to low notes: C0, D0, E0, F0 switch the accent, reverb, delay and ext-in steps on and off, and G0,
A0, B0, C1 mute them. The update notes give note names only, not numbers [documented].

### Control Change (sent and received unless noted)

| ID | CC | Function | Tag |
|---|---|---|---|
| CC1 | 9 | shuffle | documented |
| CC2 | 12 / 13 | ext-in level / ext-in side-chain | documented |
| CC3 | 16 / 17 / 18 | delay level / time / feedback | documented |
| CC4 | 89 / 90 / 91 | reverb time / gate / level | documented |
| CC5 | 20–24 | BD tune / attack / comp / decay / level | documented |
| CC6 | 25–29 | SD tune / snappy / comp / decay / level | documented |
| CC7 | 46–57 | LT, MT, HT, RS tune/decay/level (three each) | documented |
| CC8 | 58–63 | HC, CH tune/decay/level | documented |
| CC9 | 80–88 | OH, CC, RC tune/decay/level | documented |
| CC10 | 71 | accent | documented |
| CC11 | 68 / 69 / 70 | scatter type / depth / on-off (**received only**) | documented |

### Program Change, clock and transport

| ID | Message | Behaviour | Tag |
|---|---|---|---|
| P1 | Program Change | received (not sent); values 0–15 select kits 1–16. The kit being left is stored first | documented; code; measured (12 Dec 2026, one unit) |
| P2 | Clock `F8` | sent; received for tempo (clock source AUTO follows DIN or USB) | documented |
| P3 | Start `FA` / Stop `FC` | sent and received; from v1.10 a setup option can ignore received Start/Stop | documented |
| P4 | Continue `FB` | received, handled like Start (playback restarts, not resumes) | documented |
| P5 | Song Position Pointer | **not** sent or received | documented |
| P6 | Active Sensing | sent and received | documented |

## Where the unit differs from the documents

| ID | Item | Reality | Tag |
|---|---|---|---|
| X1 | SysEx | the chart marks SysEx **not sent, not received**. The firmware has a full SysEx receive path, answers an Identity Request, and accepts undocumented control SysEx — see [midi-undocumented.md](midi-undocumented.md) | code |
| X2 | MIDI echo | Roland documents MIDI IN being passed on to MIDI OUT (a setup option, on from the factory). Not stated: it passes every channel, and SysEx | documented; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| X3 | Program Change → kit | the chart prints the range as 1–15; 0–15 works, and 0 is kit 1 | measured (12 Dec 2026, one unit) |


# Roland TR-8: undocumented MIDI

The TR-8's MIDI implementation chart marks SysEx **not transmitted and not received**. The v1.61 firmware has SysEx
paths all the same — on **both** of its processors. This file describes them as read from the v1.61 image.
**Nothing here was tried on a unit in this work**; items confirmed on hardware by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) are tagged
*reported*.

## Summary

The v1.61 firmware runs on two Roland ESC2 processors: a **main application** (panel, sequencer, UI) and a
**second processor** that runs the audio DSP and owns the USB and MIDI I/O. The complete SysEx surface is:

- **Main application** — a dispatcher (`FUN_60007FE6`) that tries three handlers in order [code]:
  1. an undocumented **`F0 00 20 7F cc …`** host-sync / transport handler;
  2. the **Universal Identity Request**, answered with an identity reply;
  3. a **Roland DT1/RQ1** address protocol, present but nearly empty, with one live range, a handler tied to the individual unit.
- **Second processor** — a separate **Roland model-`3C` RQ1/DT1** protocol that reaches the audio DSP's memory,
  which the main application's dispatcher never sees [code].

The second processor frames all incoming MIDI and relays everything except its own model-`3C` traffic to the main
application. Between them, those are the whole SysEx surface: no other manufacturer, model or universal message is
matched anywhere in the image. The device both **answers** SysEx (the identity reply, and model-`3C` dumps) and
**accepts** undocumented control and memory SysEx — none of which the chart admits. The TR-8 also echoes what it
receives back out of MIDI OUT [reported].

## Messages

### Main-application dispatch

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U1 | `F0 00 20 7F cc …` | `FUN_60007F62` | undocumented host-sync / transport handler (below) | code |
| U2 | `F0 7E 7F 06 01 F7` (device `7F` or `10`) | identity | Universal Identity Request → reply (below) | code; reported |
| U3 | `F0 41 10 00 00 7D cmd … sum F7` | Roland DT1/RQ1 | address get/set, nearly empty, with one live range (below) | code |

### Second-processor dispatch

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U4 | `F0 41 10 3C cmd <addr> <data> sum F7` | DSP task | Roland model-`3C` memory read/write into the audio DSP (below) | code |

### The identity reply (U2)

| ID | Item | Value | Tag |
|---|---|---|---|
| E1 | Request | `F0 7E 7F 06 01 F7` (the Universal Non-Realtime Identity Request; device id `7F` or `10`) | code |
| E2 | Reply | `F0 7E 10 06 02 41 7D 02 00 00 00 03 01 00 F7` | code |
| E3 | Fields | manufacturer `41` (Roland), device family `7D 02`, family member / model `00 00`, version `00 03 01 00` | code |
| E4 | How built | the reply is a fixed 15-byte template in the image, with one byte overwritten to `0x7D` before sending | code |
| E5 | Confirmed | the same reply was observed on a real unit (stock v1.61) by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) | reported |

So the TR-8 **does** respond to a standard Identity Request, despite the chart's "SysEx: ✕".

### The `00 20 7F` host-sync handler (U1)

Frame: `F0 00 20 7F cc … F7`. Bytes 1–3 are the manufacturer id `00 20 7F`; `cc` (byte 4) is the command. The
handler copies the body and dispatches on `cc` to three sub-handlers [code]:

| ID | `cc` | Action | Tag |
|---|---|---|---|
| C1 | `00` | **sync on / transport**: sets a sync-active flag, reads an internal parameter and echoes it, then **transmits MIDI Start (`FA`) or Stop (`FC`)** depending on a setup parameter | code |
| C2 | `01` | sets a second internal flag (arm; purpose not separately named) | code |
| C3 | `02` | **sync off**: clears the sync-active flag and runs the teardown | code |
| C4 | all | each command then sets a status bit in the main app's MIDI state | code |

So this is an undocumented way for a host to start/stop and sync the TR-8's own transport over SysEx. The per-value
meaning of the parameters it reads on `cc=00` is not yet decoded, and the handler was not tried on a unit [open].
The [public AIRA "control" work](https://cdm.link/aira-secrets-get-midi-control-sequence-externally-download-free-ableton-m4l-patches/) (Max for Live devices) drives the TR-8 with ordinary **CC**, not this SysEx; this
handler is not documented anywhere found [reported].

### The main-application Roland DT1/RQ1 protocol (U3)

| ID | Item | Value | Tag |
|---|---|---|---|
| R1 | Frame | `F0 41 10 00 00 7D cmd a3 a2 a1 a0 … sum F7`, Roland's model id `00 00 7D` and checksum | code |
| R2 | Commands | `cmd` `0x11` = RQ1 (request), `0x12` = DT1 (set) | code |
| R3 | Parameter table | the address→handler table holds only **dummy entries** (a getter that returns 0), so the normal address protocol does nothing | code |
| R4 | The live exception | an address beginning `70` is passed, with up to `0x800` body bytes, to a separate handler (`0x0100923A`) that accepts a few fixed addresses only, tied to the individual unit; don't send to it. It is **not** a raw memory write | code |
| R5 | Risk | the handler can change a flag stored in the unit's flash. **Don't send to it** | code |

### The second-processor model-`3C` memory channel (U4)

A distinct Roland protocol on model `3C`, handled by the second processor's **DSP task** — not the main
application — so the main dispatcher above never sees it. It is **bidirectional** and reaches the audio DSP's own
memory [code].

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Frame | `F0 41 10 3C cmd <addr> <body> sum F7`; `cmd` `0x11` = RQ1 (read), `0x12` = DT1 (write) | code |
| D2 | Data packing | each data byte is sent as **two 4-bit nibbles** (high nibble first), two wire bytes per byte, with a trailing checksum | code |
| D3 | Read (RQ1) | the handler reads memory at the requested address/length and **transmits it back** in the same `3C` frame — a genuine dump reply | code |
| D4 | Write (DT1) | stages a DSP program image and commits it; a mode byte at a command address selects allocate / commit-to-DSP / free | code |
| D5 | Address space | the address maps (via a word-index remap and a region classifier) only into the **ESC2 audio-DSP program and coefficient memory** (separate program and coefficient/delay regions for the two cores); addresses outside those regions are rejected, and reads come from the DSP's live memory aperture. It does **not** reach kit / pattern / sequencer state | code; inferred (that the aperture is the DSP's own RAM) |
| D6 | When active | the handler is registered in the normal running modes — it is up whenever the TR-8 is running, not only in an editor or update mode | code |
| D7 | What it is | in effect a **DSP program/coefficient loader with read-back** — the same class of channel the SYSTEM-1/8 "plug-out" work ([enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng)) documents for this DSP family | code; inferred |
| D8 | Reach | whether this channel is reachable over 5-pin DIN or only over USB is not established from the image, and it was not tried on a unit | open |

## How it was found

- The v1.61 modules were extracted from `TR8_UPD.BIN` (LZSS, byte-sum verified) and disassembled as ARM Thumb-2 at
  their run address `0x60000000` [code].
- Main app: the dispatcher `FUN_60007FE6` calls `FUN_60007F62` first, then the identity handler, then the Roland
  handler. `FUN_60007F62` compares message bytes 1–3 against `00 20 7F` and dispatches `cc` to three sub-handlers;
  the identity template and the Roland handler's model id `00 00 7D`, its dummy parameter table (terminated
  `FF FF FF FF`) and the `0x70` special case were read from that code [code].
- Second processor: a transmit builder assembles the `F0 41 10 3C 12 …` frame and a nibble packer fills it; the
  matching receive side is a streaming state machine in the DSP task that routes RQ1 to a dump reply and DT1 to a
  staged DSP-memory write. The address classifier that bounds it to the DSP regions, and the live read aperture,
  were read from the same code [code].
- The surface was confirmed complete by searching the whole image: the second processor frames all MIDI through one
  generic parser and broadcasts it to a short list of consumers, of which the `3C` DSP channel is the only
  SysEx-specific one; it builds exactly one SysEx reply (the `3C` dump) and contains no Identity, `00 00 7D` or
  `00 20 7F` match — those exist only in the main application, to which it relays all other MIDI [code].

## Open questions

| ID | Question |
|---|---|
| Q1 | The `00 20 7F` sub-handlers: the exact parameters `cc=00` reads and the echo it emits |
| Q3 | On a unit: confirm the Identity Reply, and read the installed firmware version (it may not be v1.61) |
| Q4 | Whether the model-`3C` DSP channel answers over 5-pin DIN or only over USB, and the detail of its DSP region map |
| Q5 | Whether any stock SysEx reads the display or injects a panel key (the *remote-panel* pair); none found — the TR-8 has no character display, and the only readable channel found is the `3C` DSP memory dump |


# Roland TR-8: hardware

The full memory map of the v1.61 application is covered by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re); this file is a
summary, since this folder's focus is the MIDI surface.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main processor | Roland **ESC2** custom chip, an ARMv7-M / Cortex-M3 class core; the main application runs from SDRAM at `0x60000000` | reported; code (run address) |
| H2 | Second processor | a second **ESC2** running the audio DSP (its firmware module carries `BSSESC2` strings) | reported; code (module name) |
| H3 | SDRAM | `IS42S16160D` (32 MB), the main application's working memory | reported |
| H4 | Program flash | `MX25L3206E` SPI NOR, 4 MB — holds the four firmware modules and the user kits/patterns | reported |
| H5 | Sound engine | Roland ACB (Analog Circuit Behavior) modelling of the 808/909 (and 606/707/727 with the 7X7 expansion), run on the second ESC2 | reported |
| H6 | I/O | MIX OUT L/R, two assignable outs, external in, phones; USB (audio + MIDI); 5-pin DIN MIDI IN/OUT | documented |

## How the two processors split the work

From each module's own debug source-path strings [code]:

| ID | Processor | Does | Tag |
|---|---|---|---|
| W1 | Main application | panel / UI (`hmi\…`), sequencer, control | code |
| W2 | Second processor (`BSSESC2`) | **USB device, the MIDI RX/TX drivers, and the audio DSP engine** (`cmni\cmni_usb_dev_drv.cpp`, `midi\midi_drv.cpp`, `midi\task_midi_rx.cpp`, `driver\esc2_dsp_drv.cpp`) | code |

So MIDI (DIN and USB) arrives on the **second** processor, which frames it and relays most of it to the main
application; it handles the model-`3C` DSP SysEx itself (see [midi-undocumented.md](midi-undocumented.md)). The two
processors share a small mailbox region at `0x01000000`.

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Roland ESC2 (×2) | main application CPU and audio-DSP CPU | main app at `0x60000000` | reported; code |
| C2 | IS42S16160D | SDRAM | — | reported |
| C3 | MX25L3206E | 4 MB SPI NOR flash (firmware + user data) | flash image mapped from `0x03000000` | reported |

## Memory map

The application's scatter layout (code at `0x60000000`, fast code copied to internal RAM, the RTOS pool in SDRAM) is
mapped in detail by [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re). The addresses used in this folder are from the v1.61 image:

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x60000000` | run base of both the main application and the second-processor firmware (each in its own SDRAM) | code |
| M2 | `0x60007FE6` / `0x60007F62` | main-app SysEx dispatcher / the `00 20 7F` handler | code |
| M3 | `0x600556A0` | Roland model id `00 00 7D` and the parameter-table terminator | code |
| M4 | `0x6007E02C` | the (stubbed) DT1/RQ1 parameter table | code |
| M5 | `0x0100923A` | the handler for main-app messages to a `70 xx xx xx` address; copied from the application image to on-chip RAM at start | code |
| M6 | `0x40100000` | second processor: the audio-DSP memory aperture the model-`3C` read channel dumps from | code; inferred (that it is the DSP's own RAM) |

### Second-processor DSP memory, via the model-`3C` channel

The model-`3C` SysEx channel maps its message addresses (a word-index remap, then a region classifier) into the
audio DSP's own memory, and rejects anything outside these regions [code]:

| ID | Region (word address) | Contents | Tag |
|---|---|---|---|
| G1 | `0x4E000` / `0x6E000` | the two DSP cores' **program** areas | code |
| G2 | `0x50000` / `0x70000` | the two DSP cores' **coefficient / delay** areas | code |

A write stages an image of this memory (an `0x8198`-byte buffer) and commits it to the DSP through a mode byte at a
command address; a read returns it live from `0x40100000`. The channel reaches **only** this DSP memory — not the
kit / pattern / sequencer state, which lives in the main application and the USB backup files.

## Sources

Chip identities are from a [reported 2015 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html); the run addresses, the handler addresses and the DSP region map
are read from the v1.61 image. See [sources.md](sources.md). No schematic or service manual was used.


# Roland TR-8: boot and firmware

## Firmware images

Roland distributes the system program as a single file, `TR8_UPD.BIN`, inside a zip (`tr8_sys_vNNN.zip`). The file
is a **raw 4 MiB flash image** (file offset = flash offset) followed by a 16-byte trailer. It carries four modules;
there is **no encryption and no signature** [code].

| ID | Flash offset | Module | Tag |
|---|---|---|---|
| F1 | `0x8000` | updater | code |
| F2 | `0x30000` | main application (runs at `0x60000000`) | code |
| F3 | `0x280000` | second-processor firmware (audio DSP; `BSSESC2`) | code |
| F4 | trailer (last 16 bytes) | `{0x30, 0x3DF, 0x1000, 0x400000}` = first block, last block, block size, image size | code |

Each module has a 0x40-byte header (name, load address, compressed size, a **32-bit byte-sum** of the compressed
payload, destination, decompressed size). The payload is **Okumura LZSS** (4096-byte ring, initial position
`0xFEE`). The byte-sums verify, and the LZSS round-trips, for all three compressed modules in v1.61 [code]. A
bootloader occupies the start of the flash below the updater.

## Boot sequence

- The bootloader selects which module to run: normally the application; if a specific power-on input is set it runs
  the **updater** instead. Roland's update procedure has you hold **step button [1]** at power-on, which is that
  input [reported].
- For a normal boot it first sends the second-processor module to the audio DSP over an internal link, then
  decompresses the application to `0x60000000` and jumps to it [reported; code].
- The bootloader checks **no checksum and no signature** before running the application [code].

### Power-on modes (service entries)

Once running, the application's panel task starts in one of several **boot modes** chosen by the buttons held at
power-on. The selector reads the 16 step buttons into a bitmap and matches a small table; modes numbered 4 and above
lock the knobs [code]. The table has three entries, and the step buttons must match one exactly [code]:

| ID | Hold at power-on | Mode | What it is | Tag |
|---|---|---|---|---|
| B1 | step **[14] + [16]** | 4 | the **factory test menu**, pages M-1 to M-9. M-1 shows the firmware version; **M-9 is a factory reset** | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), as the version check) |
| B2 | step **[2]** | 7 | **USB backup and restore** of kits and patterns, from v1.10 | documented; code |
| B3 | step **[15]** | 9 | a **version page**: pads 1–5 show the application, updater and boot loader versions and the build numbers | code |

If none of the three matches, the application also looks for PTN SELECT (setup), CLEAR (factory reset) and steps
[2] + [4] (all pads lit) [documented (the first two); code]. The updater is a separate entry, step [1], and belongs to the
bootloader. Every page these open is in [menu-map.md](menu-map.md).

### Factory / test mode

The v1.61 image contains a factory **test mode** that Roland does not describe;
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) uses its first page as the version check [code]:

- Holding **[14] + [16]** at power-on opens it (B1). Eight of its nine pages test the panel, memory, MIDI, USB and audio.
  **Page M-9 erases all patterns, kits and settings on one press of START/STOP, without asking**, and any of pads 9–16 in
  the menu jumps to it. See [menu-map.md](menu-map.md).
- It has its own parameter database (source `hmi\parameter\hmi_prm_testmode.cpp`, strings `"HMI PrmDB Testmode"`,
  `"Testmode"`) with about 33 parameters, the first five labelled **"Debug Val 1"–"Debug Val 5"**.
- A stepped self-test (`driver\dev_test.cpp`, four tests, the first an erase-and-program test of one spare flash sector)
  runs only when the unit is started into the test menu or the version page, not on a normal power-on.
  `dsp_firm\dsp_efx\dsp_test0.cpp` is a DSP self-test; when it runs was not read.

## Firmware update

- The update is applied over **USB mass storage**: with the TR-8 held in update mode (step [1] at power-on) it
  mounts as a drive; you copy `TR8_UPD.BIN` to it and start the update from the panel [documented].
- The updater writes **only flash blocks `0x30`–`0x3DF`** (the application and second-processor modules), verifying each block
  by read-back and each module by its byte-sum. It **never rewrites the bootloader or the updater** [code].
- Recovery: because the updater is never overwritten, step [1] at power-on always reaches it, so the original file
  can be reflashed if a modified application fails to boot [code; reported]. The one unrecoverable case is a power
  cut during the flash write, which Roland warns against.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the seven settings of the audio test page (M-8) play |
| Q2 | What the second-processor (`BSSESC2`) module is, in detail — the SYSTEM-1/8 ESC DSP is covered by [enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng) |


# Roland TR-8: file and filesystem formats

The firmware image format is in [boot-and-firmware.md](boot-and-firmware.md); the SysEx surface is in the midi-*
files. This file is about the user data the TR-8 stores.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | on-chip SPI NOR flash (4 MB) | the 16 kits and 16 patterns (with variations), and the system settings | the panel; and the backup/restore drive below | reported |

The TR-8 has **no removable card**. User data lives in the program flash alongside the firmware.

## Formats

### Kit and pattern backup (USB mass storage)

From firmware v1.10 the TR-8 can mount as a USB drive for backup and restore (power on holding **[STEP2]**). It then
exposes the kit and pattern data as files [documented]:

| ID | Files | Content | Tag |
|---|---|---|---|
| B1 | `TR8_KIT1.PRM` … `TR8_KIT16.PRM` | the 16 kits | documented |
| B2 | `TR8_PTN1.PRM` … `TR8_PTN16.PRM` | the 16 patterns | documented |

Copy them out of the device's `BACKUP` folder to back up, or into its `RESTORE` folder to restore.

### Byte layout

The internal byte layout of the kit and pattern records (per-instrument parameters, the step data, per-pattern
storage) is **not decoded here**. [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) maps the in-flash pattern/kit structures as part of its
feature patches.


# Roland TR-8: menu map

The TR-8 has no menu screen: a mode button picks what the sixteen pads do, the LEDs show the mode, and a four-character
display shows the tempo or the value being turned. Everything else (setup, reset, USB backup, test pages) is reached
only by holding buttons at power-on.

Firmware v1.61. From the owner's manual (2014), the update notes for v1.10–1.60 and a read of the v1.61 application.
Only the Program Change in M35 was tried on a unit; *reported* rows come from
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re).
Complete for the modes, the power-on entries and the test pages; knobs that only change a sound are left out. The
format is explained in [the template](../TEMPLATE/menu-map.md).

Button names are as printed. `PAD 1`–`PAD 16` are the lit pads (Roland's update notes call them STEP 1–16).
`INST SELECT` is any of the eleven buttons BD–RC. `INST` is the DRUM SELECT button, not one of those eleven.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | TR-REC, PTN SELECT, INST PLAY, INST REC | the first four modes. They work the same stopped and playing, and don't stop playback | none | documented; code |
| C2 | KIT, INST (DRUM SELECT) | the other two modes: pick a kit, pick an instrument's tone | none | documented |
| C3 | PAD 1–16 | what they do depends on the mode, see States | none | documented |
| C4 | START/STOP | plays and stops. With TAP held while playing: jumps back to the start of the pattern | `FA` starts, `FC` stops (see M8, M9) | documented |
| C5 | INST SELECT (BD SD LT MT HT RS HC CH OH CC RC) | TR-REC: which instrument the pads write. Elsewhere: see States | none | documented |
| C6 | STEP in ACCENT, REVERB, DELAY, EXTERNAL IN | selects that row in place of an instrument: its steps in TR-REC, its effect type in INST (not ACCENT, which has none) | none | documented |
| C7 | A, B | the variation. Both together: A then B. TR-REC+A or TR-REC+B: edit that side while both play | none | documented |
| C8 | LAST STEP | held with a pad: the pattern's length, if only one pattern is selected. Held while stopped, with the SCATTER dial: local mode (T12) | none | documented |
| C9 | SCALE | steps through the four step lengths, one per press, in every mode | none | documented (in TR-REC); code (every mode) |
| C10 | CLEAR | erases. With another control in most modes (H1, H2); **on its own** it erases the selected row while a pattern plays in TR-REC or INST REC (H3) | none | documented; code (TR-REC) |
| C11 | SCATTER dial, DEPTH, ON | type, or depth while DEPTH is lit; on and off. DEPTH+ON: this cycle only | CC 68, 69, 70: receive only, see [midi-documented.md](midi-documented.md) | documented |
| C12 | TEMPO, FINE, SHUFFLE, TAP | tempo and shuffle. TEMPO also turns the value of a held button: see States | CC 9 for shuffle; clock `F8` for tempo | documented |
| C13 | Display | the tempo; a value for as long as it is being changed; `CLEA` while CLEAR is held; `----` while the tempo follows an outside clock | none | documented (tempo); code |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped: power on
    stopped --> running: START
    running --> stopped: STOP
    running --> running_step_loop: TR-REC + INST PLAY
    stopped --> pattern_job: PTN SELECT held + a button
    pattern_job --> stopped: done or cancelled
    stopped --> screen_saver: wait
    off --> power_on_setup: PTN SELECT held
    power_on_setup --> stopped: START saves
    off --> power_on_reset_ask: CLEAR held
    power_on_reset_ask --> power_on_reset_done: START erases
    off --> power_on_updater: PAD 1 held
    off --> power_on_usb_backup: PAD 2 held
    off --> power_on_version: PAD 15 held
    off --> power_on_all_pads: PAD 2 + 4 held
    off --> test_menu: PAD 14 + 16 held
    test_menu --> test: START
    test --> test_menu: TAP + TEMPO
```

`stopped` and `running` each hold the same six modes. Everything started at power-on ends only by switching off, except
setup, which restarts the unit.

## States

The mode's own button is lit in all six modes. A light runs along the pads while a pattern plays, in every mode [code].

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.tr-rec` | TR-REC lit. With an instrument or STEP row selected: its steps. With none selected: the pads in four groups of four colours, and they do nothing | (home) | steps of the selected row (PAD); weak notes (INST SELECT+PAD); length; scale; variation | documented; code (the start mode, the colour groups) |
| S2 | `stopped.ptn-select` | PTN SELECT lit; the selected pattern's pad blinks | PTN SELECT | the pattern (PAD), or a run of patterns (two pads together); the edit lock (PTN SELECT+TEMPO, display `Lock` or `OFF`) | documented; code (display text) |
| S3 | `stopped.inst-play` | INST PLAY lit; pads 1–11 light as they are played, 12–15 show the chosen rolls, 16 shows mute | INST PLAY | nothing is stored. PAD 1–11 play; PAD 12–15 held: rolls; PAD 16: mute on or off, then pads 1–11 or INST SELECT mute and unmute; INST PLAY+PAD: hold | documented; code (LEDs) |
| S4 | `stopped.inst-rec` | INST REC lit; pads as in INST PLAY | INST REC | nothing until it is started | documented; inferred (from the code: playing the pads while stopped records nothing) |
| S5 | `stopped.kit` | KIT lit; the selected kit's pad blinks | KIT | the kit (PAD); gain 0–200 (INST SELECT+TEMPO); reverb or delay on and off per instrument (REVERB STEP or DELAY STEP held, INST SELECT) | documented |
| S6 | `stopped.inst` | INST lit; the pads that have a tone are lit, the selected one blinks. 808 tones pink, 909 yellow. Pad 16: white = internal sound, blinking yellow = internal and an SP-404, blinking blue = SP-404 only | INST | the tone (INST SELECT, PAD); pan (INST SELECT+TEMPO); effect type (REVERB, DELAY or EXT IN STEP, then PAD); the SP-404 switch (PAD 16) and its bank (TEMPO) | documented |
| S7 | `stopped.step-loop` | INST PLAY blinks | TR-REC, TR-REC+INST PLAY | nothing to hear until it is started | code; inferred (Roland documents it only while playing) |
| S8 | `running.tr-rec` | as stopped, START/STOP lit, the running light on the pads | START/STOP | as stopped; edits are heard at once | documented; code |
| S9 | `running.ptn-select` | the playing pattern's pad is lit, the one chosen to come next blinks | PTN SELECT, START/STOP | the next pattern; a run of patterns; the lock. Copying doesn't work while playing | documented; code (copy ignored) |
| S10 | `running.inst-play` | as stopped, START/STOP lit | INST PLAY, START/STOP | as stopped: play, roll and mute over the pattern | documented |
| S11 | `running.inst-rec` | as stopped, START/STOP lit | INST REC, START/STOP | **records**: pads 1–11 are written into the pattern; ACCENT STEP+PAD writes an accent; CLEAR held erases the selected instrument as it plays | documented |
| S12 | `running.kit` | as stopped, START/STOP lit | KIT, START/STOP | as stopped | documented |
| S13 | `running.inst` | as stopped, START/STOP lit | INST, START/STOP | as stopped | documented |
| S14 | `running.step-loop` | INST PLAY blinks | START/STOP, TR-REC+INST PLAY | nothing is stored. PAD held: that step repeats; INST SELECT+PAD: it goes on repeating after the pad is let go | documented |
| S15 | `pattern-job.copy-pattern` | display `COPY` | PTN SELECT, PTN SELECT+PAD | which pattern is written over (the next pad) | documented; code (display) |
| S16 | `pattern-job.copy-instrument` | display `COPY` | PTN SELECT, PTN SELECT+INST SELECT | more rows to copy (PTN SELECT+INST SELECT again); the STEP rows can be copied too | documented; code (display, STEP rows) |
| S17 | `pattern-job.random` | TR-REC blinks; a newly made pattern is loaded, not yet stored | PTN SELECT+SCATTER ON | PTN SELECT+SCATTER ON again makes another one; with DEPTH held too, it gets random accents | documented; code (another one, accents) |
| S18 | `screen-saver` | the panel LEDs run an animation | wait | nothing. It starts only while stopped, after the time set in setup (5 minutes from the factory) | documented; code (only while stopped); inferred (the animation) |
| S19 | `power-on.updater` | INST SELECT buttons flash; BD and pad 1 flash once a computer is connected | power-on: PAD 1 | the USB drive that takes a system update; see [boot-and-firmware.md](boot-and-firmware.md) | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| S20 | `power-on.usb-backup` | SCATTER LEDs fade up and down; INST SELECT buttons and pads are lit or moving | power-on: PAD 2 | nothing on the panel. A USB drive with the folders `BACKUP` and `RESTORE` | documented; code (LEDs) |
| S21 | `power-on.version` | pads 1–5 lit, pad 1 blinks; the display shows a version number (`161`) | power-on: PAD 15 | what is shown: PAD 1 application version, 2 its build number, 3 updater version, 4 its build number, 5 boot loader version. TAP only runs a light round the SCATTER LEDs | code |
| S22 | `power-on.all-pads` | all 16 pads lit in one colour | power-on: PAD 2+PAD 4 | nothing: no control does anything | code |
| S23 | `power-on.setup` | START/STOP blinks; the display shows the MIDI channel; pads 1–8 show the settings | power-on: PTN SELECT | see the next table | documented; code |
| S24 | `power-on.reset-ask` | display `rSt`, START/STOP blinks | power-on: CLEAR | nothing | documented |
| S25 | `power-on.reset-done` | display `CNP` (after `----` while it works); SCATTER LEDs blink | power-on: CLEAR, START/STOP | nothing | documented; code (`----`, LEDs) |
| S26 | `test-menu.m-1` | display `M-1` | power-on: PAD 14+PAD 16 | which test page opens | code |
| S27 | `test-menu.m-2` | display `M-2` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S28 | `test-menu.m-3` | display `M-3` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S29 | `test-menu.m-4` | display `M-4` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S30 | `test-menu.m-5` | display `M-5` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S31 | `test-menu.m-6` | display `M-6` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S32 | `test-menu.m-7` | display `M-7` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S33 | `test-menu.m-8` | display `M-8` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S34 | `test-menu.m-9` | display `M-9` | power-on: PAD 14+PAD 16, TEMPO to page | | code |
| S35 | `test.m-1` | display `161` (the version), START/STOP blinks | power-on: PAD 14+PAD 16, START/STOP | nothing | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re): the version and the blinking) |
| S36 | `test.m-2` | self-test of memory, MIDI and USB: `o` marks as it goes, `Midi`, `USb`, then `OK` or `NG` and a number | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | nothing. The MIDI part needs a cable from MIDI OUT to MIDI IN | code |
| S37 | `test.m-3` | buttons and their LEDs: `SW1`, `SW2`, `SW3`, `SCAL`, then `OK` or `NG` | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | START/STOP **twice** to begin, then each button as it lights; START/STOP, LAST STEP and SCALE are part of the test. It ends with CLEAR four times. A wrong button gives `NG`, and then only TAP+TEMPO leaves | code |
| S38 | `test.m-4` | pads: `16PD` | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | START/STOP steps through the pad colours, then press each pad as it lights | code |
| S39 | `test.m-5` | the two dials: `SCAT`, then the TEMPO dial | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | turn the dial that is asked for | code |
| S40 | `test.m-6` | the 11 faders, each by a short name | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | have all faders down first (else `NG`), then push each one fully up | code |
| S41 | `test.m-7` | the knobs, each by a short name | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | have all knobs fully left first (else `NG`), then turn each of the 38 fully right; SHUFFLE and FINE go back to the centre afterwards | code |
| S42 | `test.m-8` | `AUDO`, the audio test | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | PAD 1–4 and 14–16 pick one of seven test settings | code |
| S43 | `test.m-9` | display `rSt`: **a second way to the factory reset** | power-on: PAD 14+PAD 16, TEMPO to page, START/STOP | nothing. START/STOP erases at once (H6); then `----`, then `End` | code |

### What setup holds

START/STOP stores all of it and restarts the unit; switching off instead drops it [documented].

| ID | Control in `power-on.setup` | Sets | Lit / unlit | Tag |
|---|---|---|---|---|
| P1 | TEMPO | MIDI channel: `OFF`, `C1`–`C16`, `ONn` (omni) | from the factory `C10` | documented |
| P2 | PAD 1 | clock source | AUTO (factory) / internal | documented |
| P3 | PAD 2 | MIDI IN passed on to MIDI OUT | on (factory) / off | documented |
| P4 | PAD 3 | output boost | on (factory) / off | documented; code (the factory setting) |
| P5 | PAD 4 | EXTERNAL IN | stereo (factory) / two mono inputs | documented |
| P6 | PAD 5 | SCATTER ON button | only while held / latching (factory) | documented |
| P7 | PAD 6 | MIDI Start and Stop received | ignored, clock only / obeyed (factory) | documented |
| P8 | PAD 7 | sequencer timing | exact / like a TR-808 (factory) | documented |
| P9 | PAD 8 | CH controls also move OH | on / off (factory) | documented |
| P10 | A+INST SELECT, B+INST SELECT (or EXT IN STEP) | what goes to ASSIGNABLE OUT A and B | lit = sent there, and no longer to MIX OUT | documented |
| P11 | TAP+TEMPO | screen saver time, `OFF` to 30 minutes | from the factory 5 | documented; code (the 30) |
| P12 | TR-REC | how TR-REC writes weak notes | a pad steps strong, weak, off / INST SELECT+PAD (factory) | documented |
| P13 | KIT | where the effect types are kept | in each kit / one for all (factory) | documented |
| P14 | SCALE | how SCALE works in normal use | hold SCALE and turn TEMPO / press to step (factory); only with the 7X7-TR8 expansion (Q2) | code |
| P15 | DEPTH, with the SCATTER dial | the kind of screen saver animation | shown on the SCATTER LEDs | code; inferred (that it is the animation) |
| P16 | CLEAR+PAD 16 | **shop-demo reset: see H7**. PAD 16 alone turns it off | on / off | code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.tr-rec` | nothing held. The last kit, pattern and tempo come back | none | code |
| M2 | `stopped.*` | TR-REC | `stopped.tr-rec` | | none | documented |
| M3 | `stopped.*` | PTN SELECT | `stopped.ptn-select` | | none | documented |
| M4 | `stopped.*` | INST PLAY | `stopped.inst-play` | | none | documented |
| M5 | `stopped.*` | INST REC | `stopped.inst-rec` | | none | documented |
| M6 | `stopped.*` | KIT | `stopped.kit` | | none | documented |
| M7 | `stopped.*` | INST | `stopped.inst` | | none | documented |
| M8 | `stopped.*` | START/STOP | `running.=` | MIDI Start only with setup's pad 6 unlit; Continue (`FB`) does the same | `FA` | documented; code (the mode stays) |
| M9 | `running.*` | START/STOP | `stopped.=` | the button also stores the edited pattern; whether `FC` does wasn't read | `FC` | documented; code (the mode stays, the storing) |
| M10 | `running.*` | TR-REC | `running.tr-rec` | keeps playing | none | documented; code |
| M11 | `running.*` | PTN SELECT | `running.ptn-select` | keeps playing | none | documented; code |
| M12 | `running.*` | INST PLAY | `running.inst-play` | keeps playing | none | documented |
| M13 | `running.*` | INST REC | `running.inst-rec` | keeps playing and **starts recording** | none | documented; code |
| M14 | `running.*` | KIT | `running.kit` | keeps playing | none | documented; code |
| M15 | `running.*` | INST | `running.inst` | keeps playing | none | documented; code |
| M16 | `running.*` | TR-REC+INST PLAY | `running.step-loop` | hold TR-REC first; the other way round just selects TR-REC | none | documented; code (the order) |
| M17 | `stopped.*` | TR-REC+INST PLAY | `stopped.step-loop` | | none | code |
| M18 | `stopped.ptn-select` | INST SELECT | `stopped.tr-rec` | the same for the STEP buttons. PTN SELECT not held | none | code |
| M19 | `running.ptn-select` | INST SELECT | `running.tr-rec` | the same | none | code |
| M20 | `stopped.tr-rec`, `running.tr-rec` | INST SELECT | same | selects it (the STEP buttons too); pressing the selected one again deselects it, and the pads stop writing | none | documented; code (deselecting) |
| M21 | `stopped.ptn-select` | PTN SELECT+PAD | `pattern-job.copy-pattern` | the pad is the pattern to copy; it also becomes the selected one | none | documented; code (selected) |
| M22 | `stopped.ptn-select` | PTN SELECT+INST SELECT | `pattern-job.copy-instrument` | select the source pattern first | none | documented |
| M23 | `pattern-job.copy-pattern`, `pattern-job.copy-instrument` | PAD | `stopped.ptn-select` | **writes over** that pattern, or those rows of it, and selects it | none | documented; code (selects it) |
| M24 | `pattern-job.copy-pattern`, `pattern-job.copy-instrument` | any other button | `stopped.ptn-select` | cancels. PTN SELECT alone does not (Roland has you press it before the pad; the code only ignores it) | none | code; documented (the press) |
| M25 | `stopped.*` | PTN SELECT+SCATTER ON | `pattern-job.random` | DEPTH not held | none | documented; code (DEPTH) |
| M26 | `running.*` | PTN SELECT+SCATTER ON | `pattern-job.random` | keeps playing | none | code; inferred (the manual doesn't say whether it must be stopped) |
| M27 | `pattern-job.random` | TR-REC | `stopped.ptn-select` | or `running.ptn-select` if playing. **Writes over** the selected pattern | none | documented; code (where it goes) |
| M28 | `pattern-job.random` | PAD | `stopped.ptn-select` | or `running.ptn-select` if playing. Drops the random pattern; nearly any other button does the same | none | code |
| M29 | `pattern-job.random` | START/STOP | same | plays or stops it, to listen first | `FA` and `FC` | code |
| M30 | `stopped.ptn-select`, `running.ptn-select` | CLEAR+PAD | same | **erases** that pattern; the pad held first and then CLEAR does it too | none | documented; code (either order) |
| M31 | `stopped.tr-rec`, `stopped.inst-rec`, `running.tr-rec`, `running.inst-rec` | INST SELECT+CLEAR | same | **erases** all steps of that instrument, in both variations | none | documented (INST REC); code (TR-REC, both variations) |
| M32 | `stopped.tr-rec`, `stopped.ptn-select`, `stopped.inst-play`, `stopped.inst-rec`, `stopped.step-loop`, `running.tr-rec`, `running.ptn-select`, `running.inst-play`, `running.inst-rec`, `running.step-loop` | CLEAR+INST SELECT | same | **erases** that instrument or STEP row in both variations. From PTN SELECT it lands in TR-REC; with mute on it only mutes | none | code |
| M33 | `stopped.inst-play`, `stopped.inst-rec`, `running.inst-play`, `running.inst-rec` | CLEAR+PAD | same | pads 1–11: **erases** that instrument in both variations, with mute on as well | none | code |
| M34 | `running.tr-rec`, `running.inst-rec` | CLEAR | same | held: **erases** the selected instrument or STEP row in the part that plays meanwhile | none | documented (INST REC); code (TR-REC, the STEP rows) |
| M35 | `stopped.kit`, `running.kit` | PAD | same | loads that kit; the kit you leave is stored with its changes | `C9 00` (kit 1, channel 10; the second byte is the kit number less one, and it works in any mode) | documented; code; measured (12 Dec 2026, one unit: 0–15 = kits 1–16) |
| M36 | `stopped.kit`, `running.kit` | KIT+TEMPO | same | shows a preset kit (`606`, `707`, `727`, `808`, `909`, or `1` to `16` between dashes). Pressing the **selected** kit's pad next writes the preset over that kit (H5); needs the 7X7-TR8 expansion (Q2) | none | code |
| M58 | `stopped.tr-rec`, `running.tr-rec` | TR-REC+TEMPO | same | the spacing of a flam's two hits, 0–8 (factory 1); 0 leaves out the second hit | none | code |
| M37 | `stopped.*` | wait | `screen-saver` | nothing touched for the time set in setup | none | documented |
| M38 | `screen-saver` | any control | back | the first press only ends it, **except START/STOP, which also acts at once** | none | code |
| M39 | `any` | POWER off | `off` | see H8 for what is lost | none | documented |
| M40 | `off` | power-on: PAD 1 | `power-on.updater` | pad 1 alone | none | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| M41 | `off` | power-on: PAD 2 | `power-on.usb-backup` | no other pad held | none | documented; code |
| M42 | `off` | power-on: PAD 15 | `power-on.version` | pad 15 alone | none | code |
| M43 | `off` | power-on: PAD 14+PAD 16 | `test-menu.m-1` | exactly these two pads | none | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re), as the version check) |
| M44 | `off` | power-on: PAD 2+PAD 4 | `power-on.all-pads` | without pad 3, PTN SELECT or CLEAR. Pad 2 with other pads that fit no row here seems to leave the unit on its start screen: switch off and on | none | code; inferred (the start screen) |
| M45 | `off` | power-on: PTN SELECT | `power-on.setup` | | none | documented; code |
| M46 | `off` | power-on: CLEAR | `power-on.reset-ask` | | none | documented; code |
| M47 | `power-on.setup` | START/STOP | `stopped.tr-rec` | stores the settings and restarts | none | documented |
| M48 | `power-on.reset-ask` | START/STOP | `power-on.reset-done` | **erases** everything | none | documented |
| M49 | `power-on.version` | PAD | same | pads 1–5: another version number | none | code |
| M50 | `test-menu.*` | TEMPO | next | one step per click to the right; stops at `M-9` | none | code |
| M51 | `test-menu.*` | TEMPO left | prev | stops at `M-1` | none | code |
| M52 | `test-menu.*` | PAD | `test-menu.*` | pads 1–9 pick `M-1` to `M-9` directly; 10–16 pick `M-9` | none | code |
| M53 | `test-menu.*` | START/STOP | `test.=` | | none | code; reported (M-1) |
| M54 | `test.*` | TAP+TEMPO | `test-menu.m-1` | always back to the first entry | none | code |
| M55 | `test.m-1`, `test.m-8` | START/STOP | next | at any time; from M-8 that is the reset page | none | code |
| M56 | `test.m-2`, `test.m-3`, `test.m-4`, `test.m-5`, `test.m-6`, `test.m-7` | START/STOP once it says OK | `test.*` | the next page. Before that it does nothing or is part of the test | none | code |
| M57 | `test.m-9` | START/STOP | same | **erases** everything, the same routine as M48 | none | code |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a pattern | `stopped.ptn-select` | press its pad, A or B, START/STOP | documented |
| T2 | Write a pattern in steps | `stopped.tr-rec` | A or B, SCALE, INST SELECT, pads; LAST STEP+PAD for the length | documented |
| T3 | Accent, reverb, delay or side chain on some steps | `stopped.tr-rec` | press STEP in that section, then pads; the section's knobs set the amount | documented |
| T4 | Record by playing | `stopped.inst-rec` | START/STOP, play pads 1–11 | documented |
| T5 | Chain patterns | `stopped.ptn-select` | press the first and last pad together; light A and B for both sides. LAST STEP can't be set while a run is selected | documented |
| T6 | Copy a pattern | `pattern-job.copy-pattern` | press the pad to write over | documented |
| T7 | Copy instruments to another pattern | `stopped.ptn-select` | press the source's pad, hold PTN SELECT and press the instruments, press PTN SELECT, press the destination's pad | documented |
| T8 | Try changes without keeping them | `stopped.ptn-select` | hold PTN SELECT and turn TEMPO right until `Lock`; left unlocks. The first click only shows the setting. See H8 for what the lock doesn't stop | documented; code (direction, first click) |
| T9 | Mute an instrument | `running.inst-play` | press PAD 16, then the instrument's pad or button | documented |
| T10 | Change a kit's sounds | `stopped.inst` | INST SELECT, a lit pad; INST SELECT+TEMPO for the pan | documented |
| T11 | Repeat one step | `running.step-loop` | hold its pad; TR-REC, PTN SELECT, INST PLAY or INST REC ends the mode | documented |
| T12 | Cut the panel off from the sound | `stopped.tr-rec` | hold LAST STEP and turn the SCATTER dial: local on, local off, or MIDI controller only (display `On`, `OFF`, `Ctrl`) | documented; code (display) |
| T13 | Back up or restore | `power-on.usb-backup` | connect USB; copy files out of `BACKUP`, or into `RESTORE`; eject, unplug, switch off | documented |
| T14 | Change the MIDI channel or clock source | `power-on.setup` | TEMPO, PAD 1; START/STOP to keep it | documented |
| T15 | Read the firmware version | `power-on.version` | pads 1–5; switch off. It has nothing that can erase patterns, kits or settings, unlike the test pages | code |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M30 | the pattern is erased at once, with no question | documented; code |
| H2 | M31, M32, M33 | the instrument's steps go at once, with no question, in variation A **and** B. M32 and M33 do it in INST PLAY too, where nothing is recorded. CLEAR pressed on its own in TR-REC or INST REC also drops the pattern's weak accents | documented (M31 in INST REC); code |
| H3 | M34 | erases for as long as CLEAR is held, in TR-REC as well as INST REC | documented (INST REC); code |
| H4 | M23, M27 | the old contents of the destination, or of the selected pattern, are gone | documented |
| H5 | Preset kits (after KIT+TEMPO) | the selected kit's pad, normally harmless, writes the preset over the kit. Any other pad just changes kit | code |
| H6 | M48, M57, `test-menu.m-9`, `test.m-9` | **factory reset: all patterns, kits and settings, with no question.** In the test menu any of pads 9–16 jumps to `M-9`, and pads 14 and 16 are the two you held to get in; START/STOP then opens it and the next START/STOP erases. From M-8 too it is two presses. The display `rSt` is the only warning | documented (M48); code |
| H7 | CLEAR+PAD 16 in setup, then START/STOP | a hidden switch, meant for shop demos by the look of it. Once stored, **each time the screen saver starts all patterns and kits are overwritten** with the factory's, and kit 1 and pattern 1 selected; settings stay. It can't happen with the screen saver time at `OFF`. Off: in setup press PAD 16 and store. Pad 16 should be unlit | code; inferred (the purpose) |
| H8 | Switching off, and the edit lock | an edited pattern is stored when you press START/STOP to stop, leave TR-REC, INST REC, PTN SELECT or the step loop, or change pattern, and while recording in INST REC at the end of every pass; an edited kit when you change kit or leave KIT or INST. Switched off before that, the change is lost. **Leaving INST PLAY stores nothing**, so an erase made there waits for the next of these. With the lock on nothing is stored: copying and writing a random pattern silently do nothing. But CLEAR+PAD still erases a pattern that isn't the selected one | documented (the lock); code |
| H9 | Changing kit, or a Program Change | the kit you leave is stored with every change made to it; there is no way back to the old one | code; reported ([yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re)) |
| H10 | A restore over USB | the files copied into `RESTORE` replace the kits and patterns of the same numbers | documented; inferred (the replacing) |
| H11 | The updater (PAD 1 at power-on) | harmless to open. Don't cut the power once it writes; see [boot-and-firmware.md](boot-and-firmware.md) | documented; reported |

## Remote navigation

**No.** No message presses a button, changes the mode or reads the display; none of the SysEx described in
[midi-undocumented.md](midi-undocumented.md) does either [code].

What a script can do, whatever mode the panel is in: start and stop (`FA`, `FC`), choose a kit (Program Change), switch
scatter (CC 68–70) and turn the sound knobs ([midi-documented.md](midi-documented.md)). It can't choose a pattern: no
message for it is documented. The unit sends its own `FA` and `FC`, so a script can follow playing and stopped, but
not the mode [documented].

When lost: press TR-REC. That leaves every normal mode without erasing anything, except the random pattern, where TR-REC
stores it (M27); press a pad there instead. From anything started at power-on, switch off and on.

## Open questions

| ID | Question |
|---|---|
| Q1 | None of this but the Program Change (M35) has been seen on a unit for this page. The rows tagged only *code* need it most: the version page, the test pages, the all-pads screen, P14–P16 and H7 |
| Q2 | Four things work only with the 7X7-TR8 expansion activated: preset kits (M36), P14, a flam (TR-REC+PAD) and a weak accent (ACCENT STEP+PAD) [code; inferred (that the flag is the expansion's)]. Not seen on a unit with and without it |
| Q4 | On the USB backup page, holding TAP sets a flag. What for wasn't read |
| Q5 | Whether `FA` alone starts playback when no MIDI clock follows, with the clock source at AUTO |
| Q6 | The exact look of some LEDs: START/STOP while stopped, and the animation of the screen saver |
| Q7 | What the seven settings of the audio test (M-8) play, and what is measured |


# Roland TR-8: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-8 MIDI Implementation Chart | v1.11, 18 Nov 2014 | Roland's TR-8 support pages | the documented notes, CCs, program change, clock/transport, and the SysEx "not supported" claim |
| D2 | TR-8 Owner's Manual | 2014 | Roland's TR-8 support pages | ports, setup mode, the kit/pattern/sequencer behaviour, USB backup |
| D3 | TR-8 firmware update notes (v1.10–1.60) | 2014–2018 | Roland's TR-8 support pages | the features each firmware added (USB backup, local/controller mode, kit-by-PC, scatter CCs, the receive-Start/Stop option) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-8 system program **v1.61** (`TR8_UPD.BIN`, application built 26 Sep 2018) | 4,194,320 | `0245d365edea047306c86fd3aaafc5a660e6bdaf56c06e687508aaa647231401` | Roland's TR-8 "Updates & Drivers" download page (maker-issued; the file is behind a licence-agreement click). Read off line only |

No firmware image, decoded image, dump or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | `objdump` (LLVM), forced ARM Thumb-2 triple | disassembling the v1.61 application at its run address |
| T2 | the container tool in [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) (R1 below) | unwrapping `TR8_UPD.BIN` (verify byte-sums, LZSS-decompress the modules) |

## Prior art

| ID | Project / write-up | Relevance |
|---|---|---|
| R1 | [`yo1frenchtoast/tr8-re`](https://github.com/yo1frenchtoast/tr8-re) (MIT) | the deepest public reverse-engineering of the TR-8 v1.61 firmware: the update container, bootloader, updater and recovery, the full application memory map, sequencer, controls, buttons, sound parameters and display, a Ghidra pipeline, a MIDI monitor, and a feature patcher. The source of most *reported* facts here; our SysEx read is independent of it but consistent with its notes |
| R2 | [`enorrmann/roland-plugout-reveng`](https://github.com/enorrmann/roland-plugout-reveng) (MIT) | full RE of the Roland ESC / "BMC" DSP (microcode ISA, assembler, bit-exact emulator, a C→microcode compiler) for the SYSTEM-1/8 — the same DSP family as the TR-8's second processor (`BSSESC2`) |
| R3 | [`andrdobr666/tr8-samples`](https://github.com/andrdobr666/tr8-samples) | plays user WAV files as TR-8 instrument tones; identified which tone of each instrument is a PCM sample and the code that plays it on both processors |
| R4 | [TR-8 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html) (synth-diy mailing list, June 2015) | the reported chip identities (two ESC2, `IS42S16160D` SDRAM, `MX25L3206E` SPI flash) — cited as reported |
| R5 | [CDM, "AIRA Secrets"](https://cdm.link/aira-secrets-get-midi-control-sequence-externally-download-free-ableton-m4l-patches/) + the community Max for Live devices | establish that the public AIRA "control" is ordinary **CC**, and that Roland shipped the AIRA line without MIDI documentation — context for why the SysEx surface is undocumented |
