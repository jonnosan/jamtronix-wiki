# Emulator III (EIII, EIIIX, EIII XP)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emulator III (EIII) keyboard and rack; the EIIIX and EIII XP racks, a later all-digital design, more briefly |
| I3 | Firmware studied | boot ROM 2.0, read off line in part (reset path, texts). Boot PROM parts also from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp); operating system versions from reviews |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | EIII shown at Summer NAMM 1987, generally available from early 1988 (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)); rack in 1988 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)); EIIIX and EIIIXP in 1992 by one source, the XP in 1993 by another (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| I8 | Latest official firmware | not found. EIII: 1.01, 1.13 (March 1988) and 1.21 (June 1988) documented in E-mu's [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); 2.4 named as the first with SCSI bus arbitration in the [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual). EIIIX: 2.1, a free upgrade, by October 1994 (reported: [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |
| I9 | Program storage | OS loaded from hard disk or floppy at each boot (reported); two 27128 boot PROMs, 16 K × 16, start it ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#V1)) (documented); the OS runs from 128 KB of DRAM, with modules loaded from disk as needed ([B1](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#B1)) (reported) |
| I10 | Update path | A new OS on floppy, copied onto the hard disk (documented); boot PROM changes came as chips ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#U5)) (documented); EIIIX: Copy Software from floppy ([U8](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#U8)) (documented) |
| I11 | Tools to start with | [MAME's NS32000 disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/ns32000/ns32000d.cpp) for the boot ROM [code]; used for this folder ([sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md)); the boot ROM's dbmon monitor over a serial port on E-mu's debug board ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#E1)) (documented); [MAME's emu3](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) is a skeleton with no sound (reported); [parguinsys/Emulated-3](https://github.com/parguinsys/Emulated-3) runs the boot ROM and OS 2.42 (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | The analogue trims are kept with the OS on the hard disk (documented); keep the master system floppy that holds them ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#U6)) (documented); the diagnostics' disk tests erase the drive or overwrite the floppy ([D10](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#D10)) (documented) |
| I13 | How a custom build gets in | A changed OS on a floppy or disk [inferred]; the OS is a system file on the disk ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#V3)) (reported), and the original disk would undo it [inferred]; untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | E-mu's charts for the EIII (1988) and EIIIX (1992), Supermode and Multimode, controllers, bank load by program change, Sample Dump (EIIIX); no SysEx message list found | [midi-documented.md](https://wiki.jamtronix.com/emulator-iii/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; a remote librarian for the EIIIX is reported to control every function over MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/emulator-iii/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from E-mu's 1988 [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual): CPU board, microcontroller, F-chips, output and ADC boards; E-mu's own table of I/O and sound-RAM addresses; the rest from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) | [hardware.md](https://wiki.jamtronix.com/emulator-iii/hardware/index.md) |
| S4 | Boot and firmware update | boot PROMs with **National's dbmon monitor, entered by NMI on E-mu's debug board**; OS versions 1.01–1.21 and 2.4 with E-mu's upgrade steps; trims saved with the OS; **a hidden diagnostics module behind a code** | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the EMU3 disk filesystem and the EIII bank header, reported by [emu3fs](https://github.com/dagargo/emu3fs) and [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU); the floppy geometry from E-mu | [file-formats.md](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md) |
| S6 | Menu map | the Master module's erase, disk utilities, Special and Diagnostics; the EIIIX's Master/Globals; the other modules by name only; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emulator-iii/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: in Master, Special, press 8 (not on the menu), then enter the code 1-3-5-8. Nine pages: panel, sound RAM, serial loop-backs, frequency response, analogue and converter trims, input gain, disk tests, channel disable. Software 1.21 and later | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F2 | Three of the disk tests destroy data: the hard-disk write test erases the drive, the reassign test may, and the floppy write/verify test overwrites the floppy | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F3 | An NS32016 at 10 MHz with an NS32201 timing unit and NS32081 maths chip, and the Emax's R6500/11 scanner; SCSI by an NCR 5380; MIDI or RS-422 (one at a time) on an 82530 SCC. Sound: a PAL-microcoded microcontroller fetches samples for sixteen **F-chips** (E-mu's custom pitch and 2× oversampling chip), each feeding a 16-bit DAC and a CEM3387 | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| F4 | **The boot PROMs hold dbmon, National's Series 32000 monitor**: E-mu's Debug/Extender board (6850 serial, NMI and RESET buttons) gives a 9600-baud terminal to read and write memory and registers, test RAM and load code; E-mu prints the I/O map to use with it | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
| F5 | The channel trims are stored with the operating system on the hard disk, not in the unit; loading the OS from floppy onto a disk that already has it keeps the old trims | documented ([E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| F6 | Its disks use the EMU3 filesystem, the one the EIV family and the E6400 also use; Linux can mount them with [emu3fs](https://github.com/dagargo/emu3fs) and [emu3bm](https://github.com/dagargo/emu3bm) edits EIII banks | reported |
| F8 | MIDI by E-mu's charts: on the EIII, SysEx marked for October 1988; the EIIIX's 1992 chart says SysEx is not implemented; a hard-disk bank loads by two program changes | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| F7 | EIIIX system software 2.1 imports Akai S1000 and S1100 and Emax II files over SCSI; a Mac remote librarian came with it | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |

Related: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md), [Emax](https://wiki.jamtronix.com/emax/index.md), [E6400 (Emulator IV family)](https://wiki.jamtronix.com/e6400/index.md), which reads EIII banks.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
