# Yamaha TX16W

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha. The replacement OS Typhoon is by NuEdge Development, Sweden |
| I2 | Model(s) covered | TX16W (rack sampler); Yamaha's OS and the third-party Typhoon OS, both loaded from floppy |
| I3 | Firmware studied | **Yamaha OS 2.06 read off line**: its resident program `T8WSYS.SYS` from the system floppy, for its load address, entry point, MIDI receive routines and I/O addresses [code] ([Ghidra quick start](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#ghidra-quick-start)); other facts from documents and other people's published findings. Program addresses in this folder are of 2.06 at its run-time address (file offset + `0x400`) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1988 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_TX16W), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w)); its MIDI chart is dated 24 Oct 1987 (documented) |
| I8 | Latest official firmware | Yamaha OS 2.06, offered by Yamaha with 1.1 and 2.04 (documented: [Yamaha's TX16W page, archived](https://web.archive.org/web/20070630034936/http://www.yamahasynth.com/products/tx16w/)); third-party: Typhoon 2000, the last Typhoon, free since 1 Jan 2000 (reported: [NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon.htm)) |
| I9 | Program storage | OS loaded from floppy at every power-on; only a boot loader is in ROM, a socketed 16 KB 27128 EPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#V1)) (reported) |
| I10 | Update path | Another system floppy at power-on; nothing inside the unit is written ([boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#U1)) (documented; inferred); Yamaha offered OS 1.1, 2.04 and 2.06 as disks ([V2](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#V2)) (documented) |
| I11 | Tools to start with | A 68000 disassembler; the boot file's header and load address are known ([boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#B3)) (reported); [Cyclone](https://soniccharge.com/download) emulates the whole unit running Typhoon 2000 (reported) |
| I12 | Hazards | Bulk data with memory protect off replaces voices and other memories (documented); [midi-documented.md](https://wiki.jamtronix.com/tx16w/midi-documented/index.md#E3); extra RAM boards are the usual cause of crashes blamed on a Typhoon disk ([boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#U5)) (reported) |
| I13 | How a custom build gets in | A `T8WSYS.SYS` file on a boot floppy; a 92-byte test built this way boots ([boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#B3)) (reported); another system disk undoes it, as for [Typhoon 2000](http://www.nuedge.net/typhoon2000/DownloadTyphoon2000.htm) ([U1](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#U1)) (documented; inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the chart and the manual's notes; Yamaha never published the SysEx layout to owners | [midi-documented.md](https://wiki.jamtronix.com/tx16w/midi-documented/index.md) |
| S2 | Undocumented MIDI | from OS 2.06's code: a Parameter Change receiver that writes five groups of parameters, the bulk dump format (`LM  8062`), and no send-on-request, screen read or key press | [midi-undocumented.md](https://wiki.jamtronix.com/tx16w/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, from a reverse-engineered description by [Oskar Enoksson and Magnus Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec) | [hardware.md](https://wiki.jamtronix.com/tx16w/hardware/index.md) |
| S4 | Boot and firmware update | boot ROM, the system file and its format; both OS lines | [boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk, wave file and file names, reported by others | [file-formats.md](https://wiki.jamtronix.com/tx16w/file-formats/index.md) |
| S6 | Menu map | the eight modes and their jobs, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tx16w/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The whole OS is a file on floppy**, `T8WSYS.SYS`; a 16 KB boot ROM only loads it. So the OS can be replaced by writing a disk, which is how Typhoon works | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)); documented (the OS loads from disk) |
| F2 | **Typhoon**, a complete replacement OS by NuEdge Development (Magnus Lidström and others): 1.0 in December 1993, Typhoon 2000 as freeware from 1 January 2000, the last version. It frees about 500 KB of wave memory and changes voice allocation, modulation, editing and file handling | reported ([NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm), [Typhoon FAQ](http://www.pierregander.com/typhoon/), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w)) |
| F3 | **Cyclone** ([Sonic Charge downloads](https://soniccharge.com/download)), by Sonic Charge (Magnus Lidström again), emulates the whole machine (68000, Yamaha voice and filter chips, converters, floppy) and runs Typhoon 2000; it cannot run Yamaha's OS | reported ([Cyclone FAQ](https://soniccharge.com/forum/topic/431-cyclone-faq?page=all)) |
| F4 | The disk is MSX-DOS FAT12 on 720 KB, with two sectors on track 0 side 1 numbered 0; Yamaha's OS refuses a disk without them | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| F5 | The manual says the unit sends and receives SysEx for front-panel switches, parameters and bulk data, but leaves the format to Yamaha on request. OS 2.06's code takes **Parameter Change messages that write any of five groups of parameters** and the bulk dumps it sends, never answers a request, and has no panel-switch message ([U5 to U8](https://wiki.jamtronix.com/tx16w/midi-undocumented/index.md#U5)) | documented; code |
| F6 | Typhoon has no SysEx at all besides the Sample Dump Standard | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/tx16w/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
