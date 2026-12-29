# Akai X7000 and S700: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. Read off line by
disassembling the Z80 EPROM images; nothing was tried on a unit.

## Summary

The S700 and X7000 share one SysEx parser (byte-for-byte across the builds read; only a few store addresses and
the `05`/`06` flag location move). It is a streaming state machine on two headers:

- an **Akai-exclusive** block `F0 47 …` carrying six operations — `01`, `04`, `05`, `06`, `08`, `0A` — that
  request and set the global/system parameters and the program/voice data;
- the full **Universal Sample Dump Standard** on `F0 7E` (the realtime `F0 7F` header is not accepted).

Every command is gated by a MIDI channel / device match only: there is no mode gate and no edit-lock gate. None of
the S900/S950 arbitrary-memory service operations (its `0c`/`0d`/`0e` poke, execute and peek,
[S900 undocumented](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages)) has a counterpart in this parser. Payload bytes travel
as two 7-bit halves with a running XOR checksum, both directions. [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)
independently reports the `04`/`0A` parameter pair and the sample dump in its
[S700/X7000 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md),
matching the reads here.

## Messages

`cc` is the MIDI channel byte; `b5` the header's device/index byte. Read from the parser code in all four images; the handler addresses are those of S700 2.1 and were not pinned again in the X7000 images:

| ID | Message | Header / op | Replies | Notes | Tag |
|---|---|---|---|---|---|
| U1 | request global / system parameters | `F0 47 cc 01 41 b5 00` | yes: op `08` + 8 parameter bytes + 4 pad + XOR + `F7` | channel/device match (`0x1389`); handler `0x2611` (S700 2.1) | code |
| U2 | set global / system parameters | op `08` | no | overwrites the global-parameter RAM (channel `0x605E`, mode `0x6BE6`, id…); handler `0x2319` (S700 2.1) | code |
| U3 | request program / voice data | op `04` (`b5` = program index, against `0x6C22`) | yes: op `0A` + a 32×4-byte block + 27 bytes + XOR | handler `0x27ED` (S700 2.1) | code; [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) also reports it |
| U4 | set program / voice data | op `0A` | no | writes a 32-record table; handler `0x257C` (S700 2.1) | code; [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) also reports it |
| U5 | set the `05`/`06` flag | op `05` (writes `FF`) / `06` (writes `00`) | no | write-only and inert — see below | code; purpose inferred |
| U6 | `F0 7E` sample dump, the pre-standard (Prophet 2000) form shared with the S900 | `F0 7E dev sub 00`: sub `01` = receive a dump header, sub `00` = dump request (device sends the sample; ACK `7F`, NAK `7E`, WAIT `7D`) | on request | the realtime `F0 7F` header is not accepted | code; [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) also reports the dump |

## The `05` / `06` flag is inert

Operations `05` and `06` write `FF` and `00` to a single flag byte (`0x60BE` on the S700, `0x60C0` on X7000 1.2,
`0x60C4` on X7000 1.6). No instruction in any of the four images reads that byte back, so the flag is write-only
and has no effect: the `F0 7E` dump path runs unconditionally. It is the vestigial ancestor of the S900/S950
Sample-Dump reception gate ([S900 undocumented](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages)), where the same pair of
operations does switch the dump on and off. On the S700 and X7000 it is **not** an edit lock, a write-protect, or a
handshake enable (code; the "ancestor" reading inferred).

## Remote panel: absent over MIDI

Neither model exposes a screen-read or key-inject path over MIDI:

- no SysEx operation reads the HD44780 LCD controller (at `0x4900`) back to the host (code);
- on the X7000, the key, pitch-bend and modulation bytes reach the Z80 from the µPD78C11 keyboard processor
  through a one-way latch on the main bus at `0x4F00` (an NMI handshake). The Z80 cannot drive the latch the other
  way, so no key can be injected into the sub-CPU (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) `sub_to_main_r`).
  The sub-CPU's mask ROM has no dump.

## Reported payload layout (ConvertWithMoss)

[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) documents the field layout inside these
messages, finer than the operation-level reads above, in its
[S700/X7000 format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md).
Not independently traced byte-for-byte here:

| ID | Message | Layout | Tag |
|---|---|---|---|
| P1 | sample dump header (`F0 7E 01 slot 00 0C` …) | period, length, loop start, loop end (3 bytes each, 7-bit, least-significant first) and an alternating flag; then 122-byte blocks of 60 12-bit samples with an XOR checksum, each acknowledged `F0 7E 7F F7` | reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| P2 | sample dump request (`F0 7E 00 slot 00 F7`) | slots 0–5; above 5, the sample being edited | reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| P3 | parameter payload (`0A`) | the disk's parameter bytes as 7-bit pairs; the `id` byte is uncertain (`41` or `65`) | reported ([ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

## How it was found

The four Z80 images (X7000 1.2 and 1.6, S700 1.6 and 2.1) were disassembled off line; a byte search lined the
builds up so that the single mapped parser could be confirmed across all of them. The result was cross-read
against [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp) for the hardware
latches and against [ConvertWithMoss's format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md)
for the payload fields. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | The accepted range of the Akai header's device/index byte (`b5`), not fully mapped |
| Q2 | Whether the reported sample-dump payload fields (P1–P3) match the S900's byte-for-byte on real hardware |
| Q3 | What the X7000 keyboard processor's mask ROM holds (no dump), and whether any MIDI-side control of it exists beyond the one-way key latch |
