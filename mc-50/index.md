# Roland MC-50 and MC-50mkII

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the MC-50 Micro Composer and the MC-50mkII, which adds Standard MIDI File load and save and a REMOTE sync setting; the MC-500 (and MC-500mkII, MC-300), whose system programs load from disk, as related models |
| I3 | Firmware studied | none read. The MC-50's mask ROM revision change at serial ZB74000 from Roland's [MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9); one image per model named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp), the mkII's labelled version 0060 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | MC-50 1990, MC-50mkII 1992 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)); the MC-50 service notes are dated June 1990 and the mkII addendum 1992 (documented: [service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html), [addendum](https://static.roland.com/assets/media/pdf/MC-50MKII_AD.pdf)) |
| I8 | Latest official firmware | not found; Roland issued no update file. The MC-50 had one ROM change in service ([service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9), documented) |
| I9 | Program storage | Super-MRC and Super-MRP in a 4-Mbit mask ROM, LH534H (documented); from the [MC-50 service notes parts list](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=3), IC9 by its change notice; whether it is socketed is not stated ([V1](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#V1)) |
| I10 | Update path | Mask ROM swap by a service centre only (inferred); the MC-50's one documented change is a new ROM from serial ZB74000 ([V3](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#V3), documented) |
| I11 | Tools to start with | Ghidra Z80/Z180 for the HD64180 (documented CPU); [MAME roland_mc50](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) is a skeleton, not working (reported); [roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools) reads song files (reported) |
| I12 | Hazards | Song memory is DRAM, lost at power-off (documented); see the [owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf). Restart erases all songs ([K5](https://wiki.jamtronix.com/mc-50/menu-map/index.md#K5)); disk Initialize erases a disk ([K3](https://wiki.jamtronix.com/mc-50/menu-map/index.md#K3)) |
| I13 | How a custom build gets in | A system disk, booted with key 3 held at power-on (documented, [B3](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#B3)); Roland's MRB-500 boots this way. Roland still issues MC-series system disks (MRM-500 for the MC-50; MRC-300/500 for the older MCs) as SDISK images with its SDISK writer ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)), so maker-issued disks exist to study, and one third-party system disk has been announced ([QUALEA-500](https://github.com/bretikov/QUALEA-500), reported); their layout and what the loader checks have not been read; the ROM is untouched, so a power cycle without the disk undoes it (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Roland publishes: the Super-MRC and Super-MRP implementation and charts; there is no SysEx of the unit's own | [midi-documented.md](https://wiki.jamtronix.com/mc-50/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/mc-50/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and parts from the service notes; a memory and I/O map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) | [hardware.md](https://wiki.jamtronix.com/mc-50/hardware/index.md) |
| S4 | Boot and firmware update | **power-on keys for a system disk and the ROM version**, a factory test program (from a test disk on the MC-50, built in on the mkII), the MC-50's ROM change | [boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the song file's layout reported by [roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools); disk limits documented; the disk layout unresolved (Roland's own or FAT12, two readings); the system-disk format not read | [file-formats.md](https://wiki.jamtronix.com/mc-50/file-formats/index.md) |
| S6 | Menu map | the five modes and their function menus, power-on keys and the test program, from Roland's documents; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/mc-50/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A disk boot path in a ROM machine**: holding numeric key 3 at power-on, or Mode 4's Restart, starts a system program from a system disk instead of the ROM's Super-MRC; Roland sold MRB-500 and MRM-500 that way. The loader refuses a disk that is not an MC-series system disk, so it checks something on the disk | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf); MRM-500 from [Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/), which still issues it as an SDISK image); what it checks not known |
| F2 | The MC-50's factory test program boots from a test disk at power-on and shows its own version and the ROM revision; the mkII has the test program in ROM, started by two keys held at power-on | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6), [MC-50mkII service notes](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)) |
| F3 | CANCEL + 0 held at power-on shows the ROM version and its date on an MC-50 | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)); key names read from a poor scan |
| F4 | A Hitachi HD64180R1F6 (Z180 family, 10 MHz crystal) runs everything: a 4-Mbit mask ROM, 256 KB of DRAM (two MSM514256), a WD1772 floppy controller (HD63266 on the mkII), a Mitsubishi I/O gate array and a Panasonic MN53015 FSK chip for tape sync | documented (service notes); addresses reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) |
| F5 | No SysEx of its own: SysEx is only recorded and played back. A setup reset (STOP + MIDI) and a tuning tone (UTIL 8) send fixed messages on all 16 channels | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |
| F6 | Song files: a fixed header with 24-bit little-endian pointers, eight track streams of 6-byte events at 96 clocks a beat, a rhythm pattern table and a tempo stream, with a catalogue file `MC500DIR.TNB` | reported ([roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md)) |

One custom system disk exists: [QUALEA-500](https://github.com/bretikov/QUALEA-500), a generative loop sequencer for
the MC-500 and MC-50, announced with its download still to come (reported, 29 Dec 2026). None is listed on
[altstrument](https://altstrument.org) or in the Roland section of
[Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#roland) (checked 28 Dec 2026).

Related: the [MPC60](https://wiki.jamtronix.com/mpc60/index.md) and [Linn 9000](https://wiki.jamtronix.com/linn-9000/index.md), other hardware sequencers of the time; the [QY70](https://wiki.jamtronix.com/qy70/index.md),
a later sequencer with a remote screen dump.

## Sources

[sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
