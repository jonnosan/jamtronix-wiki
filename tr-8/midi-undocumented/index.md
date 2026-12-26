# Roland TR-8: undocumented MIDI

The TR-8's MIDI implementation chart marks SysEx **not transmitted and not received**. The v1.61 firmware has SysEx
paths all the same — on **both** of its processors. This file describes them as read from the v1.61 image.
Rows tagged *measured* were tried on one unit over 5-pin DIN; nothing was tried over USB. Items confirmed on hardware by
[yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) are tagged *reported*.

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
| U2 | `F0 7E 7F 06 01 F7` (device `7F` or `10`) | identity | Universal Identity Request → reply (below) | code; measured 17 Dec 2026; reported |
| U3 | `F0 41 10 00 00 7D cmd … sum F7` | Roland DT1/RQ1 | address get/set, nearly empty, with one live range (below) | code |

### Second-processor dispatch

| ID | Incoming | Handler | What it is | Tag |
|---|---|---|---|---|
| U4 | `F0 41 10 3C cmd <addr> <data> sum F7` | DSP task | Roland model-`3C` memory read/write into the audio DSP (below) | code |

### The identity reply (U2)

| ID | Item | Value | Tag |
|---|---|---|---|
| E1 | Request | `F0 7E 7F 06 01 F7` (the Universal Non-Realtime Identity Request; device id `7F` or `10`) | code |
| E2 | Reply | `F0 7E 10 06 02 41 7D 02 00 00 00 03 01 00 F7` | code; measured 17 Dec 2026 (over 5-pin DIN, byte for byte) |
| E3 | Fields | manufacturer `41` (Roland), device family `7D 02`, family member / model `00 00`, version `00 03 01 00` | code |
| E4 | How built | the reply is a fixed 15-byte template in the image, with one byte overwritten to `0x7D` before sending, so it does not tell which firmware a unit runs | code |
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
| C5 | on a unit | `cc` `00`, `01` and `02`, sent while stopped and again after `FA`, over 5-pin DIN: no reply and no change in the unit's own clock (121 BPM). The unit did not follow plain MIDI clock at 90 BPM either, so its clock source was probably not AUTO; no result either way. Whether `FA` started it was not watched; it sent no notes | measured 17 Dec 2026 |

So this is an undocumented way for a host to start/stop and sync the TR-8's own transport over SysEx. The per-value
meaning of the parameters it reads on `cc=00` is not yet decoded, and the one try on a unit (C5) gave no result [open].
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
| D1a | Read request | `F0 41 10 3C 11 <address: 4 bytes of 7 bits> <size: 4 bytes of 7 bits> <sum> F7`, sum = `0x80 −` (the address and size bytes added, `& 0x7F`). **Address and size count nibbles** (two per byte); the address must be a multiple of 8 and the size is 8 to 64 (more is cut to 64, so 32 bytes a reply) | code |
| D1b | Addresses accepted | byte offsets 0–`0x9FF`, `0x1000`–`0x9FFF`, and from the bases `0x40000` and `0x60000` (the second not at its first byte): +0–`0xFFF`, +`0x4000`–`0x8BFF`, +`0x9000`–`0x9BFF`, +`0xC000`–`0xCFFF`, +`0xE000`–`0xF7FF`, +`0x10000`–`0x17FFF` | code |
| D2 | Data packing | each data byte is sent as **two 4-bit nibbles** (high nibble first), two wire bytes per byte, with a trailing checksum | code |
| D3 | Read (RQ1) | the handler reads memory at the requested address/length and **transmits it back** in the same `3C` frame — a genuine dump reply | code |
| D4 | Write (DT1) | stages a DSP program image and commits it; a mode byte at a command address selects allocate / commit-to-DSP / free | code |
| D5 | Address space | the address maps (via a word-index remap and a region classifier) only into the **ESC2 audio-DSP program and coefficient memory** (separate program and coefficient/delay regions for the two cores); addresses outside those regions are rejected, and reads come from the DSP's live memory aperture. It does **not** reach kit / pattern / sequencer state | code; inferred (that the aperture is the DSP's own RAM) |
| D6 | When active | the handler is registered in the normal running modes — it is up whenever the TR-8 is running, not only in an editor or update mode | code |
| D7 | What it is | in effect a **DSP program/coefficient loader with read-back** — the same class of channel the SYSTEM-1/8 "plug-out" work ([enorrmann/roland-plugout-reveng](https://github.com/enorrmann/roland-plugout-reveng)) documents for this DSP family | code; inferred |
| D8 | Reach | **no reply over 5-pin DIN** on a unit: `F0 41 10 3C 11 00 22 00 00 00 00 00 08 56 F7` three times, then 16 addresses across every range in D1b with device ids `10` and `7F`, all silent, while the Identity Request answered on the same port before and after. Not tried over USB; whether it answers there, or is gated some other way, is open | measured 17 Dec 2026 |

## How it was found

- The v1.61 modules were extracted from `TR8_UPD.BIN` (LZSS, byte-sum verified) and disassembled as ARM Thumb-2 at
  their run address `0x60000000`, then decompiled with Ghidra [code].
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
| Q1 | The `00 20 7F` sub-handlers: the exact parameters `cc=00` reads and the echo it emits; on a unit, a try with the clock source set to AUTO (C5) |
| Q3 | On a unit: read the installed firmware version (it may not be v1.61; the identity reply can't tell, E4) |
| Q4 | Whether the model-`3C` DSP channel answers over USB (it is silent on 5-pin DIN, D8), and the detail of its DSP region map |
| Q5 | Whether any stock SysEx reads the display or injects a panel key (the *remote-panel* pair); none found — the TR-8 has no character display, and the only readable channel found is the `3C` DSP memory dump |
