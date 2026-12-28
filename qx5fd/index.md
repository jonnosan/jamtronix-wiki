# Yamaha QX5FD

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | the QX5FD digital sequence recorder: eight tracks, 32 macros and a 3.5" disk drive. The QX5 of 1986, the same sequencer with cassette storage and no drive, is noted where its manual fills a gap (reported: [Yamaha Black Boxes: QX5](https://yamahablackboxes.com/collection/yamaha-qx5-sequencer/), August 1986 and cassette save; the QX5FD as a QX5 with a drive: [Yamaha Black Boxes: QX5-FD](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)) |
| I3 | Firmware studied | none read; a third-party dump of the program, labelled XE724B0, exists in an archive of EPROM images (reported), not read; no version list found. The MIDI implementation chart is dated 1 Mar 1988, version 1.0 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | July 1988 (reported: [Yamaha Black Boxes](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; no published source read names the CPU or program memory, and a service manual exists (reported: [Yamaha Black Boxes](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/) shows an original offered for sale) but no free copy was found online ([P1](https://wiki.jamtronix.com/qx5fd/hardware/index.md#P1), [V1](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#V1)) |
| I10 | Update path | not known; no update was found, and the drive loads only song files (documented: [Load/Save jobs](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#states)) |
| I11 | Tools to start with | no emulator: [MAME](https://github.com/mamedev/mame/tree/master/src/mame/yamaha) has no driver (reported, 28 Dec 2026); a Gotek with [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) replaces the drive, Shugart jumper S0, HFE images (reported); [bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi) reads the related KSEQ format (reported) |
| I12 | Hazards | a received sequence dump overwrites tracks and macros (documented); it needs a matching device number; Load All, disk Copy and Format erase memory or disk ([K1–K4](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#take-care)); settings are lost at power-off ([B2](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#B2)) |
| I13 | How a custom build gets in | not known; no custom firmware or loader is known, and the program memory is unidentified ([U1](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#U1)) |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Yamaha publishes: the chart, the sequence bulk dump and dump request, and the MIDI settings | [midi-documented.md](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read. Sub-status `1n` is named as the unit's own but not described | [midi-undocumented.md](https://wiki.jamtronix.com/qx5fd/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; CPU, floppy controller, drive and memory map not known | [hardware.md](https://wiki.jamtronix.com/qx5fd/hardware/index.md) |
| S4 | Boot and firmware update | nothing documented: no power-on keys, test mode or update found | [boot-and-firmware.md](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the disk's limits and the in-memory track record from the manual; the file layout not decoded | [file-formats.md](https://wiki.jamtronix.com/qx5fd/file-formats/index.md) |
| S6 | Menu map | the four main modes and the eight job groups, with every job of the Load/Save, Setup and MIDI groups; edit jobs from the QX5 manual; a script can't navigate | [menu-map.md](https://wiki.jamtronix.com/qx5fd/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The whole sequence memory goes over SysEx**: `F0 43 0n 0A`, then blocks of at most 4,096 bytes, each with a two-byte count, the ASCII header `LM  NSEQ1`, nibble-split data and a checksum, and 100 ms between blocks; a dump request `F0 43 2n 0A F7` makes it send everything, in any mode but play, record or edit ([S1](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md#S1)) | documented ([QX5FD owner's manual](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 78–79) |
| F2 | In memory each track or macro is a record: `F0`, a record number (0–7 tracks, 8–39 macros), the events, `F2` ([L1](https://wiki.jamtronix.com/qx5fd/file-formats/index.md#L1)) | documented |
| F3 | The header names the NSEQ format, which the V50 and TQ5 also use; the SY synthesizers' KSEQ is derived from it ([bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi)). The V50 owner's manual describes NSEQ in its MIDI data format chapter, a lead for the event encoding ([Pekos Bill](http://pekos.blogspot.com/2010/01/)) | documented (header); reported (the family) |
| F4 | The drive is a 3.5" 2DD (720 KB) unit; its controller and mechanism are not known. A Gotek running [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) works in its place | documented (2DD); reported (the Gotek) |
| F5 | Settings are not kept at power-off, unlike the QX5's: each disk file carries its setup, and Load Setup brings it back ([B2](https://wiki.jamtronix.com/qx5fd/boot-and-firmware/index.md#B2)) | documented |
| F6 | No CPU, test mode or update path is published in any source found; a third-party dump of the program ROM (labelled XE724B0) is listed in an archive of EPROM images, not read. A service manual exists, but no free copy was found online | inferred (from the search); reported (the manual exists: [Yamaha Black Boxes](https://yamahablackboxes.com/collection/yamaha-qx5-fd-sequencer/)) |

Related: [QY70](https://wiki.jamtronix.com/qy70/index.md), a later Yamaha sequencer; [TX81Z](https://wiki.jamtronix.com/tx81z/index.md), the tone generator its manual's tutorial uses.

## Sources

[sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
