# Akai S5000 and S6000: documented MIDI implementation

Akai published a SysEx specification for these samplers, the *S5000/S6000 MIDI System Exclusive Protocol Specification*,
version 2.10. No copy of it was read for this page: what follows is what [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)
reports of it, with that project's table references, so every row here is tagged *reported*. No MIDI implementation chart was read.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai, S5000/S6000 MIDI System Exclusive Protocol Specification, version 2.10 | the command set, as cited by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) | reported |
| R2 | Akai, OS V2.0 release announcement (25 Aug 2000) | the USB board and ak.Sys arriving with OS 2.0 ([Internet Archive](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000)) | documented |

Details in [sources.md](https://wiki.jamtronix.com/s5000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 5E 20 00 00 <section> <item> <data…> [checksum] F7`: `47` Akai, `5E` the S5000/S6000, `20` a two-byte user reference (`00 00`) follows | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| V2 | Reply | `F0 47 5E 20 00 00 <status> <section> <item> <data…> F7`; status `52` data, `44` done, `45` error (two 7-bit bytes, low first), `4F` OK. Replies carry no checksum | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| V3 | Checksum | (section + item + data) & `7F`, optional and off by default; with it off, a trailing checksum byte is taken as data | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| V4 | Values | 7-bit bytes; memory indexes are 14-bit (`hi lo`); signed values are a sign byte then the magnitude; 28- and 56-bit values as four or eight 7-bit groups; strings end in `00` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| V5 | Items | most commands act on the current item of a section, chosen first by `xx 06 <index>` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| V6 | Transport | the same messages travel inside a small USB frame on the IB-S56USB board (see [midi-undocumented.md](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#messages)); whether every command also works on the MIDI sockets was not checked | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)); inferred (MIDI sockets) |

## Messages

### Sections

| ID | Section | What it holds | Tag |
|---|---|---|---|
| E1 | `00` | SysEx settings: query, OK messages on or off, item sync with the panel, checksums, echo, heartbeat | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E2 | `02` | system: product name (`02 03`), OS version (`02 00`), memory free, play mode, delete all | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E3 | `0A`, `2A`, `3A`, `38` | programs: list, create, delete; program, keygroup and zone parameters | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E4 | `0C`, `2C` | multis and their parts | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E5 | `0E` | samples | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E6 | `10` | disk tools: disks, folders, files, load and save (spec tables 20 and 21) | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E7 | `12` | effects: type and parameters per channel and module | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E8 | `14`, `16` | scene lists, MIDI song files and set lists | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| E9 | `20` | front panel: key press, key release, data wheel, typed character | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### Front panel (section `20`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `20 01 <key>` | press a key | spec table 31 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| P2 | `20 02 <key>` | release a key; every press needs one | spec table 31 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| P3 | `20 03 <dir> <n>` | turn the data wheel n clicks, `00` forward, `01` back | spec | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| P4 | `20 04 <ASCII>` | type a character, as from a computer keyboard | spec table 31 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| P5 | key codes | `40` FX, `41` Record, `42` Edit Sample, `43` Edit Program, `44` Multi, `45` Utilities, `46` Save, `47` Load, `48`–`57` soft keys F1–F16, `58`–`61` digits 0–9, `62` −, `63` +, `64`/`65` cursor left/right, `67` Window, `68` Mark, `69` Jump, `6A` Exit, `6B` Ent/Play, `6C`–`6E` User 1–3 | spec table 31 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### Commands that change or erase

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `02 32` | delete everything in memory | spec | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| D2 | `0A 08`, `0C 08`, `0E 08` | delete the current program, multi or sample | spec | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| D3 | `10 17 <name>`, `10 29 <name>` | delete a folder or a file on the selected disk | spec table 21 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| D4 | `10 2C …`, `10 2D …` with overwrite `01` | save memory items to disk over files of the same name | spec | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| D5 | `10 01` | refresh the list of disks, by the spec; restarts the sampler on OS 2.14 (see [W1](#where-the-unit-differs-from-the-documents)) | spec table 20 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |

### Clock and transport

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | MIDI clock, Start, Stop, Song Position | not stated in any source read here; the sampler plays MIDI song files in its set lists | — | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), song files only) |

## Where the unit differs from the documents

Reported by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) from an S5000 with OS 2.14; not tried here.

| ID | The specification | What the sampler does | Tag |
|---|---|---|---|
| W1 | `10 01` refreshes the disk list | the sampler restarts without a reply; the restart can hang until the power is cycled | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W2 | `10 0B` gives the disk's free space | always 0 on a 32 GB FAT32 card | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W3 | disk format codes 0–7 | an empty floppy drive reports format 8 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W4 | `02 05` reads the clock | no answer | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W5 | a checksum byte may end any message | with checksums off it is read as data; variable-length keygroup and zone sets then misparse | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W6 | selecting a multi makes it current | it changes the multi for SysEx but not the one being played, until the play mode is set again | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
