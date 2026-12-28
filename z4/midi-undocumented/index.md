# Akai Z4 and Z8: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes. The ak.Sys USB rows were
read in the OS 1.45 image off line (code); nothing here was tried on a unit.

## Summary

The rear USB port's ak.Sys mode is a bulk protocol, read in the code: Akai's vendor ID `0x09E8`, 64-byte packets on
endpoint 2 with the first byte the command, and 4-byte handles as arguments. Its 15 command handlers (20 command bytes)
include **MIDI and SysEx injected over USB** (`0x10`), object selection, **object data written in and read out** in
16 KB chunks, and a status snapshot. No command decoded returns the screen or presses a panel key, yet two projects
read **the screen over USB**: [watzo/aksy](https://github.com/watzo/aksy) asks its USB layer for the panel state
(pixels and control data) and draws a 248 × 60 LCD from it, and
[connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000)
rebuilds the LCD stream that Akai's ak.Sys reads. Not every handler was traced, so the screen read is reported, not
found in the code. With the documented key presses ([midi-documented.md](https://wiki.jamtronix.com/z4/midi-documented/index.md#front-panel-section-2c))
it makes a full remote front panel.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB device `09E8:005F` | the rear USB device port (USB 1.1) used by ak.Sys; Akai's Windows driver is `akZ48USB.sys` | reported ([pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer), [watzo/aksy](https://github.com/watzo/aksy), [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000)); code (the vendor ID, [U5](#U5)) |
| U2 | panel state over USB | returns the screen's pixels (248 × 60, one bit a pixel) and control data; not found among the commands decoded ([U10](#U10)) | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| U3 | file transfers over USB | get and put files between memory, disks and the computer, outside the SysEx commands | reported ([watzo/aksy](https://github.com/watzo/aksy), [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools) for the MPC4000) |
| U4 | `20 01` | "update the disk list" in the SysEx set. The same command on the S5000/S6000 restarts that sampler ([S5000 page](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#behaviour-of-documented-commands)); whether it does so here is not known | reported ([watzo/aksy](https://github.com/watzo/aksy)); inferred (the risk) |

### The ak.Sys USB protocol (OS 1.45)

| ID | Item | What the code does | Tag |
|---|---|---|---|
| U5 | Descriptors | in its `AkSys Mode` the OS builds a USB device descriptor with vendor ID `0x09E8` (Akai), a configuration descriptor, and string descriptors that include the user's `akSys Name` | code |
| U6 | Endpoints | two bulk pairs, `0x01` out with `0x81` in, and `0x02` out with `0x82` in | code |
| U7 | Packets | a packet of up to 64 bytes is read from endpoint 2 out; its first byte is the command; replies go back on endpoint 2 in | code |
| U8 | 63-byte packets | a packet of exactly 63 bytes (`0x3F`) goes instead to the standard-request handler (descriptors and the like) | code |
| U9 | Arguments | handles and IDs are 4 bytes, most significant first | code |
| U10 | Screen read | none of the commands decoded returns the screen, and none presses a panel key; the unit is driven by MIDI ([K6](#K6)), not by a panel mirror. Not every handler was traced | code; inferred |

| ID | Command | Reply | What it does | Tag |
|---|---|---|---|---|
| K1 | `0x01` | 18 bytes | sets two parameters, then replies with a status or identity block | code; inferred (the reply's role) |
| K2 | `0x02` | 2 bytes | returns two zero bytes | code |
| K3 | `0x03` | — | sets a value, multiplied by 100 on the way | code |
| K4 | `0x08` | 1 byte | reads a one-byte setting | code |
| K5 | `0x09` | — | sets that byte (the pair of `0x08`) | code |
| K6 | `0x10` | — | **injects MIDI**: the packet's bytes go to the MIDI engine the MIDI sockets use, so notes and controllers can be played over USB; an Akai SysEx frame (`F0 47 … F7`) in it is parsed as a parameter or command message ([midi-documented.md](https://wiki.jamtronix.com/z4/midi-documented/index.md#X1)) | code |
| K7 | `0x20` | 5 bytes | selects or creates an object; the reply is a status byte and a 4-byte handle | code; inferred (select or create) |
| K8 | `0x21`–`0x26` | — | sets the current object of one kind by handle: `0x23` kind 1, `0x22` kind 2, `0x21` kind 3, `0x24` kind 4, `0x26` kind 5; `0x25` does nothing. Which kinds these are (programs, samples, multis, …) was not traced | code |
| K9 | `0x2e` | — | acts on one sub-element of an object (the index limited to the object's count), then signals the change | code; inferred (the role) |
| K10 | `0x2f` | — | sets a byte of an object | code |
| K11 | `0x30` | 4 bytes, and 128 more | reads and clears a 24-bit flags word; when a given flag bit was set, a 128-byte status snapshot follows, one byte from each of 128 records | code; inferred (that it is a status snapshot) |
| K12 | `0x40` | 5 bytes | **writes an object's data into the unit**: length first, then streamed in `0x4000`-byte (16 KB) chunks to the current object | code |
| K13 | `0x41` | a stream | **reads an object's data out of the unit**, in `0x4000`-byte chunks | code |
| K14 | `0x44` | — | commits or closes the current object | code; inferred |
| K15 | `0x50` | 32 bytes | echoes 32 bytes of the request | code |

## How it was found

By others, from USB traffic and Akai's documents: [watzo/aksy](https://github.com/watzo/aksy) (Walco van Loon, 2005–2007, a Python API and the
Aksui editor), [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) (written from aksy's description and, by its own account, tried only on a
simulator), and [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools), which notes MPC4000-specific pacing needs. For this
folder, the OS 1.45 image was read off line with Ghidra's ARM module ([sources.md](https://wiki.jamtronix.com/z4/sources/index.md#tools)): the ak.Sys USB descriptors, the command
dispatcher and its handlers, and the SysEx entry. Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the screen can be read over the MIDI sockets |
| Q2 | Whether `20 01` restarts a Z4 or Z8 as it does an S5000 |
| Q3 | Whether the sampler answers a Universal Identity Request |
| Q4 | Whether the front-panel lock-out survives a power cycle |
| Q5 | Which object kinds `0x21`–`0x26` select and `0x40`/`0x41` transfer, what the `0x30` snapshot reports, and the layout of `0x01`'s 18-byte reply |
| Q6 | Where the reported USB screen read lives: a SysEx sub-command, the 63-byte path, or a handler not traced |
