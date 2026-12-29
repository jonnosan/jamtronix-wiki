# Akai S5000 and S6000: documented MIDI implementation

Akai published a SysEx specification for these samplers, the *S5000/S6000 MIDI System Exclusive Protocol Specification*,
version 2.10. No copy of it was read for this page: what follows is what [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)
reports of it, with that project's table references, so those rows are tagged *reported*. No MIDI implementation chart was read.
The OS v2.14 image was read off line: what its code shows about these messages is under
[Where the unit differs](#where-the-unit-differs-from-the-documents), tagged *code*.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai, S5000/S6000 MIDI System Exclusive Protocol Specification, version 2.10 | the command set, as cited by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) | reported |
| R2 | Akai, OS V2.0 release announcement (25 Aug 2000) | the USB board and ak.Sys arriving with OS 2.0 ([Internet Archive](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000)) | documented |

Details in [sources.md](https://wiki.jamtronix.com/s5000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 5E 20 00 00 <section> <item> <data…> [checksum] F7`: `47` Akai, `5E` the S5000/S6000, `20` a two-byte user reference (`00 00`) follows | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)); code (`20` read as a flags byte, [X5](#X5)) |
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
| Y1 | MIDI clock, Start, Stop, Song Position | not stated in any document read here; the sampler plays MIDI song files in its set lists, and the OS has `MIDI CLOCK` and `MIDI SONG FILE` pages. The MIDI input parser recognises Song Position and Song Select ([X1](#X1)); what the sampler does with them was not traced | — | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), song files only); code (the pages, the parser) |
| Y2 | MIDI song file player | at about `0x288c0` in the image, reached through a MIDI-engine global at `0xa6150`: it compares status bytes with `0xC0` and `0xE0` to tell one data byte from two, decodes variable-length delta times at `0x28a74` (seven bits a byte, up to four bytes) and keeps tempo and tick counts (fields `+0x38b` to `+0x392`). It goes with the `TCB_SMFPLAY` and `TCB_SMFSERVICE` tasks ([K5](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#K5)) | — | code |

## Where the unit differs from the documents

### The `F0 47` frame as OS 2.14 parses it

Read in the code of the v2.14 image. It is the same Akai envelope as the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-documented/index.md#X1)
parse, one generation older; the Z4/Z8 pages are the fuller account of that family.

| ID | Item | What the code does | Tag |
|---|---|---|---|
| X1 | Parser | one MIDI receive state machine per port, at `0x84502`. Its context holds the current status (`+9`), the number of data bytes expected (`+0xb`), an array of buffer pointers (`+0x11`), the capacity (`+0x15`), the index (`+0x17`), the buffer count (`+0x19`) and a round-robin buffer (`+0x1a`). Channel messages `8n`–`En` take one or two data bytes by their high nibble (at `0x84577`); `F0` opens a SysEx; `F2` and `F3` are Song Position and Song Select | code |
| X2 | Akai only | inside a SysEx, the first byte after `F0` is compared with `0x47` (at `0x845ca`); anything else drops the message, clearing the status and index (at `0x8449c`). So every SysEx taken at the MIDI ports is `F0 47 …`, Akai's manufacturer ID, as [V1](#V1) says | code |
| X3 | Buffering | accepted bytes collect in a buffer that is handed to the SysEx task | code |
| X4 | Processing | the SysEx pipeline is named end to end: `TCB_SYSEX` and `TCB_SYSEXMONITOR` feed the queue `QCB_SYSEX`, `RCB_SYSEXPROC` processes and `RCB_SYSEXREPLY` replies ([K4](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#K4)) | code |
| X5 | Dispatcher | the SysEx processor is at `0x8d4dc`, reached from the SysEx task indirectly (no direct call). It handles only `F0 47 5E …`: `cmp cl,0x47` at `0x8d5a8`, then `cmp ch,0x5e` at `0x8d5b1`, and anything else branches to `0x8da32`. There is no device-ID byte. The byte after `5E` is a flags byte (read from `0x8d510` on): bits 5 and 6 give the number of reference bytes minus 1, and bits 0 to 4 a unit number, checked against the configured unit and skipped when either is 0 (broadcast). Akai's documented `20` ([V1](#V1)) is this byte: two reference bytes, unit 0, so the check passes. The frame is `F0 47 5E <flags> <reference bytes> <sub-command> <data…> F7`, the same shape as the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-documented/index.md#X1). The globals the code reads, as it addresses them, are the configured unit (`0x5720c`), the reference-byte count (`0x5720d`) and `0x5720e`. The parameter bytes are masked to 7 bits | code |
| X6 | Sub-commands | the frame is `F0 47 5E <flags> <reference bytes> <sub-command> <sub-function> <value…> F7`. The sub-command byte is first classified (`2a`, `2c`, `2e` and `38` to `3e` take an extra data byte, `0x8d557`), then looked up with `repne scasb` in a 22-byte value table at file `0x8d40c` (`3e 3c 3a 38 32 2e 2c 2a 20 16 14 12 10 0e 0c 0a 08 06 04 02 00 33`) and dispatched through the jump table at file `0x8d421`: a match at position p takes entry 21 − p, no match takes entry 0. Each base worker is a parameter section that sub-dispatches on the next byte and either gets or sets the parameter: worker `00` writes object flags, and the set helpers `0x8688f` (two 7-bit bytes to 14 bits) and `0x86859` (range-checked) sit beside the reply packers `0x869ec` and `0x864a7`. G1 to G17 give each value's worker | code |
| X7 | `5E` only | a scan of the whole image finds `0x5e` used as a command class only in this dispatcher, and `0x5f` nowhere. So, unlike the [Z4 and Z8](https://wiki.jamtronix.com/z4/midi-documented/index.md#X2), whose code adds a `5F` request and object protocol, this model's SysEx is the `5E` class alone, the one Akai's specification describes ([V1](#V1)); bulk transfer of programs, samples and multis goes over USB with ak.Sys ([midi-undocumented.md](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#the-aksys-usb-surface-in-os-214)) and over SCSI | code; inferred (the `5E`-only conclusion, from the absence scan) |

### The `5E` handlers in OS 2.14

The 17 handlers of the `5E` dispatcher ([X6](#X6)), read in a linear pass over the switch body. Each calls one worker,
then jumps to `0x8d6cb`, which stores the result, and on to the shared epilogue at `0x8d83d`. Which sub-command byte
selects which handler, read from the value table and jump table at their file positions ([X6](#X6)).

| ID | Handler | Worker | Sub-command, what it does | Tag |
|---|---|---|---|---|
| G1 | `0x8d6be` | `0x86a9c` | 00: a section; sets object flags | code |
| G2 | `0x8d6d3` | `0x86bd8` | 02: a section; names and strings | code |
| G3 | `0x8d6e2` | `0x86f3c` | 04: a section | code |
| G4 | `0x8d6f1` | `0x870dc` | 06: a section | code |
| G5 | `0x8d70d` | `0x878a8` | 08: a section, sub-dispatched inline | code |
| G6 | `0x8d729` | `0x88c10` | 0a: a section; strings | code |
| G7 | `0x8d738` | `0x8a604` | 0c: a section; a large set of globals | code |
| G8 | `0x8d747` | `0x8af34` | 0e: a section | code |
| G9 | `0x8d759` | `0x8b6ea` | 14: a section; strings | code |
| G10 | `0x8d76b` | `0x8ba25` | 16: a section | code |
| G11 | `0x8d77d` | `0x8c0a8` | 10: a section; strings | code |
| G12 | `0x8d78f` | `0x8cbb6` | 12: a section | code |
| G13 | `0x8d7a1` | `0x8cea4` | 20, the front panel: four sub-forms; a key code `40`–`6E` goes through `0x5bc43` into the 10-entry panel key queue at `0xabcd8`, the queue the key scanner `0x5b995` fills, so it is handled as a press (inferred: the task that drains the queue was not traced); it also takes a key relative to a base held at `0x5a72c` | code; inferred |
| G14 | `0x8d7b0` | `0x8cf4a` | 2a: runs sections 0a and 0c | code |
| G15 | `0x8d7c2` | `0x8cfa9` | 2c: runs section 0c | code |
| G16 | `0x8d7d4` | `0x8d05a` | 2e: runs sections 0e, 08, 0a, 0c and 06 | code |
| G17 | `0x8d7e6` | `0x8d00d` | 32: runs sections 12, 0e, 08, 0a, 0c and 06 | code |

`33` and any value not in the table get a plain status reply (result 0); `38`, `3a`, `3c` and `3e` are recognised and answered with an error. Which parameter each sub-function byte picks inside a section is not yet listed [code].

### Reported from a unit

Reported by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md) from an S5000 with OS 2.14; not tried here.

| ID | The specification | What the sampler does | Tag |
|---|---|---|---|
| W1 | `10 01` refreshes the disk list | the sampler restarts without a reply; the restart can hang until the power is cycled | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W2 | `10 0B` gives the disk's free space | always 0 on a 32 GB FAT32 card | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W3 | disk format codes 0–7 | an empty floppy drive reports format 8 | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W4 | `02 05` reads the clock | no answer | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W5 | a checksum byte may end any message | with checksums off it is read as data; variable-length keygroup and zone sets then misparse | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| W6 | selecting a multi makes it current | it changes the multi for SysEx but not the one being played, until the play mode is set again | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
