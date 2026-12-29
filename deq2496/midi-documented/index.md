# Behringer DEQ2496: documented MIDI implementation

What Behringer documents, restated in our own words. The last section says where the unit and its firmware differ.

## Sources

The user manual's MIDI chart and UTILITY page description, and Behringer's separate "DEQ2496 MIDI SysEx
Implementation" document, V1.4 (January 2004), which Behringer no longer publishes (details in
[sources.md](https://wiki.jamtronix.com/deq2496/sources/index.md)). The document was written for V1 hardware; its protocol holds for V2 [code; measured 15 Dec 2026],
its firmware-transfer section does not (see [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Frame | `F0 00 20 32 <device> <model> <command> <data> F7`; all data bytes 7-bit | documented |
| C2 | Manufacturer | `00 20 32` (Behringer) | documented |
| C3 | Model | `12` (DEQ2496) | documented |
| C4 | Device | 0–126, `7F` = any | documented |
| C5 | Channel | one channel for receive and send, set on UTILITY page 2; MIDI OFF there ignores all MIDI; sending and receiving CC, program change and SysEx each switch separately | documented |
| C6 | Two-byte values | 7-bit high byte then 7-bit low byte | documented |
| C7 | Parameter address | module (0–12), channel mode (0 dual mono, 1 stereo link), offset; the document's table gives every module's offsets, ranges and units | documented |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | SysEx `01` | identify; answered `02` + an ASCII product and version string | SysEx document | documented; measured 15 Dec 2026 (`DEQ2496 V 2.5`) |
| M2 | SysEx `20` | write one preset (1–64) or, with preset 0, the edit buffer: preset number, 14-bit length, data | SysEx document | documented; measured 15 Dec 2026 (a store to preset 1) |
| M3 | SysEx `21` | write one module of a preset | SysEx document | documented |
| M4 | SysEx `22` | write one value: module, channel mode, offset, length (1 or 2), value | SysEx document | documented; measured 15 Dec 2026 |
| M5 | SysEx `24` | set the MIDI channel | SysEx document | documented |
| M6 | SysEx `34` / `35` | firmware block transfer and its acknowledgement | SysEx document | documented (V1 format; see [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md)) |
| M7 | SysEx `60` | request a preset (1–64) or the edit buffer (0); answered `20` | SysEx document | documented; measured 15 Dec 2026 |
| M8 | SysEx `61` | request one module of a preset; answered `21` | SysEx document | documented |
| M9 | SysEx `76` | request a screen dump; answered `36`: 80 rows of 46 seven-bit groups, one bit per pixel | SysEx document | documented; measured 15 Dec 2026 |
| M10 | CC 1–31 / 33–63 (DIRECT mode) | graphic EQ bands 20 Hz–20 kHz, left / right; value 0–60 | chart | documented; measured 15 Dec 2026 |
| M11 | NRPN (NRPN mode): CC 99, 98, 6, 38, 96, 97 | any module value, plus increment and decrement | chart | documented; see D6 |
| M12 | Program change | 1–64 recall a user preset, 0 the read-only initial data | chart | documented |
| M13 | Module 127, offset 0 | select which menu the panel shows (0–12) | SysEx document | documented; measured 15 Dec 2026 |
| M14 | Offset 127 in modules 2, 4, 5, 9, 12 | "switch" entries the document names but does not explain | SysEx document | documented; explained in [midi-undocumented.md](https://wiki.jamtronix.com/deq2496/midi-undocumented/index.md) |
| M15 | Clock, transport, SPP, notes | not used | chart | documented |

## Where the unit differs from the documents

| ID | The document | The firmware and the unit | Tag |
|---|---|---|---|
| D1 | replies carry device `00` | replies carry **the unit's MIDI channel (0–15)**; the device byte the unit accepts is that same channel or `7F` | code; measured 15 Dec 2026 |
| D2 | model `12` | model `7F` is also accepted, as a wildcard | code |
| D3 | `24` sets channel 0–15 | larger values are stored too, after which the unit sends no SysEx at all (its reply header is suppressed above 15) | code |
| D4 | `22` writes a value | **ignored without a word unless the channel-mode byte matches the unit's current mode** | code; measured 15 Dec 2026 |
| D5 | replies need SEND SYSEX | replies to `01`, `60`, `61` and `76` need only MIDI ON and RECEIVE SYSEX; SEND SYSEX gates the unit's own messages (the `22` echo of a panel edit, the streams) | code; measured 15 Dec 2026 |
| D6 | NRPN: CC 6 = module, CC 38 = offset | **CC 99 = module, CC 98 = offset, CC 6 = value high, CC 38 = value low, and CC 38 commits the write**; CC 6 alone does nothing. NRPN carries no channel mode | code |
| D7 | GEQ CCs 0–60 | **inverted**: stored value = 60 − CC value, so 0 = −15 dB, 30 = 0 dB, 60 = +15 dB; values above 60 are ignored. In stereo link, CC 1–31 set both sides and **CC 33–63 set the right side alone** | code; measured 15 Dec 2026 |
| D8 | the screen dump | the reply is the full 80 × 46 groups (3,688-byte message) on 2.5 | code; measured 15 Dec 2026 |
| D9 | `34`/`35` transfer flash blocks (boot loader, application, presets, configuration); the document doesn't say whether the running unit takes them | the running application, not only the boot loader, accepts `34` and writes flash | documented; code |
| D10 | preset requests | an empty preset slot gets no reply at all | code; measured 15 Dec 2026 |
| D11 | UTIL (module 8) offsets 3–11 set MIDI on/off, channel, send/receive switches and CC mode | over MIDI these writes are ignored; only page, contrast and the message-box switch are taken | code; measured 15 Dec 2026 |
