# Yamaha QX5FD

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | the QX5FD digital sequence recorder: eight tracks, 32 macros and a 3.5" disk drive. The QX5 of 1986, the same sequencer with cassette storage and no drive, is noted where its manual fills a gap (reported: [Yamaha Black Boxes: QX5](https://yamahablackboxes.com/collection/yamaha-qx5-sequencer/), August 1986 and cassette save; the QX5FD as a QX5 with a drive: [Yamaha Black Boxes: QX5-FD](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)) |
| I3 | Firmware studied | the 64 KB program mask ROM XE724B0, firmware V1.00 of 8 Jun 1988, read 29 Dec 2026 from a third-party dump ([sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md#firmware-builds-read)): the CPU, the fixed bank's start, self-test and MIDI receiver and sender, and the I/O it uses; the paged half was read only in part |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | July 1988 (reported: [Yamaha Black Boxes](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | One 64 KB Yamaha mask ROM, XE724B0, half of it paged into the CPU's space by a bank register (code; [hardware.md](https://wiki.jamtronix.com/qx5fd/hardware/index.md#memory-map)); a mask ROM can't be rewritten, so no field update exists (inferred) |
| I10 | Update path | not known; no update was found, and the drive loads only song files (documented: [Load/Save jobs](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#states)) |
| I11 | Tools to start with | the Ghidra-Rare HC11 module, `MC68HC11:BE:16:default`; our [quick start](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qx5fd/ghidra-labels.csv); Ghidra's own 6800 folder lacks it (code: the CPU); MAME's 68HC11 disassembler; no emulator of the unit: [MAME](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) has no driver (reported, 28 Dec 2026); a Gotek with [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) replaces the drive, Shugart jumper S0, HFE images (reported); [bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi) reads the related KSEQ format (reported) |
| I12 | Hazards | a received sequence dump overwrites tracks and macros (documented); it needs a matching device number; Load All, disk Copy and Format erase memory or disk ([K1–K4](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#take-care)); settings are lost at power-off ([B2](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#B2)) |
| I13 | How a custom build gets in | an EPROM in place of the mask ROM, at the board's ROM position (inferred); no custom firmware or loader is known ([U1](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#U1)) |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Yamaha publishes: the chart, the sequence bulk dump and dump request, and the MIDI settings | [midi-documented.md](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: the code takes Yamaha's ID `43` and the documented dump; no panel or display message. Sub-status `1n` is named as the unit's own but not described | [midi-undocumented.md](https://wiki.jamtronix.com/qx5fd/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; the CPU (a 68HC11) and the memory map from the code; the floppy controller and drive reported | [hardware.md](https://wiki.jamtronix.com/qx5fd/hardware/index.md) |
| S4 | Boot and firmware update | a hidden self-test at power-on, from the code; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the disk's limits and the in-memory track record from the manual; the file layout not decoded | [file-formats.md](https://wiki.jamtronix.com/qx5fd/file-formats/index.md) |
| S6 | Menu map | the four main modes and the eight job groups, with every job of the Load/Save, Setup and MIDI groups; edit jobs from the QX5 manual; a script can't navigate | [menu-map.md](https://wiki.jamtronix.com/qx5fd/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The whole sequence memory goes over SysEx**: `F0 43 0n 0A`, then blocks of at most 4,096 bytes, each with a two-byte count, the ASCII header `LM  NSEQ1`, nibble-split data and a checksum, and 100 ms between blocks; a dump request `F0 43 2n 0A F7` makes it send everything, in any mode but play, record or edit ([S1](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md#S1)) | documented ([QX5FD owner's manual](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 78–79) |
| F2 | In memory each track or macro is a record: `F0`, a record number (0–7 tracks, 8–39 macros), the events, `F2` ([L1](https://wiki.jamtronix.com/qx5fd/file-formats/index.md#L1)) | documented |
| F3 | The header names the NSEQ format, which the V50 and TQ5 also use; the SY synthesizers' KSEQ is derived from it ([bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi)). The V50 owner's manual describes NSEQ in its MIDI data format chapter, a lead for the event encoding ([Pekos Bill](http://pekos.blogspot.com/2010/01/)) | documented (header); reported (the family) |
| F4 | The drive is a 3.5" 2DD (720 KB) unit, reported to be a Toshiba ND-352S-A on a WD1772 controller ([H2, H3](https://wiki.jamtronix.com/qx5fd/hardware/index.md#H2)). A Gotek running [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) works in its place | documented (2DD); reported (the drive and controller; the Gotek) |
| F5 | Settings are not kept at power-off, unlike the QX5's: each disk file carries its setup, and Load Setup brings it back ([B2](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#B2)) | documented |
| F6 | **A 68HC11 runs it**, not the Hitachi 6301 of Yamaha's other gear of the time: decoded as an HC11 the code runs clean through 1,526 instructions and every branch, as a 6301 it breaks after 13. MIDI goes through an external 6850-type ACIA, not the HC11's own serial port; the ROM's top half is fixed at `0x8000`–`0xFFFF`, the bottom half paged in through a bank register | code |
| F7 | **A hidden self-test**: at power-on the code reads the panel's key matrix and, on three key patterns, starts one of three variants of a TEST PROGRAM V1.00 (1988.06.08) instead of the sequencer; which keys is not known | code |
| F8 | **No remote panel**: no message reads the display or presses a key; the key ports are inputs only | code |

Related: [QY70](https://wiki.jamtronix.com/qy70/index.md), a later Yamaha sequencer; [TX81Z](https://wiki.jamtronix.com/tx81z/index.md), the tone generator its manual's tutorial uses.

## Sources

[sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
