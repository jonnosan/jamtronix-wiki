# Emulator III (EIII, EIIIX, EIII XP)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emulator III (EIII) keyboard and rack; the EIIIX and EIII XP racks, a later all-digital design, more briefly |
| I3 | Firmware studied | none read. Boot PROM parts from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); operating system versions from reviews |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | EIII shown at Summer NAMM 1987, generally available from early 1988 (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)); rack in 1988 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)); EIIIX and EIIIXP in 1992 by one source, the XP in 1993 by another (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| I8 | Latest official firmware | not found. EIII: 1.21 was reviewed in mid-1988 (reported: [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)). EIIIX: 2.1, a free upgrade, by October 1994 (reported: [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: what reviews describe; no E-mu MIDI chart or SysEx document for the EIII was read | [midi-documented.md](https://wiki.jamtronix.com/emulator-iii/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; a remote librarian for the EIIIX is reported to control every function over MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/emulator-iii/midi-undocumented/index.md) |
| S3 | Hardware and memory map | processors, peripherals and memory map from the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) skeleton driver; analogue parts from E-mu's diagnostics manual and other sources | [hardware.md](https://wiki.jamtronix.com/emulator-iii/hardware/index.md) |
| S4 | Boot and firmware update | boot PROMs, OS on hard disk or floppy, trims saved with the OS, **a hidden diagnostics module behind a code** | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the EMU3 disk filesystem and the EIII bank header, reported by [emu3fs](https://github.com/dagargo/emu3fs) and [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU); the floppy geometry from E-mu | [file-formats.md](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md) |
| S6 | Menu map | the Master Special and Diagnostics submodules in full; the other modules by name only; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emulator-iii/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: in Master, Special, press 8 (not on the menu), then enter the code 1-3-5-8. Nine pages: panel, sound RAM, serial loop-backs, frequency response, analogue and converter trims, input gain, disk tests, channel disable. Software 1.21 and later | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F2 | Three of the disk tests destroy data: the hard-disk write test erases the drive, the reassign test may, and the floppy write/verify test overwrites the floppy | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F3 | An NS32016 main processor at 10 MHz with an NS32081 maths chip, and a 6502-family R6500/11 for the panel; SCSI by an NCR 5380, MIDI and RS-422 by a Z85C30 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); [polynominal.com](https://www.polynominal.com/emu-emulator-iii/)) |
| F4 | MAME's driver models a debug board with its own 6850 serial port and an NMI button | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp)) |
| F5 | The channel trims are stored with the operating system on the hard disk, not in the unit; loading the OS from floppy onto a disk that already has it keeps the old trims | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F6 | Its disks use the EMU3 filesystem, the one the EIV family and the E6400 also use; Linux can mount them with [emu3fs](https://github.com/dagargo/emu3fs) and [emu3bm](https://github.com/dagargo/emu3bm) edits EIII banks | reported |
| F7 | EIIIX system software 2.1 imports Akai S1000 and S1100 and Emax II files over SCSI; a Mac remote librarian came with it | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |

Related: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md), [Emax](https://wiki.jamtronix.com/emax/index.md), [E6400 (Emulator IV family)](https://wiki.jamtronix.com/e6400/index.md), which reads EIII banks.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
