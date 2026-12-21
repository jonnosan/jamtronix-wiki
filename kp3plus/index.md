# KP3+

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | KAOSS PAD KP3+ |
| I3 | Firmware studied | System Updater **1.04** (8 July 2016, the last release) — the `KORG SYSTEM FILE` VSB image read in full. Addresses are for build 1.04 |
| I4 | Units examined | the documented dumps were captured and validated on a unit (15 December 2026); the undocumented service protocol was **not** sent to any unit |
| I5 | Findings as of | 17 December 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the dump/request/status set and the CC/note control map; the firmware's own validation table confirms the documented receive set is the whole of it | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | a channel-independent `F0 42 21 … 7F` service protocol — a DSP load/reset channel and a two-stage effect-parameter editor — write-only over MIDI; and the reports the factory test program sends; all code-read | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | H8S/2215 control CPU + a TMS320VC5501 DSP, from the code (no schematic) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the `KORG SYSTEM FILE` VSB container, a plain public updater, the DSP program streamed from the H8S flash at boot, 17 power-on button combinations | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the `.p3a` all-data file and the SysEx dump-payload maps | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete: every menu, page and power-on combination in the code, with the factory test program; nothing watched on a unit | [menu-map.md](menu-map.md) |

## Main findings

- **A factory test program, opened by buttons held at power-on.** 17 combinations are in the code, and the owner's manual
  and updater document two. The others open 16 tests, a pad calibration, the version number and a page that writes the
  factory defaults. Korg's [KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) documents much the same for the older KP3. [code]
- **An undocumented, channel-independent service protocol**: `F0 42 21 … 7F <sub> …` (the maker's documented header is
  `F0 42 3g 00 01 1A`, channel-matched). It carries five sub-commands that **load and reset the second-processor DSP
  over its host port** and a **two-stage effect-parameter editor**. The whole protocol is **write-only over MIDI** —
  no handler on it reaches any MIDI-out path — so it loads the DSP but cannot read it back out over MIDI. [code]
- **`0x72` is a single-parameter editor** the documented protocol has no message for: a `GROUP ITEM VALUE` selector
  plus a 14-bit data value, validated at three levels, that writes a RAM shadow and posts a mailbox message to the
  DSP. [code; what each item *is* is inferred]
- **`0x71` sets a 21-bit address then streams data to external memory at `0x200000`** — a host-port window with a
  reset line and a ready flag, i.e. a DSP access channel tunnelled over MIDI. [code; the host-port identity inferred]
- **The documented receive path is complete**: the firmware looks up incoming function codes in a validation table
  that holds exactly the eight documented codes and nothing else. [code]
- The pad, level, FX depth, HOLD and the eight program buttons are reachable by plain **Control Change**, so basic
  remote control needs no SysEx. [documented; dumps validated on a unit, measured (15 December 2026)]
- **No remote front panel over MIDI**: the pad-LED display is not exposed to the host, and no message injects a key
  press; the only host-readable text is *stored* data returned by the documented dumps. [code]

Provenance tags are explained in the [top-level README](../README.md#provenance).

## Sources

[sources.md](sources.md).


# KP3+: documented MIDI implementation

What the maker documents, restated in our own words. The last section records where the firmware was found to
differ from or complete the documents.

## Sources

Korg's KP3+ owner's manual and the separate KP3+ MIDI implementation document (both linked in [sources.md](sources.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | SysEx header | `F0 42 3g 00 01 1A` — `42` Korg, `3g` the format ID with *g* = the global MIDI channel, `00 01 1A` the KP3+ model ID, then a one-byte function code, data, `F7` | documented |
| C2 | Packing | data is sent 7 bytes into 8: the first byte of each group carries the seven high bits of the next seven data bytes, least-significant first | documented |
| C3 | Channels | one global MIDI channel (1–16), set in the panel's MESSAGE menu | documented |

## Messages

**Function codes** (the one byte after the header):

| ID | Code | Direction | Function | Tag |
|---|---|---|---|---|
| F1 | `0E` | received | Global Data Dump Request | documented |
| F2 | `1C` | received | 1 Program Memory Data Dump Request | documented |
| F3 | `1E` | received | Sample Data Dump Request | documented |
| F4 | `27` | both | Sample Receive Ready (handshake) | documented |
| F5 | `4C` | both | 1 Program Memory Data Dump | documented |
| F6 | `4E` | both | Sample Header Data Dump | documented |
| F7 | `4F` | both | Sample Data Dump | documented |
| F8 | `51` | both | Global Data Dump | documented |
| F9 | `21` | transmitted | Write Completed | documented |
| F10 | `22` | transmitted | Write Error | documented |
| F11 | `28` | transmitted | Irregular Mode Error | documented |
| F12 | `29` | transmitted | Irregular Condition Error | documented |

Eight codes are recognised on receive (`0E 1C 1E 27 4C 4E 4F 51`); nine are transmitted (`21 22 28 29 27 4C 4E 4F 51`).
The whole surface is request-a-dump / send-a-dump plus status replies — there is **no documented parameter-change
message**. Samples move in both directions (`1E` request → `4E` header + `4F` data, with `27` as the handshake);
the dump payload layouts are in [file-formats.md](file-formats.md).

**Control Change and notes** (normal mode; sent and received, editable in the panel's MESSAGE menu):

| ID | Control | Message | Tag |
|---|---|---|---|
| M1 | Touch pad X / Y | CC 12 / CC 13 | documented |
| M2 | Touch pad on/off | CC 92 | documented |
| M3 | LEVEL slider (gate time) | CC 93 | documented |
| M4 | FX DEPTH knob | CC 94 | documented |
| M5 | HOLD button | CC 95 | documented |
| M6 | Sample bank A / B / C / D | note 36 / 37 / 38 / 39 | documented |
| M7 | PROGRAM/BPM knob | program change + bank select; and MIDI clock when the clock source is Internal | documented |

**External Control mode** (a panel mode that turns the unit into a controller) reassigns these: pad X/Y to CC 70/71,
the half-axis and diagonal to CC 72–76, the eight MEMORY buttons to CC 49–56, with the pad on/off, knob, slider and
HOLD as above. [documented]

**Device Inquiry**: the unit answers the universal `F0 7E <dev> 06 01 F7` with a reply carrying manufacturer `42`,
family bytes `1A 01` (matching the `00 01 1A` model ID) and a revision field; `dev` is the global channel less one. [documented; the responder is at `0x3EEA` in the code]

## Where the unit differs from the documents

| ID | Finding | Tag |
|---|---|---|
| W1 | The incoming function code is looked up in a validation table that holds **exactly the eight documented receive codes**, high-bit-terminated; nothing else is accepted on the documented header. So the documented receive path is complete, not merely all we happened to try. (`0x41DA` dispatch, table at `0x41FA`.) | code |
| W2 | The dump sizes match the document's predictions, confirmed on a unit: the Global dump returns 301 wire bytes (7 header + 293 packed + `F7`; the 293 unpack to 256), each Program Memory dump 812 bytes, and a Sample Header dump 19 wire bytes (16 unpacked). | measured (15 December 2026) |
| W3 | With no samples loaded, a Sample Header dump reports no sample and the `27` handshake then yields no `4F` — the documented empty-bank behaviour. | measured (15 December 2026) |


# KP3+: undocumented MIDI

Everything the firmware accepts that no maker's document for this device describes. All of it is **read from the
code**; nothing on this path was sent to a unit.

## Summary

Alongside the documented header `F0 42 3g 00 01 1A` (channel-matched), the receive parser accepts three header
shapes the maker never documents, the most interesting of which is **channel-independent**:

```
F0 42 3g 00 01 1A <fn> … F7     documented
F0 42 3g 72       <fn> … F7     short form, still channel-matched
F0 42 21 00 01 1A 7F <sub> … F7 channel-independent
F0 42 21 72       7F <sub> … F7 short form and channel-independent
```

The `0x21` third byte takes a **separate handler** (`0x122D6`) that never checks the MIDI channel — the shape of a
service/editor path, not an ordinary musical one. It requires a `0x7F` lead byte, then one of **five sub-commands**.
Together they are a **DSP access channel tunnelled over MIDI**: they load and reset a second processor and set its
parameters. **The whole path is write-only over MIDI** — none of its handlers reaches a MIDI-out path — so it can
drive the DSP but cannot read anything back out over MIDI.

## Messages

**Service sub-commands** (after `F0 42 21 … 7F`):

| ID | Sub | Payload | Function | Tag |
|---|---|---|---|---|
| U1 | `0x59` | variable | sub-dispatcher: on its first 16-bit word, a DSP-mailbox write of a 3- or 4-word message (via `0x2776`) | code |
| U2 | `0x70` | 6 bytes | DSP reset-and-handshake: pulse a line, wait on a ready flag, then act (`0x002FD8`) | code |
| U3 | `0x71` | 3 bytes + stream | set a 21-bit address, then stream data to it with autoincrement — the writes land at external `0x200000`+ | code |
| U4 | `0x72` | 6 bytes | the effect-parameter editor, below (`0x00C774`) | code |
| U5 | `0x73` | 8 bytes | copy the payload into four parallel RAM tables, indexed by its first byte (`0x00C964`) | code |

**The `0x72` parameter editor.** The 6-byte payload is `GROUP ITEM VALUE DATA_MSB DATA_LSB <unused>`; the two data
bytes combine to a 14-bit value `(DATA_MSB << 7) | DATA_LSB`.

| ID | Field | Role | Tag |
|---|---|---|---|
| E1 | GROUP (byte 0) | one of five dispatch paths at `0x00C774` (groups 0–4 are the parameter path; 5–9, ≥0x0A and 0x0F branch elsewhere) | code |
| E2 | ITEM (byte 1) | a parameter category: non-zero and below 0x28, sized by a per-item exclusive-maximum table at `0x27C94`; 33 of the 40 slots are live (1–30, 35, 37, 39) | code |
| E3 | VALUE (byte 2) | the sub-parameter, bounded by that item's maximum; it indexes a per-item pointer table at `0x27B14` whose entries (in `0x031904`+) point in turn to a per-value routine (near `0x12882`) | code |
| E4 | DATA (bytes 3–4) | the 14-bit value written: each routine masks it, stores it in a RAM shadow and posts a mailbox message to the DSP | code |

So `0x72` is the single-parameter write the documented protocol lacks: a bounded `group → item → value → routine`
dispatch targeting the DSP. What each item and value *mean* as a named effect parameter is **inferred**, not read.

**The DSP host port.** `0x71` and the `0x59` mailbox writers drive a small window of 16-bit register pairs at
external `0x200000`–`0x200006` as address / data (with autoincrement) / control, with a reset line and a ready
flag — the signature of a host-port interface to the TMS320VC5501 DSP (see [hardware.md](hardware.md)). The
firmware *can* read that window back internally (`0x20000A`), but no code on the `0x21` service path transmits, so
the read-back is not exposed over MIDI.

**What the factory test program sends.** With the [test program](menu-map.md#the-factory-test-program) running, the unit reports on its serial MIDI port (the MIDI OUT
socket, inferred), with a third header, `F0 42 22 00 01 1A`. The messages are sent from `0xE20A`–`0xE2A4`:

| ID | Message | When | Tag |
|---|---|---|---|
| R1 | `F0 42 22 00 01 1A 6E nn F7` | one of tests 0–7 starts (those that check the unit by itself); `nn` = the test plus 1 | code |
| R2 | `F0 42 22 00 01 1A 6F nn F7` | one of tests 8 and up starts (those that need a person); `nn` = the test less 7 | code |
| R3 | `F0 42 22 00 01 1A 6D ss F7` | a step inside the test | code |
| R4 | `F0 42 22 00 01 1A 6C ss rr F7` | a step's result | code |

The code also holds a receive routine for this header (`0xE0E2`), but nothing found in this version calls it, so the tests
can't be started over MIDI as far as the code shows.

## How it was found

Read from the 1.04 image with Ghidra (the H8S processor module) and confirmed against the raw disassembly. The
receive state machine is at `0x0400A`; it installs the `0x122D6` handler directly for the `0x21` header. That the
path is **write-only** is a call-graph result: from the five sub-handlers and every routine they reach, none calls
any of the firmware's three MIDI-out enqueue routines (`0x3EEA`, `0x3F42`, `0x3F70`).

**Hazard.** `0x71` and the `0x59` mailbox writers put data into a second processor's memory from outside the box
with no channel check; a wrong address is not a wrong parameter. Nothing here has been sent to a unit.

## Open questions

- What each `0x72` item and value *is* as an effect parameter (the records they reach are not yet interpreted).
- How the SD card attaches (it is on none of the external memory areas, so probably a serial interface).
- On-unit confirmation of the whole service path — untried by design, given the hazard.


# KP3+: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Control CPU | Renesas H8S/2215 (`HD64F2215`), big-endian, running in advanced (24-bit) mode | code (behaviour); part reported |
| H2 | On-chip flash | 256 KB — the whole of this image | code |
| H3 | On-chip RAM | 16 KB (`0xFFB000`–`0xFFEFC0`, cleared at reset) | code |
| H4 | DSP | TI TMS320VC5501, the audio engine, reached over a host-port window in the H8S address space | reported (part); code (the interface) |
| H5 | Display | an 8×8 grid of pad LEDs, driven from a RAM framebuffer by a scan routine writing external latches | code |
| H6 | Storage | an SD/SDHC card over a FAT filesystem | code |
| H7 | Ports | 5-pin DIN MIDI IN/OUT and a USB-B port carrying the same MIDI, plus SD-card mass storage in USB mode | documented |

The division of labour: the H8S is the **control** processor (panel, MIDI, SD, USB); the audio runs on the DSP,
whose program the H8S loads over the host port (see [boot-and-firmware.md](boot-and-firmware.md)).

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | `HD64F2215` (H8S/2215) | control CPU; this firmware is its on-chip flash | `0x000000`+ | code |
| C2 | TMS320VC5501 | audio DSP | host port at external `0x200000` | reported / inferred |

## Memory map

The H8S in advanced mode divides its 24-bit space into eight 2 MB bus areas. Addresses are read from the code
(the reset/startup routine and the access helpers); the external devices' identities are inferred from how the
code drives them.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x000000`–`0x03FFFF` | on-chip flash, 256 KB (vector table at 0, reset entry `0x210`; a shared default handler at `0x1a8`) | code |
| M2 | a 16-byte window at `0x200000` | **DSP host port** — 16-bit register pairs: control, data (with autoincrement at `0x200002`), address (`0x200004`/`0x200006`), and a read-back/status pair at `0x20000A`/`0x20000E` | code (writes/reads); DSP identity inferred |
| M3 | `0x400000` and `0x600000` | the front-panel LED/button matrix — a data latch and a select strobe, cycled by the scan routine | inferred |
| M4 | `0xC00000`+ | a USB device controller (64-byte FIFOs and control/status registers around `0xC00080`) | inferred |
| M5 | `0xFFB000`–`0xFFEFC0` | on-chip RAM, 16 KB, zeroed at reset | code |
| M6 | `0xFFFDxx`–`0xFFFFxx` | on-chip I/O registers (reached by the `:16`/`:8` absolute modes); the bus controller's wait-control register is at `0xFFFED2` | code |

The SD card is reached through none of the parallel bus areas (there is no absolute access to the unused areas),
so it is most likely on a serial interface — not yet pinned.

## Sources

No schematic or service manual for the KP3+ was found; the memory map is from the firmware. The H8S/2215 and TMS320VC5501 part names are **reported** (the KP3+ is reported to share the mainboard of the closely related KP3, whose parts these are); the firmware's behaviour is consistent with them.


# KP3+: boot and firmware

## Firmware images

The update ships as a **`KORG SYSTEM FILE`** (a `.VSB` file inside the updater), and the device's own update
function writes its payload to the on-chip flash.

| ID | Field | Value | Tag |
|---|---|---|---|
| B1 | Container | 256-byte ASCII header, then the payload | code |
| B2 | Header | the magic `KORG SYSTEM FILE`, a product name, `SYSTEM`, a version field (`00 00 01 04` for 1.04) and the three-byte model ID `00 01 1A` (the same bytes as the SysEx header) | code |
| B3 | Payload | 256 KB — the H8S on-chip flash, vectors at offset 0, code from `0x210`; **not encrypted or compressed** | measured (entropy ≈ 6.9 bits/byte); code |

## Boot sequence

From reset (`0x210`) the startup code writes the on-chip I/O registers, configures the bus controller (a write to
the wait-control register `0xFFFED2`), and clears on-chip RAM from `0xFFB000` to `0xFFEFC0` — a `0x3FC0` span that
matches the part's 16 KB of RAM. [code]

**The DSP program lives in this H8S flash and is streamed to the DSP over the host port at boot** — not from a
separate flash or the SD card. The `0x71` MIDI service command (see [midi-undocumented.md](midi-undocumented.md))
exposes the same host-port load mechanism. [code; the host-port identity inferred]

## Buttons held at power-on

Early in the start-up (`0x0E40`) the firmware reads all the buttons and looks the pattern up in a table at `0x1E7A`: a tag
and three bytes, one bit per button, 0 = pressed. The pattern must match exactly; the power button and the CONNECTION
switch are left out. With no match the unit starts normally. [code]

| ID | Held | What it opens | Tag |
|---|---|---|---|
| P1 | SAMPLING + SAMPLE BANK C + D | the update loader at `0x334`, display "IPL" | documented (the updater's ReadMe); code |
| P2 | SHIFT | the auto power-off setting | documented (owner's manual); code |
| P3 | TAP/RANGE + PROGRAM MEMORY 1 to 7 | the factory test program at `0xDA1A`, with seven choices of where it starts and what it leaves out; nothing happens until CONNECTION is at SEND | code |
| P4 | TAP/RANGE + SAMPLING | the system version, with CONNECTION at SEND | code |
| P5 | PROGRAM MEMORY 1 + 2 + SAMPLING | "PrLd": SAMPLE BANK D **writes the factory defaults**, including a standard touch pad calibration; C leaves without | code |
| P6 | TAP/RANGE + PROGRAM MEMORY 8 | checks the touch pad's calibration, stores nothing | code |
| P7 | PROGRAM MEMORY 7 + 8 + SAMPLING | calibrates the touch pad **and stores it** | code |
| P8 | AUTO BPM + SAMPLING | the same, then shows the four values | code |
| P9 | PROGRAM MEMORY 1 | a test of the DSP's memory; ends only at power-off | code |
| P10 | PROGRAM MEMORY 2 | a program for the DSP that shows "thru"; ends only at power-off | code |
| P11 | HOLD + SAMPLE BANK A + B | LED patterns | code |

What each page shows, its keys and the list of tests are in [menu-map.md](menu-map.md). Korg's
[KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) lists P1, P3, P4, P5 and P7 for the older KP3.

## Firmware update

The update is a plain public download from the maker (no form, no login); the Windows updater sends the `.VSB`
payload to the unit, which writes it to flash. The image carries no CRC or signature field of its own, but its 16-bit words add up to zero, and test 2 of the factory
test program checks that. [code / documented]

## Open questions

- What the power-on combinations look like on a unit; none has been tried.
- The exact SD-card interface and its command path.


# KP3+: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](boot-and-firmware.md); the SysEx dump payloads are in
[midi-documented.md](midi-documented.md). This file is the data once it is off the card.

## Storage

| ID | Medium | How reached | Tag |
|---|---|---|---|
| S1 | SD / SDHC card | a FAT filesystem driver in the firmware (FAT12/16/32) | code |

The device has **no factory sample or preset content** to extract: the four sample banks start empty and are
filled by sampling the input or loading from the card, and the "program memories" are user snapshots. There is
therefore nothing factory to read out of a KP3+ over MIDI.

## Formats

**The `.p3a` all-data file.** The card's whole-unit save. Its structure is documented by the open-source parser
[JoseJX/KaossPad](https://github.com/JoseJX/KaossPad): 512-byte blocks padded with `0xFF`, a `KP3F` magic, then
`GLOB`, `PROG` and `SMPL` chunks, with sample audio as raw 48 kHz 16-bit stereo big-endian PCM. [reported]

The maker's MIDI implementation document gives the matching field maps, which tie the `.p3a` chunks to the SysEx
dump payloads (full tables: [midi-documented.md](midi-documented.md)):

| ID | Chunk / dump | Map | Size | Tag |
|---|---|---|---|---|
| F1 | `GLOB` / Global Data dump | global settings; the BPM is a 16-bit field at bytes 18–19 (200–3000 = 20.0–300.0 BPM) and the pad-LED screen-saver text is ten ASCII bytes at 2–11 | 256 bytes | documented |
| F2 | `PROG` / Program Memory dump | one of the eight program-memory snapshots | 702 bytes | documented |
| F3 | `SMPL` / Sample Header dump | a sample bank's header (the sample's DSP address and length; zero = empty) | 16 bytes | documented |

The equivalence of the `GLOB` chunk and the Global Data dump payload is **inferred** (the dump payload is proven;
matching it to a real `.p3a` from a card is not yet done). The sample audio format is **reported** (from the parser
above). "Not decoded": the per-sample flags in a `.p3a` sample chunk (one-shot vs loop, beats, original BPM).


# KP3+: menu map

The KP3+ shows its state on a **four-character display**, on the button LEDs, and as text scrolling over the 8×8 LEDs of the
touch pad. In normal use SHIFT and a PROGRAM MEMORY button opens one of eight menus, SHIFT and a SAMPLE BANK button opens
that sample's settings, and **SHIFT alone is the way out** of all of them, without saving. Buttons held at power-on open
a factory test program that the owner's manual doesn't mention; some of those pages overwrite your settings (H1, H2).

From Korg's [owner's manual](https://cdn.korg.com/us/support/download/files/f122899da1fd3f0c176b6936f161aa54.pdf) and the code of system version **1.04**. Every menu, page and power-on combination in the code is
here. **Nothing on this page has been watched on a unit.** The format is explained in
[the template](../TEMPLATE/menu-map.md).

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
| S31 | `service.update` | "IPL" | power-on: SAMPLING+SAMPLE BANK C+SAMPLE BANK D | nothing; waits for Korg's updater over USB | documented; code |
| S32 | `service.tests` | the name of a test or of the control to move; "Er" and two digits after a failure. Nothing happens until CONNECTION is at SEND | power-on: TAP/RANGE+4 | the factory test program, see below | code |
| S33 | `service.version` | the system version, "1.04", once CONNECTION is at SEND | power-on: TAP/RANGE+SAMPLING | nothing | code |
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
| M69 | `off` | power-on: SAMPLING+SAMPLE BANK C+SAMPLE BANK D | `service.update` | | none | documented; code |
| M70 | `off` | power-on: TAP/RANGE+4 | `service.tests` | CONNECTION=SEND. From test 0; 1, 2, 3, 5, 6 or 7 in place of 4: see V1–V7 | none | code |
| M71 | `service.tests` | SAMPLE BANK D | same | the next test, up to 15. C: the start of this test, or from there the previous one, but not back below 8. B or TAP/RANGE: the next step. A: the previous step. Some tests ignore B and TAP/RANGE; the button test and tests 14 and 15 ignore all of these | none | code |
| M72 | `service.tests` | TAP/RANGE after "Er" | same | tries again; SAMPLE BANK A+TAP/RANGE goes on to the next test | none | code |
| M73 | `service.tests` | SAMPLE BANK A+TAP/RANGE at "PrLd" | `play.*` | CONNECTION=DIRECT. **Writes the factory defaults**, then restarts | none | code |
| M74 | `off` | power-on: TAP/RANGE+SAMPLING | `service.version` | CONNECTION=SEND | none | code |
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
| H8 | `service.update` | Korg's updater rewrites the firmware from here; switching off during that can leave the unit without any. Leaving before the updater is run hasn't been tried | documented; inferred |
| H9 | M62 | leaving while the computer is still writing can damage the files on the card | documented |

## Remote navigation

**No.** No message presses a button, opens a menu or reads the display [code]. What a script can do:

| ID | What | How | Tag |
|---|---|---|---|
| N1 | Choose a program | bank select and program change on the global channel, if the filter allows it. It picks the **effect program**, not one of the eight memories | documented; code |
| N2 | Play the pad, HOLD, FX DEPTH, LEVEL and the sample banks | the controllers and notes in the Panel table, if they haven't been changed | documented |
| N3 | Read and write the settings of the menus 4, 5 and 6 without opening them | the global data dump, see [midi-documented.md](midi-documented.md) | documented; measured 15 Dec 2026 (reading) |
| N4 | Read and write the eight memories | the program memory dump, the same page | documented; measured 15 Dec 2026 (reading) |
| N5 | Follow the factory tests | in `service.tests` the unit reports each test and result on MIDI OUT, see [midi-undocumented.md](midi-undocumented.md) | code |
| N6 | Where is it? | not answered, but a dump request fails with "irregular mode" (`28`) in USB mode and "irregular condition" (`29`) while sampling | documented |

**When lost, by hand:** press SHIFT. If nothing happens, wait until the card has finished, then switch off and on.

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been watched on a unit: least of all the power-on combinations and what each test shows |
| Q2 | After a format, whether TAP/RANGE goes back to the list, as the manual says; in the code only SHIFT works on "End " |
| Q3 | When exactly a bank's old sample is lost (H6) |


# KP3+: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | [KP3+ owner's manual](https://www.korg.com/us/support/download/manual/0/124/1951/) | Korg | korg.com support | the panel, the CC/note control map, the MIDI channel, sampling and the card files |
| D2 | [KP3+ MIDI implementation](https://www.korg.com/us/support/download/manual/0/124/2687/) | Korg (text) | korg.com support | the SysEx header and function codes, the 7-into-8 packing, and the TABLE 1/2/3 dump-payload maps |
| D3 | KP3+ Editor owner's manual | Korg (Win XP–8 / OS X era) | a dealer mirror | the librarian's receive/transmit model (whole dumps on an explicit press; no live parameter change) |

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| FW1 | System Updater **1.04** (8 July 2016) — the `KORG SYSTEM FILE` payload | 262,144 bytes (payload; the `.VSB` file is 262,400) | `1556b6f9a718393a95eef3d7dc39defd1c9f6e2afaaf244f84c62d3765e0913b` | [the maker's updater download](https://cdn.korg.com/us/support/download/files/095b12496981eb697337566553876bfd.zip) |

This is a maker-issued update file; the hash is of the extracted payload so you can check your own. The decoded
image is **never** stored in this repo.

## Tools

- Ghidra with the H8 processor module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) on
  the raw payload (big-endian, advanced mode, base `0x0`, entry `0x210`).
- A multi-target `objdump` for per-function cross-checks against the raw bytes.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| PA1 | [JoseJX/KaossPad](https://github.com/JoseJX/KaossPad) | a C parser for the `.p3a` all-data card file: the `KP3F`/`GLOB`/`PROG`/`SMPL` block structure and the raw 48 kHz 16-bit stereo sample audio (it maps the samples and leaves the settings fields open) |
| PA2 | [Korg KP3 service manual](https://www.manualslib.com/manual/1061558/Korg-Kp3.html?page=7) | the older KP3: its power-on combinations, the test program with its error codes and cables, the preset load and the pad calibration; the same scheme as in the KP3+, with differences |
