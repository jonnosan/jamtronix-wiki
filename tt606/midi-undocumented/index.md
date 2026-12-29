# TT-606: undocumented MIDI (the backup and restore protocol)

Cyclone document that SysEx carries backups, restores and updates, but not the format. This is the protocol as
captured from Cyclone Studio 2.0 talking to a TT-606 through a logging relay, then reimplemented and run against the
unit. The framing, 6-bit packing and pattern bit map were first decoded by
[rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools) (MIT) [reported]; every row below was confirmed
on a unit [measured 22 Nov 2026] unless tagged otherwise.

> **Backups carry the unit's serial number** in every packet, and a restore is checked against it. Never publish
> or share a backup file. Nothing in this repo contains one.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | Framing `F0 00 01 7A <product> <cmd> <packed payload> F7`; the TT-606's product byte is `08` | measured 22 Nov 2026; reported (first decoded by [rezosdrum-tools](https://github.com/baskooiker/rezosdrum-tools)) |
| X2 | A backup can be **requested** directly, with no Cyclone Studio, after a connect sequence | measured 22 Nov 2026 |
| X3 | A restore is refused unless **TAP is held**, which the host checks with a button query | measured 22 Nov 2026 |
| X4 | The first packet after the unlock is **dropped**; restart the stream from packet 0 | measured 22 Nov 2026 |
| X5 | Patterns restore; **track sections are ignored**, in any mode, even from an untouched backup | measured 22 Nov 2026 |
| X6 | The track format is decoded (records the generator writes match the unit's own byte for byte) | code |

## Messages

### Framing and packing

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Header | `F0 00 01 7A` (Cyclone Analogic), product (`08` = TT-606; `00` is a wildcard in discovery), command | measured 22 Nov 2026 |
| F2 | Packing | every 2 payload bytes travel as 3: the low 6 bits of each, then one byte holding both high-bit pairs (`(b1 >> 6) << 2 \| (b0 >> 6)`) | measured 22 Nov 2026; reported |
| F3 | Backup packet | command `14`; decoded payload = **serial (4 bytes)**, section, index, data; the last byte is a checksum = the sum of everything after the serial, mod 256 | measured 22 Nov 2026 |

### Commands

| ID | Command | Direction | Use | Tag |
|---|---|---|---|---|
| K1 | `13` (product `00`) | host → unit | keep-alive, sent every few moments. The app's code calls it "thru bypass" (value `41`); we call it the discovery ping: `F0 00 01 7A 00 13 3F 3F 0F 3F 3F 0F 00 00 00 00 00 00 01 00 01 F7` | measured 22 Nov 2026; code (the app's name and value) |
| K2 | `10` (product `00`) | host → unit | connect: `F0 00 01 7A 00 10 3F 3F 0F 3F 3F 0F 00 00 00 F7`; the unit answers with its device info (its serial, then `FF FF FF FF`, …) | measured 22 Nov 2026 |
| K3 | `13` | host → unit | **backup request**: payload `FF FF FF FF <serial> 01 00 00 00` | measured 22 Nov 2026 |
| K4 | `13` | host → unit | **button query**: payload `<serial> <serial> 40 00`. **Don't vary the `40`**: `42` in the same message is what the app's code calls a reboot request, sent before a firmware update; never tried | measured 22 Nov 2026 (`40`); code (`42`, not sent) |
| K5 | `11` | unit → host | replies. To a button query: `14 B3` until TAP is held, then `13 40 00 00 40 …` (bit `0x40` = TAP) | measured 22 Nov 2026 |
| K6 | `14` | both | backup packets (F3): the unit sends them for a backup, the host for a restore; the unit acks each restore packet with `14 B3` | measured 22 Nov 2026 |

### Sequences

**Backup** [measured 22 Nov 2026]:

| ID | Step | Tag |
|---|---|---|
| B1 | MIDI Stop; discovery pings (K1) and connect (K2) until the device info comes back; then a few seconds more of pings | measured 22 Nov 2026 |
| B2 | Send the backup request (K3) | measured 22 Nov 2026 |
| B3 | Collect `14` packets until one with section 127 (the end) | measured 22 Nov 2026 |

The result is more complete than Cyclone Studio's own backup, which can drop a packet.

**Restore** [measured 22 Nov 2026]:

| ID | Step | Tag |
|---|---|---|
| R1 | Connect as B1, then **settle: several seconds of discovery pings**. Without them the unit never answers the button query, however long TAP is held | measured 22 Nov 2026 |
| R2 | Check the unit's serial matches the backup's | measured 22 Nov 2026 |
| R3 | Unlock: repeat rounds of (discovery ping, the file's first packet, a button query) until a reply shows the TAP bit. The person at the unit holds TAP throughout. Packets streamed without the unlock are ignored | measured 22 Nov 2026 |
| R4 | Stream every packet from the **first** again (the packet right after the unlock is dropped), each followed by its wire time (31,250 baud, 10 bits a byte) plus 20 ms. Each is acked `14 B3` | measured 22 Nov 2026 |

### Backup contents

The decoded contents of a backup — the sections, the pattern packet and step word, and the track-section layout — are in [file-formats.md](https://wiki.jamtronix.com/tt606/file-formats/index.md). The framing, packing and the restore sequence above are the transport that carries them.

## How it was found

Cyclone Studio 2.0 (Mac, run under Rosetta) was put through a logging MIDI relay while it backed up and restored
the unit; the connect, settle and unlock steps were read off the log. A script then did the same without the app,
and the unit confirmed each step (acks, patterns playing). Pattern bytes were checked by restoring generated
patterns and listening.

## Open questions

| ID | Question |
|---|---|
| Q1 | The pattern flags byte (`00`/`20`/`40`/`80`): colour or time scale? |
| Q2 | The undecoded sections (kits, settings) |
| Q3 | A way to load tracks over MIDI (a different command, or none) |
| Q4 | The firmware-update messages |
