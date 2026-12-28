# Akai S950

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Professional) |
| I2 | Model(s) covered | S950 MIDI Digital Sampler, 3U rack, with and without the IB-109 SCSI board. It is an updated [S900](https://wiki.jamtronix.com/s900/index.md), whose SysEx document, sample dump and disk format it shares |
| I3 | Firmware studied | ROM 1.0a, 1.2a and 1.2b, read off line (the reset loader, the trap monitor, the SysEx parser); other addresses in this folder are [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1988 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [polynominal.com](https://polynominal.com/akai-s950)) |
| I8 | Latest official firmware | ROM 1.2b, needed by the SCSI board (reported: [polynominal.com](https://polynominal.com/akai-s950), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); no dates found |
| I9 | Program storage | Two 32 KB EPROMs, low and high byte (reported); copied to RAM and run there at each reset ([boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#L2)) [code] |
| I10 | Update path | New EPROMs, 1.2b for the SCSI board (reported); [boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#U1); a system disk can take over from the ROM OS ([U2](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#U2)) (reported) |
| I11 | Tools to start with | radare2 as 16-bit x86, for the NEC V30 [code]; as in [sources.md](https://wiki.jamtronix.com/s950/sources/index.md#tools); [MAME's s950](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), not yet working (reported); [akaiutil](https://sourceforge.net/projects/akaiutil/) for floppies (reported) |
| I12 | Hazards | SysEx POKE writes anywhere in segment 0, and CALL runs any address [code]; [midi-undocumented.md](https://wiki.jamtronix.com/s950/midi-undocumented/index.md#U10); a panel key held at power-on may start a loader that waits on the MIDI port ([boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#L3)) [code; inferred] |
| I13 | How a custom build gets in | A boot disk; nothing is written to the unit, and starting without it brings the ROM OS back ([boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#B3)) (reported); [S950FX](https://s950fx.com) goes this way (reported); the reset loader takes code over MIDI into RAM, untried ([L3](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#L3)) [code] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the chart and the manual's MIDI pages; for SysEx, Akai points to the S900 document, which is restated in the [S900 folder](https://wiki.jamtronix.com/s900/midi-documented/index.md) | [midi-documented.md](https://wiki.jamtronix.com/s950/midi-documented/index.md) |
| S2 | Undocumented MIDI | the S900 librarian set plus an ungated poke / execute / peek memory interface, read from the ROMs; reachable over RS-232 as well as MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/s950/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, banked memory and options, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) and reviews | [hardware.md](https://wiki.jamtronix.com/s950/hardware/index.md) |
| S4 | Boot and firmware update | ROM versions, the boot disk route, two third-party systems; the reset loader and trap monitor, read from the ROMs | [boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the S900 filesystem plus high-density floppies, from [akaiutil](https://sourceforge.net/projects/akaiutil/) | [file-formats.md](https://wiki.jamtronix.com/s950/file-formats/index.md) |
| S6 | Menu map | functions, MIDI and DISK pages from the manual; the edit pages only in outline; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/s950/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The S900's features, disk OS updates included, are in ROM**: timestretch up to 999%, pre-trigger recording, automatic start point, crossfade looping, load while playing; velocity crossfade is gone | documented; reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| F2 | **It speaks the S900's pre-standard sample dump**, not the MIDI Sample Dump Standard; Akai claims dumps at twice the usual speed | documented |
| F3 | **The MIDI port's clock is a programmable timer channel**, not a fixed divider as on the S900, which is a plausible way to run MIDI faster than 31,250 baud between two S950s | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); the link to double speed inferred |
| F4 | Memory is banked: four 64 KB windows into up to 15 MB; the OS handles any multiple of 512 K words up to 7,680 K words, far beyond Akai's two 512 K-word boards | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| F5 | It reads S900 disks and S1000 disks (the extra bits ignored), double or high density | documented; reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| F6 | A third-party system boots from floppy in place of the ROM OS: [S950FX](https://s950fx.com) turns it into a real-time 12-bit processor | reported ([S950FX](https://s950fx.com)) |
| F7 | SCSI came by the IB-109 board, with ROM 1.2b | reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| F8 | **A program loader on the MIDI port at reset**: with a key held at power-on, every ROM version takes a length and up to 64 KB through the MIDI/RS-232 port into RAM and runs it; CPU faults open a debug monitor | code; the key inferred ([boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#reset-a-program-loader-on-the-midi-port)) |
| F9 | **An ungated memory interface over SysEx**: poke, execute and peek any location in the first 64 KB, with no mode or password gate (the device field is fixed omni). The S950's one 6850 ACIA is shared, so the whole SysEx surface is reachable over RS-232 as well as MIDI — the basis for a remote panel (read the display, inject a key) | code ([midi-undocumented.md](https://wiki.jamtronix.com/s950/midi-undocumented/index.md#messages)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s950/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
