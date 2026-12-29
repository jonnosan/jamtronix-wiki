# DigiTech VHM5 Vocalist: undocumented MIDI

## Summary

From the code of v1.02, with v1.09 checked against it: the SysEx that DigiTech marks as sent and received but never
lays out. The frame uses DigiTech's maker ID, `00 00 10`, and model `20`. Four commands are accepted: two dump loads
and two parameter writes the manual doesn't list. Nothing requests a dump or an identity, and nothing presses keys or
reads the display. The same frame, commands and dump format are in both builds.

## Messages

### SysEx frame

| ID | Byte | Value | Tag |
|---|---|---|---|
| X1 | 0 | `F0` | code |
| X2 | 1–3 | `00 00 10`, DigiTech's maker ID; the receiver checks all three and drops the message on a mismatch | code |
| X3 | 4 | device: the low nibble of the unit's device setting; the setting's value `11` turns sending off | code |
| X4 | 5 | `20`, the VHM5's model number | code |
| X5 | 6 | command ([U1](#U1) to [U4](#U4)) | code |
| X6 | 7 | program number | code |
| X7 | 8 on | the payload, then `F7` | code |

### Commands received

| ID | Command | What it does | Tag |
|---|---|---|---|
| U1 | `00` | sets one parameter location to `80` and marks it changed; not in the manual | code |
| U2 | `01` | writes the data byte into the same location and marks it changed; not in the manual, and very probably a remote edit hook | code; inferred (its use) |
| U3 | `40` | bulk dump load: the global sections, then 128 program records | code |
| U4 | `41` | single-program dump load: one program record into the program number in byte 7 | code |
| U5 | any other | the message is dropped | code |

No command asks for a dump or an identity reply: dumps are sent only from the panel's MIDI Dump page, as a bulk
(`40`) or a single program (`41`) in the same frame (code).

### Dump layout

A dump is a fixed chain of sections, each read field by field through a table that gives each field's encoding and
where it is stored (code):

| ID | Encoding | Meaning | Tag |
|---|---|---|---|
| E1 | direct | the byte as it is | code |
| E2 | top bit | only bit 7 is kept | code |
| E3 | signed | stored with a bias of −64 | code |
| E4 | nibbles | a byte sent as two halves | code |
| E5 | merge | low bits merged into a stored byte, its bit 7 kept | code |

The bulk dump starts with a 256-byte nibble-packed block and a 16-byte block (very probably the custom scale and
chord tables: inferred), then the program records; each record is a 32-byte block, a second 32-byte block and a
signed block. What each field means is not mapped.

### Channel messages, beyond the chart

| ID | Message | What it does | Tag |
|---|---|---|---|
| C1 | Note on and off, sent | the harmony voices go out as notes (velocity 64 on, 0 off) | code |
| C2 | Program change, sent | on two channels, each switchable off | code |
| C3 | Controller 64, received | latches the hold footswitch; other controllers go to the CC assignments ([M10](https://wiki.jamtronix.com/vhm5/midi-documented/index.md#M10)) | code |
| C4 | Aftertouch, channel pressure | read and ignored, as the chart says ([M11](https://wiki.jamtronix.com/vhm5/midi-documented/index.md#M11)) | code |
| C5 | Real-time bytes | ignored | code |

## How it was found

A full disassembly of both builds: auto-analysis reaches only part of the code, and the SysEx receiver lies outside it
([J6](https://wiki.jamtronix.com/vhm5/boot-and-firmware/index.md#J6)). The maker ID, model byte, frame and command values were checked against the image's
bytes in both directions, receive and send. Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | What each field of a program record means |
| Q2 | Whether the 256-byte and 16-byte blocks are the custom scale and chord tables |
| Q3 | Which device numbers the receiver accepts (its own, and any omni value) |
| Q4 | Which parameter location `00` and `01` write, and whether a value sequence edits any parameter |
