# Roland SP-404 family: undocumented MIDI

Most of this was found by other people and is linked to where they published it; U7 and U8 come from our own string read of the MKII's 5.52 system program ([R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)). Nothing was tried by us.

## Summary

| ID | Finding | What it lets you do | Tag |
|---|---|---|---|
| U1 | The MKII shows a computer two USB devices behind an on-board hub: the class-compliant audio and MIDI device that Roland documents, and a **CDC-ACM serial port** (`0582:02E7`, named "Roland SP-404MKII") that Roland's SP-404MKII App uses | everything the app does, from any program: move files both ways between the computer, the unit's own storage and the SD card; set every pad, bank and project parameter; play and stop pads; switch and rename projects; bounce patterns | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/00-findings.md), [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| U2 | The serial link's file channel wraps **Roland-headed SysEx** (`F0 41 7A …`) inside its own frames: open, seek, read, write, stat, close and delete on files addressed by path | read and write samples (`.SMP`), patterns and pad tables without the SD card | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| U3 | A short command on the serial link presses EXIT; others audition a pad, query whether a pad holds a sample, and select a project | a partial remote: no key press other than EXIT and no screen read have been published | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| U4 | Inside the MKII, effect parameters go from the main processor to the BMC as **Roland DT1 packets**, cut into 4-byte packets shaped like USB-MIDI events; the SHIFT key is read by the BMC and reported as a service packet | the base for effect mods; not reachable from outside | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| U5 | USB MIDI out from the MKII carries a loop marker (channel 13, note 48) at each pattern loop start | follow pattern loops from a computer | reported ([moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md)) |
| U6 | No undocumented MIDI or SysEx on the 5-pin or mini-jack MIDI ports of any model has been published | — | — |
| U7 | APP1 5.52 names a **Serato SysEx handshake**: `SYSEX_SERATO_HELLO`, `SYSEX_SERATO_STUDIO_HELLO`, `SYSEX_SERATO_STUDIO_HELLO_FROM_HIDDEN`, `SYSEX_SERATO_INTRO_HELLO`, the matching `…GOODBYE` names, and `CSeratoManager::Serato_ChkStudioHello`. Roland documents Serato DJ and Serato Studio control since 5.00 but no SysEx; the bytes behind these names are not traced | a starting point for capturing the Serato link | code (strings); documented (the Serato control) |
| U8 | APP1 5.52 holds `CONTROLED VIA MIDI` and `Press [REMAIN]` among its factory test strings ([B17](https://wiki.jamtronix.com/sp-404/boot-and-firmware/index.md#B17)) | perhaps a test mode driven over MIDI; not traced | code (strings) |

## Messages

### MKII serial link: framing

| ID | Message | Function | Tag |
|---|---|---|---|
| L1 | Port settings | CDC-ACM; 8N1. Reports differ on the baud rate (115200 in [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md), 921600 in [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); a CDC-ACM device normally ignores it | reported; inferred |
| L2 | `12 60 E0 05 …`, 12 bytes | host-to-unit short command: opcode, target, five parameter bytes, a count byte | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| L3 | `13 60 E0 05 …`, 25 bytes or more | host-to-unit parameter command (pad, bank, project settings, names, memory reads) | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| L4 | `13 60 E0 06 …` | host-to-unit file channel; payload is `F0 41 7A 03 op … F7` | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| L5 | `12 E0 00 05`, `13 E0 … 05`, `13 E0 60 06` | unit-to-host replies: acknowledgements, names, waveform chunks, bounce progress, a 35-byte status frame, file replies (`F0 41 7A 7A` status, `F0 41 7A 02` data) | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| L6 | `12 60 E0 05 FE 66 00 00 …` | connect and keepalive, about every 500 ms; without it the unit leaves its remote screen after a few seconds. [moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md) reads the reply as a status giving the project, bank, selected pad, play position and whether the sequencer runs | reported |

### MKII serial link: short commands (opcode after the 4-byte header)

| ID | Opcode | Function | Tag |
|---|---|---|---|
| C1 | `3A` | press EXIT | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C2 | `8E`, `8F` | start and stop auditioning a pad (0–159, banks A–J) | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C3 | `91` | allocate or delete a pad's sample | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C4 | `92` | initialise a project, its samples or its patterns | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C5 | `95`, `AD`, `AE`, `AF` | copy or swap pads; copy, move and delete patterns | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C6 | `98`, `A3`, `A9` | truncate, normalise, emphasise a pad's sample (destructive) | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C7 | `9A`, `FD` | select a project (0–15); read its name and details | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C8 | `9C` | read waveform data of a pad by channel, in 8 KB chunks, for display | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C9 | `9D` | end the session (takes the unit off its remote screen) | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C10 | `9F` | refresh a pad after a file was written for it | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C11 | `AB` | ask whether a pad holds a sample | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C12 | `B7`, `B8` | prepare and run a multipad bounce of a pattern, rendered by the unit in real time | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| C13 | `FB`, `FC` | open and close a file-transfer session | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |

### MKII serial link: parameters (`13 60 E0 05` frames)

| ID | Target | Parameters | Tag |
|---|---|---|---|
| P1 | pad (`F7 7F 00 00`) | start, end, level, gate, loop, mute group, BPM sync, BPM × 100, fixed velocity and time-stretch type, one-shot, pitch coarse and fine, direction, time stretch, vinyl, pan, pad link, bus assign, roll, attack/hold/release, groove type, rate and humanize; values little-endian | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| P2 | screen pad selection (`F8 7F 00 00`) | which pad the unit shows | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| P3 | project (`1A 00 00 00`) | project tempo, bank tempos A–J, bank volumes A–J | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| P4 | pad block on channel 5 | the whole 43-field record of a pad, the same structure as in `PADCONF.BIN` (see [file-formats.md](https://wiki.jamtronix.com/sp-404/file-formats/index.md#padconfbin-mkii)) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |

### MKII serial link: file channel (`F0 41 7A 03 op`)

| ID | Op | Function | Tag |
|---|---|---|---|
| E1 | `00` | open by path, with mode flags (`00 00` read, `0C 02` create and write); the unit returns a one-byte handle | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| E2 | `03`, `04`, `07` | close, read (about 20 KB per reply), seek | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| E3 | `06` | write; the last chunk carries flag `40`, which commits it to flash | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| E4 | `0A` | delete | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| E5 | `12`, `13` | query and stat; meanings not settled | reported ([iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| E6 | paths | the unit's storage under the prefix `/SP404REMOTE//` (the string is in APP1 5.52: code), then `ROLAND\SP-404MKII\PROJECT_nn/…`; the SD card at `/` (its `IMPORT`, `EXPORT` and backup folders and its root). [TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2) also lists directories and copies at about 2 MB/s | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |

### MKII internal link (main processor to BMC)

| ID | Message | Function | Tag |
|---|---|---|---|
| B1 | DT1 packets (`F0 41 … 12 addr data sum F7` form) | effect type per slot at `02 02 00`-based addresses, parameters at `03 …`; Roland checksum | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| B2 | `01 FE code value`, `01 FF code arg` | BMC commands and a service channel: status, two version strings, an acknowledge, the SHIFT key (`01 FF FF 01` pressed, `01 FF FF 00` released) | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| B3 | RQ1 for an effect type | no reply was seen on the one unit tried | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| B4 | MIDI from the USB port | reaches the main processor through the same packet table as the BMC's packets, so incoming USB MIDI passes through the BMC | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); inferred |

### Remote panel

The MKII is not a remote front panel: MIDI notes, CCs and program changes play pads, set effects and choose patterns
(documented), and the serial link presses EXIT ([C1](#C1), reported), but no screen read has been published or found in
5.52's strings, which hold only stored images (start-up and screen-saver bitmaps). [littletools404/404busdriver](https://github.com/littletools404/404busdriver)
works with documented MIDI messages alone: its page asks the browser for MIDI without SysEx access (reported, from its source).

## How it was found

| ID | Finding | How | Tag |
|---|---|---|---|
| H1 | U1–U3 | USB captures of Roland's app, strings in its binary, and tools that then drove a real unit ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2), tested on 5.52; [iare-digital/open404](https://github.com/iare-digital/open404), on 5.51) | reported |
| H2 | U4 | disassembly of the 5.52 system program, an emulator, and runs of modified firmware on a unit ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab)) | reported |
| H3 | U5 | listening to the USB MIDI port while playing the unit ([moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md)) | reported |
| H4 | U7, U8 | strings in Roland's 5.52 APP1, read by us ([R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does any model answer a Universal Identity Request, and with what bytes? |
| Q2 | Is the `F0 41 7A` header of the file channel accepted on USB MIDI as well, or only inside the serial frames? |
| Q3 | Which MIDI CC map is right for the effect knobs: Roland's chart or the one in [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)? |
| Q4 | Can the serial link press keys other than EXIT, or read the screen? |
| Q5 | Does the SX or the SP-404 react to SysEx at all? |
| Q6 | What bytes make up the MKII's Serato handshake ([U7](#U7)), and on which port it runs |
