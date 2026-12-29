# Alesis MMT-8

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the MMT-8 multi-track MIDI recorder (an eight-track part-and-song sequencer). It shares its board design, its 8031 CPU and its tape and SysEx schemes with the [HR-16](https://wiki.jamtronix.com/hr-16/index.md) drum machine |
| I3 | Firmware studied | none read. Software history 1.02 to 1.11 from Alesis's MMT-8 service manual 1.00 ([ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html)); builds 1.08, 1.09 and 1.11 named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp). A full disassembly and decompilation of 1.11 is public in [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (reported) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1987 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)); first production software dated 1 Nov 1987 (documented: [service manual](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=11)); reviewed with the HR-16 in [Music Technology, Sep 1987](https://www.muzines.co.uk/articles/alesis-hr16-drum-machine-and-mmt8-midi-recorder/2078) and alone in [Sound On Sound, Jan 1988](https://www.muzines.co.uk/articles/alesis-mmt-8-midi-recorder/3459) |
| I8 | Latest official firmware | 1.11 (documented: the service manual's parts list names the EPROM as V1.11, [page](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=40)); its history page is dated 31 Oct 1990 ([page](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=13)) |
| I9 | Program storage | 27C256 EPROM (U12), 32 KB, on an 80C31; socketed by [altstrument](https://altstrument.org/devices/alesis-mmt-8/) (reported); part 2-19-0256, documented ([V1](https://wiki.jamtronix.com/mmt-8/boot-and-firmware/index.md#V1)); the [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#installing) allows that some may be soldered |
| I10 | Update path | EPROM swap only (inferred: no loader is documented); 1.11 is the last ([U1](https://wiki.jamtronix.com/mmt-8/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra 8051 for the 80C31; [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) has a Ghidra project, the 1.11 disassembly, decompiled C and a simulator that runs the unmodified image with the panel and MIDI (reported); the [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) emulator and CLAP plug-in (emu8051) runs 32 KB images (reported); [MAME mmt8](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) is not working (reported); [OpenMMT-8](https://github.com/uAdvanced/openmmt-8)'s `hw.h` and [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)'s I/O table are ready I/O maps ([hardware.md](https://wiki.jamtronix.com/mmt-8/hardware/index.md#memory-map)) |
| I12 | Hazards | A received SysEx dump replaces all memory without asking (documented: [D10](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#D10)); ERASE + PAGE UP + PAGE DOWN at power-on clears it ([K1](https://wiki.jamtronix.com/mmt-8/boot-and-firmware/index.md#K1)); dumps carry no checksum (reported: [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#saving-and-loading-songs)) |
| I13 | How a custom build gets in | a new 27C256 at U12, undone by refitting the original (reported); see [altstrument](https://altstrument.org/devices/alesis-mmt-8/). Three exist: [OpenMMT-8](https://github.com/uAdvanced/openmmt-8), [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/) and [SLOP-8](https://github.com/ewanuno/SLOP-8); save memory first |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI pages (chart poorly scanned) and the service manual's **memory dump format**, header `F0 00 00 0E 00` | [midi-documented.md](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found on the stock software; [SLOP-8](https://github.com/ewanuno/SLOP-8) adds a MIDI remote control | [midi-undocumented.md](https://wiki.jamtronix.com/mmt-8/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level from the service manual; addresses from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) and [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) | [hardware.md](https://wiki.jamtronix.com/mmt-8/hardware/index.md) |
| S4 | Boot and firmware update | software history 1.02–1.11 with dates; **two power-on key combinations** (clear memory; self test, reported); EPROM swaps | [boot-and-firmware.md](https://wiki.jamtronix.com/mmt-8/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **the whole user memory decoded by Alesis**: pointer tables, part and song records, 5- and 7-byte events | [file-formats.md](https://wiki.jamtronix.com/mmt-8/file-formats/index.md) |
| S6 | Menu map | the mode, function and hold-key pages from the owner's manual; a script can't press keys on stock software | [menu-map.md](https://wiki.jamtronix.com/mmt-8/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Three replacement programs exist** for the stock EPROM: [OpenMMT-8](https://github.com/uAdvanced/openmmt-8), a from-scratch C sequencer built with SDCC, with an emulator plug-in; [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/), a loop and pattern ROM from the same repository; and [SLOP-8](https://github.com/ewanuno/SLOP-8), a BPS patch for your own 1.11 image adding loop overdub and a MIDI remote control | reported |
| F2 | The 80C31 sees 64 KB of battery SRAM in its data space with the panel I/O at the top: track LEDs `FF02`, mode LEDs `FF04`, key rows `FF06`, LCD `FF08`–`FF09`; user memory runs from `0400` to `FF00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)); [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) reads `FF04` instead as a bank select for LED data written to `FF02` (reported); the `0400` offset and `FF00` end documented |
| F3 | Alesis documented the dump for programmers: header `F0 00 00 0E 00`, seven bytes in eight, then pointers to 100 parts and 100 songs, the part, track-event and song records, with event times in 1/384 notes: 96 clocks a beat | documented ([service manual](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=14), pages 14–19); also [redconfetti's copy](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed) |
| F4 | The dump has no request message: it is started from the panel (TAPE held, PAGE DOWN, RECORD), and a received one is loaded at any time, replacing memory | documented |
| F5 | Version 1.10 senses the footswitch's polarity at power-on ([page 12](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=12)); sustain off on every channel at stop came in 1.03, a version never released ([page 11](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=11)) | documented |
| F6 | The HR-16's self test showed "MMT-8" until its 1.03, so the two shared test code | documented (the [HR-16 service manual's software history](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=26); see the [HR-16 folder](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#software-history)); the sharing inferred |
| F7 | The 1.11 program has been disassembled and runs in a simulator: [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) finds both power-on combinations in the reset code, ERASE + PAGE UP + PAGE DOWN to clear memory and LOOP + QUANTIZE for the self test, whose steps are RAM, EPROM, LEDs, MIDI in/out and tape I/O | reported |

Related: [HR-16](https://wiki.jamtronix.com/hr-16/index.md), Alesis's drum machine on the same board design; [MC-50](https://wiki.jamtronix.com/mc-50/index.md), [QX5FD](https://wiki.jamtronix.com/qx5fd/index.md) and [Q-80](https://wiki.jamtronix.com/q-80/index.md), other late-1980s hardware sequencers.

## Sources

[sources.md](https://wiki.jamtronix.com/mmt-8/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
