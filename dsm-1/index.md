# Korg DSM-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the DSM-1 rack sampler. The DSS-1 keyboard, its predecessor, is related and mentioned where its disks and design bear on the DSM-1 |
| I3 | Firmware studied | Version 13, read off line from three EPROM images: IC45 (boot, resident code and the TEST overlay), IC44 (main program) and IC9 (a further bank). Addresses in this folder are offsets in the named chip's image (base 0), except CPU addresses in the [memory map](https://wiki.jamtronix.com/dsm-1/hardware/index.md#memory-map). Also Korg's owner's manual and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/korg/dss-1), [Wikipedia](https://en.wikipedia.org/wiki/Korg_DSS-1)) |
| I8 | Latest official firmware | Version 13 is the build read (code: [V2](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#V2)); whether a later one shipped is not known, and no Korg version list was found |
| I9 | Program storage | three EPROMs, IC45, IC44 and IC9, 160 KB in all; the unit starts before any disk is read (documented: [V1](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#V1)); IC44 holds 32 KB twice and IC9 is mostly blank (code: [V5](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#V5)); whether the chips are socketed is not known |
| I10 | Update path | none found for owners; a change of program means changing chips (inferred: [U1](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#U1)); a third-party board upgrade was offered for a short time (reported: [U2](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra 12.2's built-in `z180` language, or radare2's `z180` decoder; base Z80 decoders reject the extended opcodes (code: [sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md#tools)); the CPU's MMU banking in [hardware.md](https://wiki.jamtronix.com/dsm-1/hardware/index.md#memory-map); [MAME z180](https://github.com/mamedev/mame/blob/master/src/devices/cpu/z180/z180.cpp) emulates the CPU core, and [MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp) maps the DSS-1 only; [R-Massive's converters](https://zine.r-massive.com/?p=6555) for the CopyQM disk images (reported) |
| I12 | Hazards | PCM data dumps and in-memory edits overwrite sample memory (documented: [X5](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#X5), [X13](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#X13)); write requests store the edit buffer over a program or combination (documented: [X9](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#X9)); the SysEx header is accepted in any mode (code: [W4](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#W4)); the factory TEST menu has WAVE RAM, floppy and Recover Memory items, and which of them write was not determined (code: [T1](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#T1)); nothing is kept over power-off, so a reload restores the unit (documented: [B3](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#B3)) |
| I13 | How a custom build gets in | New program EPROMs, as no update route was found (inferred: [U1](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md#U1)); untried. The code's bank layout is in [hardware.md](https://wiki.jamtronix.com/dsm-1/hardware/index.md#memory-map) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual: channel messages and the whole SysEx set (function IDs, formats, data encoding); the header checks, reply builder and parameter dispatch as the code has them | [midi-documented.md](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none decoded: the code read found a MIDI data monitor and the TEST menu's MIDI and HSI tests, and no screen read or key press in the handlers it mapped; not every function byte was traced | [midi-undocumented.md](https://wiki.jamtronix.com/dsm-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU, confirmed from the code as HD64180/Z180 family (exact part open); the three EPROMs, the MMU set-up, the CPU's logical map and its banks, the panel latch, the two serial channels (code); specifications and sockets from the manual; the DSS-1's chips and map from [MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp) for comparison | [hardware.md](https://wiki.jamtronix.com/dsm-1/hardware/index.md) |
| S4 | Boot and firmware update | Version 13 and the three images' layout, the reset and MMU set-up, and the factory TEST menu with its items (code); start-up from the manual; no Korg version list; update by EPROM swap | [boot-and-firmware.md](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk geometry reported; the two disk kinds, their directories and the protect flag documented; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dsm-1/file-formats/index.md) |
| S6 | Menu map | the eleven modes and their numbered functions, from the manual; the factory TEST menu's pages, from the code; a script can read and set the mode only | [menu-map.md](https://wiki.jamtronix.com/dsm-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The CPU is an HD64180 / Z180-family part**: IC45 holds 356 extended opcodes a plain Z80 rejects (`IN0`, `OUT0`, `MLT`, `TST`), IC44 62 and IC9 17, and the I/O ports they use are that family's on-chip register file: MMU, two ASCI serial channels, PRT timers, DMA controller, CSI/O. The two makers' parts share the instruction set and register map, so the code can't tell Hitachi's HD64180 from Zilog's Z180; a photo of the chip would settle the part and speed grade | code; code (negative: the part) |
| F2 | **The build is Version 13**: IC45 carries its own banner, `'87. 8.21 ver.13 : TEST`, in the TEST overlay (`0xDBF3`) | code |
| F3 | **A full factory TEST menu is in the firmware**: panel switches and LEDs, foot switch, data entry, input level, output jacks, a MIDI loop-back, the HSI, the floppy (2HD, single), WAVE RAM, trigger level, the VR1 to VR3 trims, noise level and Recover Memory. It is mode 7 of the main program's mode table, chosen by a panel key read at power-on; which keys was not pinned from the code | code |
| F4 | **The SysEx parser, as the code has it**: header checks for `42` (Korg) and `15` then a function byte; a reply builder that sends `42`, bytes from RAM and `F7`; parameter changes applied through two parameter tables; a mode the code names `MIDI REMOTE EDIT`. No mode flag guards the header match | code |
| F5 | **No stock screen read or key press over MIDI** was found: the panel is read from a latch that the code seen doesn't let MIDI write, and the handlers mapped hold no display dump; not every function byte was traced | code (bounded) |
| F6 | **160 KB of ROM in a 64 KB address space**, through the CPU's MMU: a fixed 4 KB resident area, a 28 KB bank window switched by far-call thunks on the RST vectors, memory-mapped panel and control latches at `0x8000`–`0x9FFF`, and work RAM above | code; inferred (which chip is which bank) |
| F7 | **The SysEx set is fully documented**: Korg ID `42`, format `3n`, device ID `15`, with list, parameter and PCM dumps, parameter change, write requests and in-memory PCM edits (move, fill, reverse) | documented |
| F8 | **A Mode Data message reports the current mode and can switch the unit into a Remote Edit mode** that locks the panel (all but PLAY) and ignores non-SysEx MIDI; it also selects a combination and the program being edited | documented |
| F9 | Sample memory is 4 banks addressed by 19-bit word addresses over SysEx; PCM words are 12-bit, sent as two 7-bit bytes | documented |
| F10 | Disks are 3.5-inch HD, 80 cylinders × 2 sides × 10 sectors of 1,024 bytes (1,600 KB); it reads DSS-1 disks (5 sectors a track, DD) but writes HD only | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)); documented (DSS-1 loading) |
| F11 | The rear panel has an **HSI** (high-speed interface) socket, through which a host can also use the remote edit mode; its protocol is not documented, and the TEST menu has an HSI test that asks for it to be connected | documented; code (the test) |
| F12 | The DSM-1 departs from the DSS-1 it was developed from: the DSS-1 runs a µPD8085 main CPU with an HD63B03X for MIDI and the voices ([D1](https://wiki.jamtronix.com/dsm-1/hardware/index.md#D1)), the DSM-1's code is HD64180/Z180-family code | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)); code (the DSM-1) |
| F13 | No Korg version list or update procedure was found | — |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
