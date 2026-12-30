# Roland MC-50 and MC-50mkII

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the MC-50 Micro Composer and the MC-50mkII, which adds Standard MIDI File load and save and a REMOTE sync setting; the MC-500 (and MC-500mkII, MC-300), whose system programs load from disk, as related models |
| I3 | Firmware studied | two 512 KB system ROM images, read off line: the MC-50's, which shows ROM version 0017 (dated 27 May 1990), and the mkII's 0060 (10 Jun 1993); both third-party dumps whose hashes match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)'s set ([sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md#R1)). The MC-50's ROM change at serial ZB74000 is from Roland's [MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | MC-50 1990, MC-50mkII 1992 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)); the MC-50 service notes are dated June 1990 and the mkII addendum 1992 (documented: [service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html), [addendum](https://static.roland.com/assets/media/pdf/MC-50MKII_AD.pdf)); the ROMs read carry 1990 and 1993 dates (code) |
| I8 | Latest official firmware | 0060 (ROM dated 10 Jun 1993), the mkII's ROM and the one a service centre fitted to MC-50s to add MIDI file load and save (reported, an owner's write-up, 2020; the date code); Roland issued no update file. The MC-50 had one ROM change in service ([service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9), documented) |
| I9 | Program storage | Super-MRC and Super-MRP in a 4-Mbit mask ROM, LH534H (documented); from the [MC-50 service notes parts list](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=3), IC9 by its change notice; soldered to the board, not socketed (reported, an owner's write-up, 2020; [V1](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#V1)) |
| I10 | Update path | Mask ROM swap by a service centre only (inferred); the MC-50's one documented change is a new ROM from serial ZB74000 ([V3](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#V3), documented) |
| I11 | Tools to start with | Ghidra's built-in `z180:LE:16:default` with our [quick start](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#J1) and labels (code); [MAME roland_mc50](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) is a skeleton, not working (reported); [roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools) reads song files (reported) |
| I12 | Hazards | Song memory is DRAM, lost at power-off (documented); see the [owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf). Restart erases all songs ([K5](https://wiki.jamtronix.com/mc-50/menu-map/index.md#K5)); disk Initialize erases a disk ([K3](https://wiki.jamtronix.com/mc-50/menu-map/index.md#K3)) |
| I13 | How a custom build gets in | A system disk, booted with key 3 held at power-on (documented, [B3](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#B3)); Roland's MRB-500 boots this way. Roland still issues MC-series system disks (MRM-500 for the MC-50; MRC-300/500 for the older MCs) as SDISK images with its SDISK writer ([Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)), so maker-issued disks exist to study, and one third-party system disk has been announced ([QUALEA-500](https://github.com/bretikov/QUALEA-500), reported); their layout and what the loader checks have not been read; the ROM is untouched, so a power cycle without the disk undoes it (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Roland publishes: the Super-MRC and Super-MRP implementation and charts; there is no SysEx of the unit's own | [midi-documented.md](https://wiki.jamtronix.com/mc-50/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: the ROMs hold no SysEx handling of their own (no Roland or universal header anywhere in either image) | [midi-undocumented.md](https://wiki.jamtronix.com/mc-50/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and parts from the service notes; memory and I/O map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp), borne out by the code: the floppy controller at I/O `C0`–`C3`, MIDI on the CPU's own serial channels, the MMU banking, the LCD port | [hardware.md](https://wiki.jamtronix.com/mc-50/hardware/index.md) |
| S4 | Boot and firmware update | **power-on keys for a system disk and the ROM version** (the version keys found in the code), a factory test program (from a test disk on the MC-50, built in on the mkII), the MC-50's ROM change; the boot read from the code, with a Ghidra quick start and labels | [boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the song file's layout reported by [roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools); disk limits documented; the disk layout unresolved (Roland's own or FAT12, two readings); the system-disk format not read | [file-formats.md](https://wiki.jamtronix.com/mc-50/file-formats/index.md) |
| S6 | Menu map | the five modes and their function menus, power-on keys and the test program, from Roland's documents; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/mc-50/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A disk boot path in a ROM machine**: holding numeric key 3 at power-on, or Mode 4's Restart, starts a system program from a system disk instead of the ROM's Super-MRC; Roland sold MRB-500 and MRM-500 that way. The loader refuses a disk that is not an MC-series system disk, so it checks something on the disk | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf); MRM-500 from [Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/), which still issues it as an SDISK image); what it checks not known |
| F2 | The MC-50's factory test program boots from a test disk at power-on and shows its own version and the ROM revision; the mkII has the test program in ROM, started by two keys held at power-on | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=6), [MC-50mkII service notes](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html?page=4)) |
| F3 | CANCEL + 0 held at power-on shows the ROM version and its date on an MC-50 | documented ([MC-50 service notes](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html?page=9)); key names read from a poor scan |
| F4 | A Hitachi HD64180R1F6 (Z180 family, 10 MHz crystal) runs everything: a 4-Mbit mask ROM, 256 KB of DRAM (two MSM514256), a WD1772 floppy controller (HD63266 on the mkII), a Mitsubishi I/O gate array and a Panasonic MN53015 FSK chip for tape sync | documented (service notes); addresses reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp)) and borne out by the code: the boot's RAM test covers 256 KB, and the floppy controller's commands go to I/O `C0` |
| F5 | No SysEx of its own: SysEx is only recorded and played back. A setup reset (STOP + MIDI) and a tuning tone (UTIL 8) send fixed messages on all 16 channels | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)); the ROMs hold no Roland (`F0 41`) or universal (`F0 7E`) header anywhere (code) |
| F6 | Song files: a fixed header with 24-bit little-endian pointers, eight track streams of 6-byte events at 96 clocks a beat, a rhythm pattern table and a tempo stream, with a catalogue file `MC500DIR.TNB` | reported ([roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md)) |
| F7 | **The system is a small BIOS plus an overlay system plus Super-MRC**, in one 512 KB ROM banked through the HD64180's MMU: an 8 KB start-up area always at `0000`; a BIOS linked to run at `E000`–`FFFF`, whose top 4 KB the start-up copies by DMA to the top of DRAM; and numbered overlays under an OVERLAY SYSTEM version 2.00 dated January 1990 | code ([boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#B1a)) |
| F8 | MIDI runs on the HD64180's own two serial channels: the ROM's MIDI check sends on channel 0 for OUT 1 and channel 1 for OUT 2 and listens on channel 0 for IN; both are set to 1/160 of the CPU clock, 31,250 baud at 5 MHz. The floppy controller, not MIDI, sits at I/O `C0`–`C3` | code; the 5 MHz clock inferred from the 10 MHz crystal ([hardware.md](https://wiki.jamtronix.com/mc-50/hardware/index.md#A6)) |
| F9 | Holding the ROM-version keys at power-on runs a short path in the always-mapped start-up area: version and date on the display, a RAM test, then a stop until the power is cycled. The MC-50 ROM also holds a four-item check menu (FSK, MIDI, disk, metronome); the mkII ROM holds the full test program, version 1.02 | code; which keys, documented ([K2](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#K2)) |
| F10 | No remote panel and no boot-time ROM checksum: nothing in either image reads the display or presses keys over MIDI, and the traced start-up checks only the RAM | code (start-up traced; overlays not all read) |

One custom system disk exists: [QUALEA-500](https://github.com/bretikov/QUALEA-500), a generative loop sequencer for
the MC-500 and MC-50, announced with its download still to come (reported, 29 Dec 2026). None is listed on
[altstrument](https://altstrument.org) or in the Roland section of
[Lapin/awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#roland) (checked 28 Dec 2026).

Related: the [MPC60](https://wiki.jamtronix.com/mpc60/index.md) and [Linn 9000](https://wiki.jamtronix.com/linn-9000/index.md), other hardware sequencers of the time; the [QY70](https://wiki.jamtronix.com/qy70/index.md),
a later sequencer with a remote screen dump.

## Sources

[sources.md](https://wiki.jamtronix.com/mc-50/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
