# Akai S900

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Professional) |
| I2 | Model(s) covered | S900 MIDI Digital Sampler, 3U rack. Its successor the [S950](https://wiki.jamtronix.com/s950/index.md) shares the sample dump, disk format and SysEx header, and is described in its own folder |
| I3 | Firmware studied | ROM 1.2a, read off line in part (the reset loader, the trap monitor, the SysEx command parser); 1.2c and disk OS 2.0 to 4.0 are known from others' work (below); other addresses in this folder are [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1986 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Akai_S900)) |
| I8 | Latest official firmware | ROM 1.2c, the last known EPROM set (reported: [R-Massive's S900 archive](https://zine.r-massive.com/akai-s900-archive/)); disk OS 4.0, the last known boot disk (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S900)) |
| I9 | Program storage | Two 16 KB EPROMs (27128, IC11 and IC12) with ROM 1.2a, or an OS booted from floppy (reported); at reset the ROM is copied to RAM and run there ([L2](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#L2), code); the ROM can be switched out, so a disk OS runs from RAM ([B3](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#B3), reported) |
| I10 | Update path | EPROM swap, or a disk OS 2.0 to 4.0 loaded at each boot (reported); the disk route writes nothing to the unit ([U2](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U2)); booting a disk needs ROM 1.2 ([V1](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#V1)) |
| I11 | Tools to start with | x86 16-bit real mode for the NEC V30, and [MAME's `s900` driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) (reported); the driver is not yet working ([sources.md](https://wiki.jamtronix.com/s900/sources/index.md#A1)); [akaiutil](https://sourceforge.net/projects/akaiutil/) for floppies and hard disks (reported) |
| I12 | Hazards | SysEx POKE and CALL write memory and jump with no gate; the device match is fixed to omni, so every unit answers ([G2](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#G2), code); five documented dumps overwrite programs, samples and settings ([midi-documented.md](https://wiki.jamtronix.com/s900/midi-documented/index.md#A9), documented); a key held at power-on runs an unchecked RS-232 program loader ([L3](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#L3), code, the key inferred) |
| I13 | How a custom build gets in | A boot floppy, as [SuperOS-900](https://superos303.com/doc/s900), [S900FX](https://s900fx.com) and [MADLABZ OS](https://github.com/nkrypth/madlabz-os-s900-s950) do (reported); undone by removing the disk; see [U3](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U3), [U4](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U4), [U5](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U5); or up to 64 KB over RS-232 at power-on, into RAM only ([L3](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#L3), code, untried); or new 27128 EPROMs ([U1](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#U1), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Akai's SysEx document for disk version 2.0 (Akai exclusive and the pre-standard sample dump), the chart, and the addendum on sending a sample from the panel | [midi-documented.md](https://wiki.jamtronix.com/s900/midi-documented/index.md) |
| S2 | Undocumented MIDI | a fourteen-opcode SysEx state machine read from ROM 1.2a: a librarian, plus an ungated peek / poke / call memory interface; corroborated by [SuperOS303](https://superos303.com/doc/s900); no unit tried | [midi-undocumented.md](https://wiki.jamtronix.com/s900/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, I/O ports and the memory map, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) | [hardware.md](https://wiki.jamtronix.com/s900/hardware/index.md) |
| S4 | Boot and firmware update | ROM versions and disk-booted OS versions, from others' reports; the reset loader and trap monitor, read from ROM 1.2a | [boot-and-firmware.md](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | floppy and hard disk filesystem, sample, program, drum and overall-settings files, from [akaiutil](https://sourceforge.net/projects/akaiutil/) | [file-formats.md](https://wiki.jamtronix.com/s900/file-formats/index.md) |
| S6 | Menu map | the eight functions and their pages, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/s900/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Akai's own SysEx document is public**: header `F0 47 cc ff 40`, eleven functions that read and write programs, sample parameters, drum and overall settings, and a name catalogue. The S900 never sends unless asked | documented |
| F2 | **Its sample dump is the Prophet 2000's, not the MIDI Sample Dump Standard**: no channel byte, so every sampler on the line answers; two Akai messages switch that reception on or off (in ROM 1.2a the device match is fixed to omni, so they reach every unit: [G2](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#G2), code). It talks directly to the S700, X7000 and S950 | documented |
| F3 | **A sample can be sent from the panel** with a key chord in EDIT SAMPLE (0 + ON + OFF, then PAGE down), told only in an addendum | documented |
| F4 | **The OS also answers peek, poke and call** SysEx messages (ops `0E`/`0C`/`0D`) that read and write memory and jump to an address, gated by the device match alone — an ungated remote debug surface, read from the opcode table and handlers. A CPU fault drops into a service engineer's memory monitor. Independently documented by [SuperOS303](https://superos303.com/doc/s900) | code; corroborated ([SuperOS303](https://superos303.com/doc/s900)) |
| F5 | The 1.2 EPROMs boot a newer OS from floppy at power-on; Akai's last boot disk is 4.0, and three third-party systems boot the same way: [SuperOS-900](https://superos303.com/doc/s900), [S900FX](https://s900fx.com) and [MADLABZ OS](https://github.com/nkrypth/madlabz-os-s900-s950) | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S900), [R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| F6 | **The CPU is an NEC V30** at 8 MHz; the boot ROM sits over the top half of RAM at reset and is switched out, so a loaded OS runs from RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); the consequence inferred |
| F7 | Velocity crossfade is done in hardware: soft and loud samples are read from two RAM banks at once and mixed by three lookup ROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| F8 | The RS-232 port takes every Akai exclusive message too, at up to 100,000 baud, by the manual; in the code the S900's RS-232 chip serves the boot loader only, so whether input reaches the SysEx parser on a running unit is open ([midi-undocumented.md](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#G3)) | documented; code |
| F9 | **A serial program loader at reset**: with a key held at power-on, ROM 1.2a takes a length and up to 64 KB over RS-232 into RAM and runs it, instead of its own OS | code; the key inferred ([boot-and-firmware.md](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#reset-a-serial-program-loader)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s900/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
