# Akai S3000XL family (S2000, S3000XL, S3200XL, CD3000XL)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Electric Co., Akai Professional) |
| I2 | Model(s) covered | S2000 (budget 2U model: a 16 × 2 character LCD, the OS loaded from disk), S3000XL, S3200XL, CD3000XL (with a CD-ROM drive). The earlier S2800, S3000, S3200 and CD3000 are in [s3000](https://wiki.jamtronix.com/s3000/index.md) |
| I3 | Firmware studied | none read here. Facts about OS 2.00 come from others who read or drove it: [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) (S2000) and [lentferj/s3ked](https://github.com/lentferj/s3ked) (S3000XL); addresses are theirs, for OS 2.00 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | S2000 and S3000XL 1995, reviewed in [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000) in November and [December](https://www.soundonsound.com/reviews/akai-s3000xl) 1995; CD3000XL reviewed in [January 1997](https://www.soundonsound.com/reviews/akai-cd3000xl) (reported). [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) gives 1993 for the S2000 and 1994 for the S3000XL and CD3000XL |
| I8 | Latest official firmware | OS 2.00 on every model (reported: [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| I9 | Program storage | XL models: the OS in a 512 KB 27C040 ROM; S2000: a 32 KB boot EPROM, the OS loaded from disk (reported: [P2](https://wiki.jamtronix.com/s3000xl/hardware/index.md#P2)) |
| I10 | Update path | XL: a new ROM, or a disk OS at SCSI ID 5 (reported: [U2](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#U2), [B4](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#B4)); S2000: a new OS floppy ([U1](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#U1)); OS 2.00 is the last |
| I11 | Tools to start with | Ghidra x86, 16-bit real mode, for the NEC V53 (reported: MAME); [MAME s3000](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) is not yet working, [S3000XL-VST](https://github.com/Tuth/S3000XL-VST) wraps it; [akaiutil](https://sourceforge.net/projects/akaiutil/) for disks (reported: [A11](https://wiki.jamtronix.com/s3000xl/sources/index.md#A11)) |
| I12 | Hazards | Several SysEx messages crash or hang the unit until a power cycle (reported: [U2](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#U2) to [U6](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#U6)); SETEX moves the exclusive channel ([D2](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#D2)); the S2000's boot chip hangs with no LCD fitted ([B1](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#B1)) |
| I13 | How a custom build gets in | a disk OS from a SCSI drive at ID 5, as [LA S3000XL](https://github.com/LA-2500/LA-S3000XL) is (reported: [U3](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#U3)); nothing writes the ROM, so removing the disk restores the stock OS ([U2](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#U2)); on the S2000 a patched OS floppy, as Rosetta OS ([U4](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md#U4)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Akai's S2000/S3000XL/S3200XL SysEx document restated (the multi messages), on top of the S3000 and S1000 sets | [midi-documented.md](https://wiki.jamtronix.com/s3000xl/midi-documented/index.md) |
| S2 | Undocumented MIDI | reported by others, much of it tried on hardware by them: a SCSI front panel in the stock S2000 OS, unchecked SysEx ranges, crashing values | [midi-undocumented.md](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level and I/O ports, from [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md) | [hardware.md](https://wiki.jamtronix.com/s3000xl/hardware/index.md) |
| S4 | Boot and firmware update | the S2000's boot chip and OS file, the XL's ROM and disk start, the wave memory tests, two third-party operating systems | [boot-and-firmware.md](https://wiki.jamtronix.com/s3000xl/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | as the S3000 family, plus the OS file and the multi | [file-formats.md](https://wiki.jamtronix.com/s3000xl/file-formats/index.md) |
| S6 | Menu map | the eleven modes and the tests; a script can change mode by SysEx (S3000XL) or press keys over SCSI (S2000), reported | [menu-map.md](https://wiki.jamtronix.com/s3000xl/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The stock S2000 OS has a remote front panel over SCSI**: command `20` presses and releases any key, turns the data wheel and jumps to a mode and page; there is no screen read | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)), tried on an S2000 by them |
| F2 | **The mode can be set over SysEx** on an S3000XL, as miscellaneous byte 91 (0 SINGLE, 8 GLOBAL, 9 SAVE, 10 LOAD); **11 crashes the firmware** | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)), tried on an S3000XL by them |
| F3 | **Extended SysEx reads are not range-checked**: past the last item they return the previous read's data, with no error; some out-of-range writes hang the unit | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| F4 | **The voice chip has a delay engine** the stock OS barely uses: one 65,536-sample line with 30 taps | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)), tried by them on an S2000 |
| F5 | Hidden wave memory tests: on the S2000 hold PAGE UP at power-on; on the S3000XL and CD3000XL press MARK/# and NAME, then +/< | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| F6 | **Third-party operating systems** built from the owner's own OS 2.00: [LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL) (S3000XL, from a SCSI disk) and [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) (S2000, from floppy) | reported |
| F7 | STAT reports `00 11` as the version of OS 2.00, and the S2000's OS file carries the same number | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)); that the two are the same number, inferred |

Earlier models: [S3000 family](https://wiki.jamtronix.com/s3000/index.md), [S1000 family](https://wiki.jamtronix.com/s1000/index.md).

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s3000xl/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
