# Akai S3000 family (S2800, S3000, S3200, CD3000)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Electric Co., Akai Professional) |
| I2 | Model(s) covered | S2800 (2U, two assignable outputs), S3000 (3U, eight outputs), S3200 (the top model: reverb, a second filter, a third envelope), CD3000 and CD3000i (with a CD-ROM drive). The later XL models (S2000, S3000XL, S3200XL, CD3000XL) are in [s3000xl](https://wiki.jamtronix.com/s3000xl/index.md). [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) says the S3200, like the S2000, is built on the XL hardware rather than the S3000's (reported); it is kept here because it was launched with the S3000 in 1993 and shares its SysEx document |
| I3 | Firmware studied | none read. Version facts come from [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and reviews; no addresses here come from our own reading of an image |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1993: S2800 and S3000 on sale by February, S3200 and CD3000 due in May and June (reported: [Music Technology, Feb 1993](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| I8 | Latest official firmware | 2.0 for the S3000 and the CD3000i, the newest in [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) (reported); Akai issued a version 2.0 manual update for the S3000 and CD3000 (documented) |
| I9 | Program storage | Two 128 KB EPROMs, even and odd bytes, 256 KB in all (reported: [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)); the ROM sits at `0x0C0000`–`0x0FFFFF` at reset, and RAM can be switched in its place ([A2](https://wiki.jamtronix.com/s3000/hardware/index.md#A2)) |
| I10 | Update path | Replacing the two OS EPROMs (inferred); nothing else is known to write the OS ([U1](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#U1)); whether an OS can load from disk, as on the S1000, is open ([B3](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#B3)) |
| I11 | Tools to start with | [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), not yet working (reported); [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) packages a patched MAME with the S3000 and S3000XL (reported); Ghidra's x86 setting for the V53 (inferred from the reported CPU, [P1](https://wiki.jamtronix.com/s3000/hardware/index.md#P1)); [akaiutil](https://sourceforge.net/projects/akaiutil/) for disks and [lentferj/s3ked](https://github.com/lentferj/s3ked) over SysEx (reported) |
| I12 | Hazards | SysEx deletes programs, keygroups and samples (documented); the S1000 set, `F0 47 cc 12 48 …` ([midi-documented.md](https://wiki.jamtronix.com/s3000/midi-documented/index.md#inherited-from-the-s1000)); byte-offset writes with the recalculation held back can leave the unit undefined until resent ([V3](https://wiki.jamtronix.com/s3000/midi-documented/index.md#V3)) |
| I13 | How a custom build gets in | New OS EPROMs (inferred); no third-party OS is known ([U3](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#U3)); an OS loaded into the RAM that can replace the ROM window is possible but not shown ([B3](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#B3), inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Akai's S2800/S3000/S3200 SysEx document restated from a transcription, on top of the S1000 set | [midi-documented.md](https://wiki.jamtronix.com/s3000/midi-documented/index.md) |
| S2 | Undocumented MIDI | reported by others only; none read from firmware | [midi-undocumented.md](https://wiki.jamtronix.com/s3000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level, from [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and reviews | [hardware.md](https://wiki.jamtronix.com/s3000/hardware/index.md) |
| S4 | Boot and firmware update | OS versions and the wave memory test; how an update is installed is only partly known | [boot-and-firmware.md](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the S3000 disk directory and headers, reported by [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) | [file-formats.md](https://wiki.jamtronix.com/s3000/file-formats/index.md) |
| S6 | Menu map | modes and the test, from the documents; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/s3000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A hidden wave memory test**: after booting, press MARK/# and NAME together (every LED lights), then +/< | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)); the same keys as the S1100's documented test |
| F2 | **SysEx is meant as full remote control**: Akai's document says anything done from the panel should be possible by SysEx, by byte offset into every header, and two flag bits let a sender hold back the screen update or the recalculation | documented (S2800/S3000/S3200 SysEx document) |
| F3 | The S3000's built-in effects without the EB16 board are probably made by the voice chip's own delay line and spare voices: a review found that chorus and pitch shift cost five voices and delay two | inferred, from [Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525) and the S2000 work of [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) |
| F4 | The CPU is an NEC V53 and the voices an Akai L7A1045 (L6028), the chip of the MPC3000 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| F5 | A new disk directory holds 512 items a volume; S1000s and S1100s could not read it until an update | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html), [Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |
| F6 | No remote front panel is known: no key press or screen read over MIDI | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |

Later models: [S3000XL family](https://wiki.jamtronix.com/s3000xl/index.md). Earlier: [S1000 family](https://wiki.jamtronix.com/s1000/index.md).

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s3000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
