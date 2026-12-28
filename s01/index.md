# Akai S01

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Electric Co.) |
| I2 | Model(s) covered | S01 MIDI digital sampler, a 2U rack unit |
| I3 | Firmware studied | OS 1.0, the version on the dump's labels (an owner's 2011 notes give the same: reported, [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=12827)), read off line: both 32 KB EPROMs, the program's reset and interrupt paths, the MIDI parser and the whole SysEx dispatch. Addresses in this folder are of that build |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1992: the MIDI chart is dated September 1992 (documented), reviews appeared in November and December 1992 (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)); [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01) gives 1993, a conflicting report (reported); the image carries no date, version or product string (code) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Two 27C256 EPROMs, 32 KB each, not interleaved [code]; the CPU program at `0x8000`–`0xFFFF` in one, data tables in the other ([boot-and-firmware.md](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md#firmware-images)) [code]; with no disk the unit plays a default program from them (documented: [operator's manual, p. 20](https://www.manualslib.com/manual/3337195/Akai-S01.html?page=20)) |
| I10 | Update path | New EPROMs [inferred]; no maker's update was found, and no loader over MIDI or from disk was found in the code ([boot-and-firmware.md](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md#U1)) [code] |
| I11 | Tools to start with | Ghidra with a MELPS 740 module, [Ghidra-Rare's M740](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Mitsubishi-M740), with the program loaded at `0x8000` [code]; [MAME's m740](https://github.com/mamedev/mame/blob/master/src/devices/cpu/m6502/m740.cpp) CPU core, though no S01 emulation is known; [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) takes its floppies as raw images (reported) |
| I12 | Hazards | Akai SysEx edits change parameters as their bytes arrive, without a reply ([midi-undocumented.md](https://wiki.jamtronix.com/s01/midi-undocumented/index.md#U2), code); a received bulk dump presumably overwrites memory (inferred); no memory write or jump command was found in the commands decoded (code), and no test mode; the manual gives no warning ([menu-map.md](https://wiki.jamtronix.com/s01/menu-map/index.md#K2)) |
| I13 | How a custom build gets in | A new program EPROM: the CPU runs from the second chip at `0x8000`–`0xFFFF`, its reset vector at `0xFFFC` [code]; nothing in the code loads a program from MIDI or disk ([U1](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md#U1), inferred); untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the MIDI chart and the bulk dump procedure restated; the S01's own SysEx format was never published; where the code differs | [midi-documented.md](https://wiki.jamtronix.com/s01/midi-documented/index.md) |
| S2 | Undocumented MIDI | the Akai SysEx command set read from the code: seven write-only commands editing 24 parameters shared with the panel; Sample Dump Standard device IDs | [midi-undocumented.md](https://wiki.jamtronix.com/s01/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU (Mitsubishi MELPS 740), the two EPROMs, the vectors and the RAM used by the MIDI parser, from the code; the sound chips not identified | [hardware.md](https://wiki.jamtronix.com/s01/hardware/index.md) |
| S4 | Boot and firmware update | the image layout and the reset path from the code: no self-test, no keys read at power-on; ALL1 from disk or a default program with a test tone (documented) | [boot-and-firmware.md](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what the disks hold; not decoded | [file-formats.md](https://wiki.jamtronix.com/s01/file-formats/index.md) |
| S6 | Menu map | the play, edit, record and dump modes and the seven-column parameter matrix; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/s01/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The S01 has **its own SysEx format** under model byte `57`, for a sample file or all other settings, besides MIDI Sample Dump Standard; it answers a dump request; the manual refers readers to an Akai dealer for the formats | documented (owner's manual) |
| F2 | 8 voices, 8 samples in memory, 16-bit at a fixed 32 kHz, mono; 1 MB, 2 MB with the EXM01 board | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| F3 | It loads samples (not programs) from S1000 and S1100 disks. Whether it reads S900 and S950 samples, the two 1992 reviews disagree | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001), [Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| F4 | No SCSI, no filter, no LFO, one mono output; the display is three LED digits and a lit matrix of parameters | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)) |
| F5 | Two MIDI inputs chosen by a front-panel switch | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| F6 | The program is built in: with no disk the unit loads a **default program with a test tone in bank 1**; with a disk it loads the file ALL1 at power-on | documented ([operator's manual, p. 20](https://www.manualslib.com/manual/3337195/Akai-S01.html?page=20)); inferred (in ROM) |
| F7 | **The CPU is a Mitsubishi MELPS 740**, a 6502 derivative: its own instructions (`CLT` at `0x8004`, then `LDM`, `SEB`, `CLB`) run in the reset code. The exact part is not identified | code |
| F8 | **Two 27C256 EPROMs, not interleaved**: the second holds the program at `0x8000`–`0xFFFF` with the vectors at the top; the first holds data tables, its address window not found. About 5.8 KB of the program chip is code, in 77 functions | code |
| F9 | **The MIDI parser** is the serial receive interrupt (`0xA748`): running status, System Real-Time bytes dropped, and an 8-entry table by status class; one handler is shared by poly and channel pressure | code ([midi-documented.md](https://wiki.jamtronix.com/s01/midi-documented/index.md#where-the-unit-differs-from-the-documents)) |
| F10 | **The SysEx surface** has two paths: Akai `47` with a command byte below `0x0E`, of which **seven (4, 5, 6, 7, 9, 10, 13) are live real-time parameter edits, write-only**, on **24 parameters the panel edits too**; and the universal **Sample Dump Standard** (`7E`), for the unit's device ID or `0x7F` | code ([midi-undocumented.md](https://wiki.jamtronix.com/s01/midi-undocumented/index.md#messages)) |
| F11 | **Test mode: none found**: no test or service strings, and the reset path does a plain set-up with no self-test and no key read. The main loop's key scan was not traced in full | code |
| F12 | **Remote panel: none found in the commands decoded**: no SysEx among them reads the display or presses a key; the Akai commands only write parameters. Command 0's end-of-message routine and the Sample Dump handlers are not decoded | code |

The S01 shares no known hardware with the [S1000](https://wiki.jamtronix.com/s1000/index.md) or [S3000](https://wiki.jamtronix.com/s3000/index.md) families beyond reading their disks.

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s01/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
