# Akai S5000 and S6000: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | S5000/S6000 MIDI System Exclusive Protocol Specification | version 2.10 | not found publicly; known through [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), which cites it | the SysEx command set (as reported) |
| D2 | S5000/S6000 Release Announcement and Improvements List, OS V2.0 | 25 Aug 2000 | [Internet Archive](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000) | OS 2.0, the USB board, ak.Sys (catalogue entry read) |
| D3 | S5000/S6000 V2.12 Operating System Upgrade | 11 Oct 2001 | copy at [manualmachine.com](https://manualmachine.com/akai/akaiprofessionals6000/27244599-akai-s5000-s6000-v212-operating-system-upgrade) | the 2.12 date (excerpt only) |
| D4 | ak.Sys User's Guide | version 1.70 | copy at [manualmachine.com](https://manualmachine.com/akai/aksys/14938673-operators-manual) | the OS Loader and the 2.10 requirement (excerpt only) |
| D5 | S5000/S6000 Operator's Manual | — | [Internet Archive](https://archive.org/details/manualzilla-id-7334038) | located, not read |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Models | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| R1 | OS v2.14 (with Akai's release note for it) | S5000 and S6000, one image | 1,048,576 bytes | `05e466a7a19e5abde1e53660e0069bf2fb34bb33f705841185883a78b5369402` | a community firmware collection |

The image itself is not published or linked here. All addresses in this folder are file offsets in this image, read
as relative x86-32 structure: functions, `call rel32` targets and jumps within a function resolve consistently when a
file offset is taken as the address. The code base is not 0: at file offsets `0x8940c` and `0x89421`, which the
SysEx dispatcher uses as table addresses, the image holds code, not tables. One data section is
placed: the string section loads at virtual = file − `0x97998`, found by assert and string-pointer clustering (under that
delta 140 immediates in the code land on string starts, against 34 for the next candidate; the `ak.Sys` string at
file `0xf0f16` is then virtual `0x5957e`). That delta applies to the string section only. The code section's delta,
where the opcode value table sits, and the run-time load base are not established. Where an address is given as the code uses it (an
operand pointing at a global or a table), the row says so.

## Tools

[Capstone](https://github.com/capstone-engine/capstone) in 32-bit x86 mode for the disassembly, with our own scripts
that place the code and strings in the image, list cross-references and opcode patterns, and extract tables. Ghidra's built-in
`x86:LE:32` language, used to check the code base.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools) | open replacement for ak.Sys over USB (macOS, Linux, Windows): transfers, disks, program and multi editors, a live front panel and meters. Its [protocol](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [file-format](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md) and [effects](https://github.com/tbxx/s5000-tools/blob/main/docs/effects.md) pages are the main source here |
| A2 | [watzo/aksy](https://github.com/watzo/aksy) | by Walco van Loon: Python control of Akai samplers over USB; the transfer framing, disk functions for the S5000/S6000, most of the Z-series command set |
| A3 | [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56) | MADLABZ OS 2.15: a third-party OS built from a rebuilt source of 2.14, with 50 fixes |
| A4 | [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition) | a closed-source OS based on 2.14 with auto sampling and auto looping, and a Windows USB updater; its [installation guide](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md) describes the boot and update |
| A5 | [Tubbritt/S56K-Editor](https://github.com/Tubbritt/S56K-Editor) | a closed-source Windows editor and librarian: remote panel, transfers, S1000/S3000 image import |
| A6 | [charlieamarch/Akai-S5000-S6000-Editor](https://github.com/charlieamarch/Akai-S5000-S6000-Editor) | a web app for managing samples and building programs |
| A7 | [cornelius-k/akp-maker](https://github.com/cornelius-k/akp-maker) | creates `.akp` program files |
| A8 | [Guspan-HP/S5000-Manager-HPStudio](https://github.com/Guspan-HP/S5000-Manager-HPStudio) | a file manager and remote panel over USB |
| A9 | [connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000) | lets Akai's ak.Sys run on 64-bit Windows over WinUSB |
| A10 | [Sound On Sound: Akai S6000 & S5000](https://www.soundonsound.com/reviews/akai-s6000-s5000) | by Paul White, January 1999: specifications, options, OS 1.00 |
| A11 | [Vintage Synth Explorer: Akai S5000](https://www.vintagesynth.com/akai/s5000) | the year and specifications |
| A12 | [Harmony Central: S5000/S6000 V2.1](https://www.harmonycentral.com/news/uncategorized/akai-s5000s6000-v21-offers-extensive-new-features-r7634/) | the OS 2.1 announcement |
| A13 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes `.akp`/`.akm`; [AKP notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_AKP_FORMAT.md) |
| A14 | [xplorer2716/XS56K](https://github.com/xplorer2716/XS56K) | a JUCE SysEx library aiming at every S5000/S6000 message, an MCP server and a partly built editor; reported run on an S5000 with OS 2.14 |

On every other page, link a project or write-up directly wherever it is mentioned.
