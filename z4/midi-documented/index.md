# Akai Z4 and Z8: documented MIDI implementation

The user guide describes the MIDI ports and what the sampler does with MIDI; it has no implementation chart. Akai also published the
*Z4/Z8/MPC4000 MIDI System Exclusive Protocol Specification*. That document was not read here: its command set is known through
[watzo/aksy](https://github.com/watzo/aksy), whose command tables follow it section by section, and those rows are tagged *reported*.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai, Z4/Z8 User Guide, version 1.0 ([Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN)) | ports, channels, MIDI settings | documented |
| R2 | Akai, Z4/Z8/MPC4000 MIDI System Exclusive Protocol Specification (copy at [manualmachine.com](https://manualmachine.com/akai/z4/14938661-protocol-specification)) | known only through [watzo/aksy](https://github.com/watzo/aksy) | reported |

Details in [sources.md](https://wiki.jamtronix.com/z4/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 5F <user reference> <section> <item> <data…> F7`: `47` Akai, `5F` the Z4, Z8 and MPC4000 | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| V2 | Replies | `4F` OK, `44` done, `52` reply with data, `45` error | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| V3 | Checksum | optional, turned on by `00 04` | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| V4 | Model | `04 04` answers 0 Z4, 1 Z8, 2 MPC4000 | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| V5 | Items | addressed by handle or by name; most commands act on the current item | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

## Messages

### Ports and channels

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| N1 | MIDI IN A, B | 32 channels, 1A–16A and 1B–16B; 128 parts in a multi | user guide | documented |
| N2 | MIDI OUT/THRU A, B | each either an output or a thru of either input, set in Utilities | user guide | documented |
| N3 | Program change | selects programs for the parts of a multi, and multis | user guide | documented |
| N4 | Q-Link | the knobs can send assignable MIDI messages, so moves can be recorded | user guide | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| N5 | Echo to MIDI Out | PLAY can send its note out | user guide | documented |
| N6 | Song playback | Standard MIDI Files play in Multi mode | user guide | documented |

### SysEx sections

| ID | Section | What it holds | Tag |
|---|---|---|---|
| E1 | `00` | SysEx settings: query, OK messages, item sync with the panel, checksums, screen updates during SysEx, echo, heartbeat, buffer size | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E2 | `04`, `06`, `07` | system: OS version, model, memory, clear memory, purge, compact; settings get and set | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E3 | `0E`–`17` | keygroups, zones, programs | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E4 | `18`–`1B` | multis | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E5 | `1C`–`1F` | samples | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E6 | `20` | disks, folders and files | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E7 | `24`–`27` | multi effects | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E8 | `28` | songs | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E9 | `2C` | front panel | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| E10 | `30`–`33` | recording: status, progress, arm | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

### Front panel (section `2C`)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `2C 01 <key>` | hold a key | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P2 | `2C 02 <key>` | release a key | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P3 | `2C 03 <signed byte>` | move the data wheel | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P4 | `2C 04 <knob> <value>` | set a Q-Link control | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P5 | `2C 10`, `2C 11` | hold or release a key given as a computer-keyboard code | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P6 | `2C 20 <x> <y>`, `2C 21 <x> <y>` | click or double-click at a screen position | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| P7 | `06 10 <0/1>`, `07 10` | set or read the front-panel lock-out | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

### Commands that change or erase

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `04 18` | clear the sampler's memory: every item | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| D2 | `1C 09`, `1C 0A`, `1C 0B`, `1C 18` | delete all, current, by handle or tagged samples | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| D3 | `20 17 <name>`, `20 29 <name>` | delete a folder, or a file or folder with everything in it, on disk | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| D4 | `20 2C …`, `20 2D …` with overwrite on | save over files of the same name | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| D5 | `06 30 <rate>` | set the system clock to 44.1, 48 or 96 kHz; at 96 kHz the polyphony halves | spec; user guide | reported ([watzo/aksy](https://github.com/watzo/aksy)); documented (polyphony) |
| D6 | `00 01 00` | turn the OK messages off; aksy calls it a command to use with care | spec | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

### Clock and transport

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | MIDI clock in | the LFOs can follow it, rate in note values | user guide | documented |
| Y2 | MIDI clock out, Start, Stop, Song Position | not stated in the user guide | — | documented (silence) |

## Where the unit differs from the documents

| ID | The specification | What is reported | Tag |
|---|---|---|---|
| W1 | every command is described | some are not implemented by the sampler, such as delete loop (`1C 49`) | reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| W2 | set the current item by name or handle | an invalid name or handle gives no error, and the current item stays as it was | reported ([watzo/aksy](https://github.com/watzo/aksy)) |

### The `F0 47` frame as OS 1.45 parses it

Read in the image off line (code); not tried on a unit. MIDI IN and ak.Sys USB command `0x10`
([midi-undocumented.md](https://wiki.jamtronix.com/z4/midi-undocumented/index.md#K6)) share this path.

| ID | Item | What the code does | Tag |
|---|---|---|---|
| X1 | Frame | `F0 47 <5E or 5F> <flags> <0 to 3 selector bytes> <sub-command> <data…> F7`; the `47` and `5F` are checked as literal bytes, and bits 5 and 6 of the flags byte give the number of selector bytes | code |
| X2 | `5F` | goes to the main command handler: the sub-command byte picks one of about 20 operations (seen: `00`, `04`, `06`, `07`, `20`, `2C`, `30`, `32`, `33`, `44`, `45`, `4F`, `52`, `60`–`65`, `68`, `69`, and a default), several of which dispatch again on a parameter type. The data layout of each was not decoded | code |
| X3 | `5E` | a real-time parameter change, handled at once and applied by the parameter code | code |
| X4 | Frame check | the message must be long enough and end in `F7`; no additive checksum is tested there (compare [V3](#V3)) | code |
| X5 | Replies | framed `F0 47 5F … 4F … F7` | code |
| X6 | Other bytes | bytes that are not an Akai SysEx frame go to the MIDI input queue, as from the MIDI sockets | code |
| X7 | Family | the same manufacturer byte and frame as the S5000/S6000's SysEx ([S5000 page](https://wiki.jamtronix.com/s5000/midi-documented/index.md)) | inferred |
