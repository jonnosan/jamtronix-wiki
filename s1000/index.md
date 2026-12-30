# Akai S1000 family (S1000, S1000HD, S1000KB, S1000PB, S1100)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Electric Co., Akai Professional) |
| I2 | Model(s) covered | S1000 (rack sampler), S1000HD (with an internal hard disk), S1000KB (61-key keyboard version), S1000PB (playback only, no sampling), S1100 (enhanced rack model with effects and built-in SCSI), and the S1100EX expander where it is mentioned. The S1100 differs in places, and its rows say so |
| I3 | Firmware studied | S1000 OS 4.40 read here (the two OS EPROMs, even and odd bytes, joined into one 128 KB image; [sources.md](https://wiki.jamtronix.com/s1000/sources/index.md#R1)); addresses in this folder are for that image loaded flat at `0000:0000`, as the boot code runs it ([B7](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#B7)). Other version facts come from Akai's documents, [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) and owners' projects |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | S1000 1988, S1100 1990 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000), [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| I8 | Latest official firmware | S1000: 4.40; S1100: 4.30, the newest builds in [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) (reported) |
| I9 | Program storage | Two OS EPROMs, or an OS loaded into RAM from floppy or hard disk (documented); a disk OS newer than the ROM's is the one started ([boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#B4)) [inferred] |
| I10 | Update path | An OS floppy at power-on, or saved to the first volume of a hard disk (documented); chips for the ROM ([boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#U1) to U3) (documented) |
| I11 | Tools to start with | Ghidra, built-in `x86:LE:16:Real Mode` (code); the image loaded flat at `0000:0000` ([Ghidra quick start](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#ghidra-quick-start)); the CPU ([hardware.md](https://wiki.jamtronix.com/s1000/hardware/index.md#H1)); [MAME's s1000](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), not yet working (reported); [akaiutil](https://sourceforge.net/projects/akaiutil/) for disks and images (reported) |
| I12 | Hazards | Saving the OS to disk clears memory (documented); [boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#U1); SysEx deletes programs, keygroups and samples ([midi-documented.md](https://wiki.jamtronix.com/s1000/midi-documented/index.md#E14)) (documented); nothing writes the EPROMs, so removing the disk cures a bad disk OS ([U3](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#U3)) (documented; inferred) |
| I13 | How a custom build gets in | A patched disk OS, booted from a hard-disk image (reported); as [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced) does; booting without that disk undoes it ([boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#U4)) [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Akai's S1000 SysEx document restated from a transcription; no MIDI chart read | [midi-documented.md](https://wiki.jamtronix.com/s1000/midi-documented/index.md) |
| S2 | Undocumented MIDI | reported by others: SysEx and raw sample transfer over SCSI, name and number quirks. Our read of 4.40 maps the SysEx transmit side; the receive side, and any peek or poke, is not yet traced | [midi-undocumented.md](https://wiki.jamtronix.com/s1000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level, from the S1100 service manual and [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) | [hardware.md](https://wiki.jamtronix.com/s1000/hardware/index.md) |
| S4 | Boot and firmware update | OS versions, the ROM and disk boot rules from Akai's 1989 update notes, the S1100 hardware test mode; 4.40's boot code and its hardware test menu text, read here; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the floppy and hard-disk layout and the headers, as reported by [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) and others | [file-formats.md](https://wiki.jamtronix.com/s1000/file-formats/index.md) |
| S6 | Menu map | modes and the hardware test, from the documents; no script can navigate it over MIDI | [menu-map.md](https://wiki.jamtronix.com/s1000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A hidden hardware test**: after power-on, press MARK/# and NAME together (every LED lights), then +/<. It offers CPU and wave memory tests and ADC offset trims, and F8 reboots. The S1100 service manual describes it; whether the S1000 has the same is not stated | documented (S1100 service manual) |
| F2 | **The OS can come from disk.** Akai issued version 2.00 free on floppy in 1989; a disk OS in the drive at power-on, or saved to the first volume of a hard disk, starts instead of the one in ROM, unless the ROM holds the same version | documented (Akai UK, version 2.0 notes) |
| F3 | **SysEx and raw sample data travel over SCSI** with vendor commands `09`, `0C`, `0D`, `0E`, tried on an S1000 | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced/blob/main/akai_s1000_reverse_engineering/docs/SCSI_BRIDGE.md)) |
| F4 | **Third-party operating systems exist**, built by patching the owner's own OS 4.40 and booted from a hard-disk image: an enhanced OS with more MIDI control, and one that turns the sampler into a delay | reported ([HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced), [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)) |
| F5 | The CPU is an NEC V50; the voices come from a pair of Akai chips, ITP-L6009 and FLR-L6009, with interpolation coefficients in two ROMs of their own; the S1100 adds a Motorola DSP56001 for effects | documented (S1100 service manual); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| F6 | No remote front panel is known. The SysEx set is an editor and librarian protocol only | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| F7 | **OS 4.40 has a hardware test menu of seven items**: CPU and wave memory tests, DAC MSB trim, output offset trims, left and right ADC offset nulls and ADC MSB trim, plus a second engineering page that views waveforms by bit. That is more than the S1100 service manual lists (it leaves F3, F4 and F7 unused, [K1](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#K1)). How the 4.40 code enters it is not traced | code (the menu text in the 4.40 image) |
| F8 | **The ROM boot code copies the whole OS into RAM** and runs it from address 0: the EPROMs sit at `0xE0000`–`0xFFFFF`, a short routine at `0xF8F40` copies both 64 KB halves to `0x00000` and `0x10000`, and jumps there. No checksum test was seen on that path | code |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s1000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
