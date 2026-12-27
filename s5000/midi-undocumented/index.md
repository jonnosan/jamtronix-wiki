# Akai S5000 and S6000: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes. Nothing here was read in the
firmware or tried on a unit for this page; all of it is other people's finding.

## Summary

[tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) captured Akai's ak.Sys editor talking to an S5000 over the
IB-S56USB board and found commands that the SysEx specification does not cover: a **screen dump** of the whole LCD with the mode-key
lights, a **level-meter read**, a keep-alive that reports changes and **voices playing per part**, raw file-transfer commands, and
ordinary **MIDI notes carried over USB**. With the documented key presses ([midi-documented.md](https://wiki.jamtronix.com/s5000/midi-documented/index.md#front-panel-section-20)) this makes a
full remote front panel. The same project found one documented disk command that restarts the sampler.

[watzo/aksy](https://github.com/watzo/aksy), a Python library for these samplers and the Z4/Z8, first documented the transfer framing.

## Messages

### USB framing

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB device `09E8:005E` | the IB-S56USB board: USB 1.1 full speed, one vendor-specific interface, bulk OUT `02` and IN `82` carry everything | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U2 | `10 <len lo> <len hi> <bytes>` | the frame around every message to the sampler; long SysEx is cut into pieces of at most 61 bytes | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U3 | `03 14`, then `04 03` | sent by ak.Sys at the start of a session | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U4 | `10 03 00 90 3C 64` | a note on (any channel message) inside the frame plays the sampler as if it came in at MIDI IN; nothing is sent back. Not used by ak.Sys | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U5 | `41 6B 61 49` ("AkaI") | the sampler's busy reply: read again | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### Raw commands (not SysEx)

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `01` | **screen dump**: 9,600 bytes, the 320 × 240 LCD at 1 bit a pixel, 40 bytes a row, top row first, bit 0 leftmost, 1 dark; then one byte of mode-key lights (bit n for key `40` + n) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X2 | `30` | keep-alive, polled every 200 ms or so; with heartbeat on (`00 07 01`) it flags created, deleted or renamed items and, once multis exist, sends a 128-byte block of voices playing per part | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X3 | `50` | **level meters**: 32 bytes; record input L and R at bytes 12–13, outputs 1–16 at 16–31, each in dB below full scale (`60` = silence) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X4 | `20`–`29`, `40`–`41` | file transfers between memory, disk and the computer in the sampler's own file formats; indexes here are plain 16-bit big-endian | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)); reported ([watzo/aksy](https://github.com/watzo/aksy), framing) |

### Behaviour of documented commands

| ID | Message | What happens | Tag |
|---|---|---|---|
| B1 | `10 01` | restarts the sampler (OS 2.14); don't send it. `10 04` and `10 05` list the disks safely | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| B2 | `02 01`, `02 04`, `02 21` | the specification's OS sub-version, model and panel-lock values; an S5000 answers 0, 0 and 0 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| B3 | `0E` sample commands for start, end and loop | work on OS 2.14, though ak.Sys never sends them | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### Fixed in a third-party OS

| ID | Message | Change in MADLABZ OS 2.15 | Tag |
|---|---|---|---|
| M1 | disk free space | reported correctly at 4 GB and above | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| M2 | alternative effect "by index" | returns the right item | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| M3 | set-list rename | all trailing spaces trimmed | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |

## How it was found

By others: [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) recorded ak.Sys's USB traffic with USBPcap and checked the results against files the
sampler saved, on one S5000 with OS 2.14, from October to December 2026. Its [capture notes](https://github.com/tbxx/s5000-tools/blob/main/docs/capturing.md) describe the method.
Nothing was read in a firmware image or tried on a unit for this page.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the screen dump, meters and keep-alive also exist over the MIDI sockets, or only over USB |
| Q2 | What the S6000's three user keys (`6C`–`6E`) do on an S5000, which has none |
| Q3 | Whether the sampler answers a Universal Identity Request |
| Q4 | Whether OS versions before 2.14 restart on `10 01` too |
