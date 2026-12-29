# Akai S5000 and S6000: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes. Nothing here was tried on a
unit for this page. The commands below are other people's findings; the OS v2.14 image was read off line for the USB
surface behind them and for the SysEx dispatcher (tagged code), but what each command handler does was not decoded.

## Summary

[tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) captured Akai's ak.Sys editor talking to an S5000 over the
IB-S56USB board and found commands that the SysEx specification does not cover: a **screen dump** of the whole LCD with the mode-key
lights, a **level-meter read**, a keep-alive that reports changes and **voices playing per part**, raw file-transfer commands, and
ordinary **MIDI notes carried over USB**. With the documented key presses ([midi-documented.md](https://wiki.jamtronix.com/s5000/midi-documented/index.md#front-panel-section-20)) this makes a
full remote front panel. In the code the key presses reach the panel's own key queue ([G13](https://wiki.jamtronix.com/s5000/midi-documented/index.md#G13)); no command that reads the screen was found there. The same project found one documented disk command that restarts the sampler.

[watzo/aksy](https://github.com/watzo/aksy), a Python library for these samplers and the Z4/Z8, first documented the transfer framing.

The OS v2.14 code has the matching surface: a general USB-device stack with `ak.Sys Mode` as its vendor application,
file transfers of the sampler's file types, USB tasks, and a PC-host task with debug and key resources
([K1 to K7](#the-aksys-usb-surface-in-os-214)). The code that registers the `ak.Sys` mode name into a mode table is found
([K7](#K7)), but the vendor-request dispatcher that would map each command to its handler was not located, so none of the commands above is yet tied to code.

The SysEx side has no counterpart to the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-documented/index.md#X2)'s `5F` request and object protocol:
the code's SysEx dispatcher handles `F0 47 5E` only, and no `5F` class exists anywhere in the image
([J1 to J3](#the-sysex-dispatcher-in-os-214)). Bulk transfer goes over USB and SCSI instead.

## Messages

### USB framing

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB device `09E8:005E` | the IB-S56USB board: USB 1.1 full speed, one vendor-specific interface, bulk OUT `02` and IN `82` carry everything | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U2 | `10 <len lo> <len hi> <bytes>` | the frame around every message to the sampler; long SysEx is cut into pieces of at most 61 bytes | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U3 | `03 14`, then `04 03` | sent by ak.Sys at the start of a session | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U4 | `10 03 00 90 3C 64` | a note on (any channel message) inside the frame plays the sampler as if it came in at MIDI IN; nothing is sent back. Not used by ak.Sys | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U5 | `41 6B 61 49` ("AkaI") | the sampler's busy reply: read again | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| U6 | USB identity in the code | the descriptors are built at `0x90f7b`: `09E8:005E`, USB 1.1, one vendor-class interface, a bulk IN endpoint `0x81`. Against U1's IN `82`: which of the two a unit reports is open ([Q7](#Q7)). No routine that reads out the screen buffer was found in the code; the panel key path (`TCB_PCOMMAND`, `RCB_PCKEY`) is registered, and is very probably the ak.Sys editor's (inferred), as on the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-undocumented/index.md) | code; inferred |

### Raw commands (not SysEx)

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `01` | **screen dump**: 9,600 bytes, the 320 × 240 LCD at 1 bit a pixel, 40 bytes a row, top row first, bit 0 leftmost, 1 dark; then one byte of mode-key lights (bit n for key `40` + n) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X2 | `30` | keep-alive, polled every 200 ms or so; with heartbeat on (`00 07 01`) it flags created, deleted or renamed items and, once multis exist, sends a 128-byte block of voices playing per part | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X3 | `50` | **level meters**: 32 bytes; record input L and R at bytes 12–13, outputs 1–16 at 16–31, each in dB below full scale (`60` = silence) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X4 | `20`–`29`, `40`–`41` | file transfers between memory, disk and the computer in the sampler's own file formats; indexes here are plain 16-bit big-endian | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)); reported ([watzo/aksy](https://github.com/watzo/aksy), framing) |

### The ak.Sys USB surface in OS 2.14

| ID | Item | What the image holds | Tag |
|---|---|---|---|
| K1 | Mode | an `ak.Sys Mode` setting, with `USB SETUP`, `USB/MIDI Name` and `USB Read/Write Timeout` among the USB pages and messages | code |
| K2 | USB stack | a general USB-device stack whose debug labels are the standard-request names (`GET_STATUS` to `SYNC_FRAME`) and the request-type fields: `Device`, `Interface`, `Endpoint(0)`, `Standard`, `Class`, `Vendor`, `Host_to_device`, `Device_to_host`. `ak.Sys Mode` ([K1](#K1)) is the vendor application on it | code |
| K3 | File transfers | ak.Sys transfers of `.AKP`, `.AKM`, `.ASC`, `.MID`, `.WAV`, `.CFG` and `.SET` files, and `S56k Settings` ([file-formats.md](https://wiki.jamtronix.com/s5000/file-formats/index.md#files-moved-over-usb)) | code |
| K4 | Tasks | `TCB_USB`, `TCB_USB_MIDITX`, `TCB_USBMONITOR` and the resource `RCB_USBTX` ([K6](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#K6)) | code |
| K5 | PC host | `TCB_PCOMMAND` with `RCB_PCDEBUG` and `RCB_PCKEY` ([K7](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#K7)); `RCB_PCKEY` is the likely way keys are pressed from a computer, not traced | code; inferred (the role) |
| K6 | Not located | the ak.Sys vendor-request dispatcher and its command set; the code at [K7](#K7) is the mode-table setup, not this dispatcher. Two `cmp` sites with `0xC0` and `0x40` (at `0x2890f` and `0x3deae`) are MIDI status tests in the MIDI song file player ([Y2](https://wiki.jamtronix.com/s5000/midi-documented/index.md#Y2)), not USB request types | code |
| K7 | Mode table | the `ak.Sys` string (file `0xf0f16`, virtual `0x5957e` in the string section, [L7](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#L7)) is referenced from code at `0x911c8` on, which registers mode names into a table at `0x572ce` (as the code addresses it) through a helper at `0x90f0b`: the ak.Sys mode-table setup, a way in to the subsystem | strings; code |

### The SysEx dispatcher in OS 2.14

| ID | Item | What the code does | Tag |
|---|---|---|---|
| J1 | `5E` only | the SysEx processor (`0x8d4dc`) takes `F0 47 5E …` and nothing else; the frame is checked byte by byte at `0x8d5a8` and `0x8d5b1` ([X5](https://wiki.jamtronix.com/s5000/midi-documented/index.md#X5)) | code |
| J2 | No `5F` | a whole-image scan finds `0x5e` as a command class only in that dispatcher and `0x5f` nowhere. Unlike the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-documented/index.md#X2), this model has no `5F` request and object protocol over SysEx; bulk transfer of programs, samples and multis goes over USB with ak.Sys ([K1 to K7](#the-aksys-usb-surface-in-os-214)) and over SCSI | code; inferred (the `5E`-only conclusion, from the absence scan) |
| J3 | Handlers | all 21 sub-command values are keyed to 17 workers through the value and jump tables at their file positions ([X6](https://wiki.jamtronix.com/s5000/midi-documented/index.md#X6), [G1 to G17](https://wiki.jamtronix.com/s5000/midi-documented/index.md#G1)), with a nested sub-dispatch at `0x8d89b`; each worker gets or sets parameters, and the compound values `2a`, `2c`, `2e` and `32` run several sections at once. None of the 21 values is a key press or a screen read, so no `5E` message beyond Akai's specification was found | code |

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
For this page the OS v2.14 image was read off line (strings, the task names, and the code of the MIDI parser and the
SysEx dispatcher, with a scan of the whole image for command classes); the USB command handlers were not reached, and
nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the screen dump, meters and keep-alive also exist over the MIDI sockets, or only over USB |
| Q2 | What the S6000's three user keys (`6C`–`6E`) do on an S5000, which has none |
| Q3 | Whether the sampler answers a Universal Identity Request |
| Q4 | Whether OS versions before 2.14 restart on `10 01` too |
| Q5 | Where the ak.Sys vendor requests are dispatched in the code, and which handler returns the screen ([X1](#X1)) |
| Q6 | Which parameter each `5E` worker's sub-function byte picks ([X6](https://wiki.jamtronix.com/s5000/midi-documented/index.md#X6)) |
| Q7 | Does a unit's IB-S56USB report bulk IN `0x81` (the code) or `0x82` (U1)? |
