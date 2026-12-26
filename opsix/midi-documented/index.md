# Korg opsix: documented MIDI implementation

What Korg documents, restated in our own words. The last section says where the OS 3.1.2 code adds to it, and what
one unit (on an older OS) answered.

## Sources

| ID | Document | Used for |
|---|---|---|
| D1 | opsix / opsix SE / opsix module Owner's Manual, E6 (10/2023) | the MIDI chart, CCs, program change, sync settings |
| D2 | opsix Property Exchange MIDI Implementation, v1.0 (9 Sep 2025) | MIDI-CI messages, identity bytes |
| D3 | opsix Property Exchange Resource List, v1.0 (9 Sep 2025) | the Property Exchange resources |

Details and links in [sources.md](https://wiki.jamtronix.com/opsix/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Channels | one Global Channel (1–16) for notes, bend, pressure and CCs | documented |
| C2 | Ports | 5-pin DIN IN and OUT (no THRU); USB-B, class-compliant USB-MIDI | documented |
| C3 | MIDI-CI identity | manufacturer `42 00 00`, family `61 01` (LSB first), model `01 00` (opsix and opsix native), `1D 00` (mk II), `09 00` (SE), `14 00` (module) | documented |
| C4 | MIDI-CI version | message format `01` (v1.1); MUIDs are 28-bit random numbers, LSB first | documented |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note on/off | notes 0–127; on-velocity 1–127; off-velocity sent 1–64, received 0–127 but clipped at 64 | D1 | documented |
| M2 | Channel pressure | sent and received; poly pressure received (only the SE sends it) | D1 | documented |
| M3 | Pitch bend | sent and received, switchable | D1 | documented |
| M4 | Program change | 0–99 with bank select (CC 0/32): 500 program slots | D1 | documented |

### Control changes

| ID | CC | Function | Tag |
|---|---|---|---|
| CC1 | 0 / 32 | bank select MSB / LSB | documented |
| CC2 | 1 | modulation | documented |
| CC3 | 5 / 65 | glide time / glide mode (0 off, 64 legato, 127 on) | documented |
| CC4 | 7 / 10 / 11 | volume / pan / expression (received only) | documented |
| CC5 | 64 / 66 / 67 | damper / sostenuto (rx) / soft (rx) | documented |
| CC6 | 70 | algorithm | documented |
| CC7 | 71 / 74 | filter resonance / cutoff | documented |
| CC8 | 73 / 79 | attack / decay-release macro | documented |
| CC9 | 81 / 82 / 83 | effect 1 / 2 / 3 depth | documented |
| CC10 | 102–107 | operator 1–6 level | documented |
| CC11 | 108–113 | operator 1–6 ratio | documented |
| CC12 | 120 / 121 | all sound off / reset all controllers (rx) | documented |
| CC13 | 1–119 | usable as Virtual Patch sources; sendable from the motion sequencer | documented |
| CC14 | — | the Rx CC and Tx CC switches don't affect CC 1, CC 64 or CC 120 and up | documented |

### System messages

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | Clock, Start, Stop | sent and received; Clock setting Off / Intern / Extern / Auto (Auto falls back to internal after 500 ms without clock) | documented |
| Y2 | Song Position Pointer | neither sent nor received | documented |
| Y3 | Universal: Device Inquiry, Master Volume, Master Fine and Coarse Tune | received | documented |
| Y4 | DX7 32-voice bank dump | received: `F0 43 0n 09 …`, exactly 4,104 bytes with a valid checksum. The display asks before 32 programs are overwritten; it can't be confirmed over MIDI. Single-voice dumps are refused | documented; code (header, length) |

### MIDI-CI and Property Exchange

| ID | Message | Sub-ID 2 | Direction | Tag |
|---|---|---|---|---|
| X1 | Discovery / reply | `70` / `71` | both | documented |
| X2 | PE Capabilities inquiry / reply | `30` / `31` | rx / tx | documented |
| X3 | Get Property Data / reply | `34` / `35` | rx / tx | documented |
| X4 | Subscription / reply | `38` / `39` | rx / tx | documented |
| X5 | Invalidate MUID | `7E` | both | documented |

| ID | Resource | Content | Tag |
|---|---|---|---|
| R1 | DeviceInfo | maker, family, model and version (as text and as bytes) | documented |
| R2 | ChannelList | the global channel and current program; subscription sent when channel, program or name changes | documented |
| R3 | ProgramList | the 500 program names with bank and number; subscription sent when a program is saved | documented |
| R4 | X-ParameterList | the 22 CC-mapped parameters (operator levels and ratios, attack, decay, cutoff, resonance, algorithm, three effect depths, glide mode and time) with their CC and default; read-only | documented |
| R5 | X-ProgramEdit | the same 22 parameters' current values, with display text and unit; read-only | documented |

## Where the unit differs from the documents

W1–W3 are from the OS 3.1.2 code; W4 to W6 were tried on one unit, over USB-MIDI, whose OS is older:

| ID | Item | Finding | Tag |
|---|---|---|---|
| W1 | Master Volume | accepted only as exactly 8 bytes, `F0 7F <device or 7F> 04 01 ll mm F7`; the 14-bit value is squared to give the gain ((v/16383)²) | code (`0x00807f20`) |
| W2 | Other SysEx | apart from MIDI-CI and the universals, two handlers take SysEx: a DX7 32-voice bank dump (Y4) and the factory-test message ([midi-undocumented.md](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md)) | documented; code (`0x004f1300`) |
| W3 | Editing | Property Exchange is read-only (`canSet: none`) and covers 22 parameters; the program editor and librarian use a separate network API instead ([midi-undocumented.md](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md)) | documented; code |
| W4 | Identity Request | `F0 7E 7F 06 01 F7` is answered with `F0 7E 00 06 02 42 61 01 01 00 02 00 01 00 F7`: Korg `42`, family `61 01`, model `01 00` (opsix), version bytes `02 00 01 00`. Korg's DeviceInfo example (D3) gives `12 0 3 0` for OS 3.1.2, so the first byte reads as minor × 10 + patch and the third as the major version: **OS 1.0.2** on this unit (not yet compared with the version shown at power-on) | measured 17 Dec 2026; inferred (the version) |
| W5 | MIDI-CI Discovery | no reply within 2 s (one try). The manual (D1) gives MIDI-CI support from OS 3.1.0, so an OS 1.0.2 unit is not expected to answer | measured 17 Dec 2026; documented (OS 3.1.0) |
| W6 | USB on Windows 11 | the MIDI port is called `Generic USB MIDI` and MIDI works; the RNDIS network function shows a driver error until a driver is set up (the System Updater manual has the steps) | measured 17 Dec 2026; documented (the steps) |
