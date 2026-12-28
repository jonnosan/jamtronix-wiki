# SP-1200

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1987–1998); Rossum Electro-Music (reissue, 2021–) |
| I2 | Model(s) covered | the SP-1200 sampling drum machine, grey and black (1993 on) E-mu units; the Rossum Electro-Music reissue more briefly (R rows). The [SP-12](https://wiki.jamtronix.com/sp-12/index.md) is its predecessor |
| I3 | Firmware studied | none read. Boot, diagnostics and CPU from E-mu's 1987 service manual; the reissue's firmware versions from its maker's page |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | August 1987; reissued by E-mu in 1993 and made until 1998; Rossum's reissue announced in November 2021 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200); [Gearnews, 4 Nov 2021](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine)) |
| I8 | Latest official firmware | E-mu units: not found (the OS is on the floppy). Rossum reissue: main firmware 1.04, files dated 7 May 2024 (documented: [Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation); the date inferred from the file names) |
| I9 | Program storage | E-mu units: an 8 KB boot EPROM, the OS loaded from disk into RAM at power-on (documented: [P2](https://wiki.jamtronix.com/sp-1200/hardware/index.md#P2), [V2](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#V2)); Rossum reissue: firmware on the unit, updated from the memory card ([R1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#R1)) |
| I10 | Update path | E-mu: boot a new software disk, then DISK 9 and Copy Software onto each disk (documented: [U1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U1)); reissue: a firmware file on the memory card, then SETUP, 23, 28 ([U4](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U4)) |
| I11 | Tools to start with | Ghidra Z80 for the Z80A (documented: service manual); no emulator of the SP-1200 is known, but the [Lemus em-drums-12](https://github.com/lemus-dev/lemus/tree/main/machines/sp12) plug-in emulates the sibling SP-12 Turbo (reported); [HxC](https://hxc2001.com/floppy/forum/viewtopic.php?f=14&t=714) floppy emulation for disks (reported) |
| I12 | Hazards | The boot EPROM's test 12 write/verify erases the floppy in the drive (documented: [K1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#K1)); the DISK importer overwrites the target disk's sequences and sounds ([K2](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#K2)); a Sample Dump replaces a sound ([S2](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md#S2)) |
| I13 | How a custom build gets in | a modified OS disk on E-mu units, since the OS loads from disk at each start (inferred); nothing is written to a chip, so any good boot disk undoes it ([U3](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U3), inferred); on the reissue, [mod_pr4x1s](https://sp1200.pr4x1s.fm/) runs from memory only, built from Rossum's 1.04 (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's implementation of 21 May 1987 (notes, clock, song position, sample dump) | [midi-documented.md](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found for E-mu's software; Rossum's transfer disk adds a function that sends a classic unit's sounds and sequences to the reissue | [midi-undocumented.md](https://wiki.jamtronix.com/sp-1200/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from the service manual's theory of operation; no addresses | [hardware.md](https://wiki.jamtronix.com/sp-1200/hardware/index.md) |
| S4 | Boot and firmware update | boot EPROM, OS loaded from floppy, **two power-on modes in the boot EPROM: diagnostics and an SP-12 tape/MidiDisk importer**; the reissue's SD-card update | [boot-and-firmware.md](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media and what each disk operation saves; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/sp-1200/file-formats/index.md) |
| S6 | Menu map | the modules, Special functions, both power-on modes and the diagnostics in full, from E-mu's manuals; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sp-1200/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hold SETUP at power-on** (or press it before inserting the disk) for twelve diagnostic tests: CPU RAM, ROM checksum, sound RAM, buttons, LCD, LEDs, sliders, sample trim, MIDI and SMPTE loop-backs, dynamic buttons, floppy | documented ([E-mu, SP-1200 service manual, 1987](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| F2 | **Hold DISK at power-on** (or press it before inserting the disk) for the cassette/MidiDisk interface, which imports SP-12 sequences and sounds from tape or a JL Cooper MidiDisk and writes them to an SP-1200 disk | documented ([E-mu, SP-1200 owner's manual, 1987](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| F3 | The operating system is not in ROM: an 8 KB boot EPROM loads it from the floppy into 64 KB of RAM at every power-on, and DISK 9 copies it from disk to disk | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010); [owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| F4 | A Z80A at 3.3 MHz with a Z80 CTC and SIO; the SIO's channel A serves MIDI **and the floppy drive**, channel B SMPTE and sync, and the floppy borrows part of channel B while it runs | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| F5 | Sound comes from one 12-bit DAC shared by eight channels and driven by E-mu's "microcontroller", a fixed circuit of registers, adders and a microcode PROM, not a processor; an 8-bit multiplying DAC sets each channel's level | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| F6 | The only SysEx is the MIDI Sample Dump Standard, 12-bit at a fixed 26.04 kHz; a received dump can't change a sound's length, loop or rate | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| R1 | Rossum reissue: power on holding TUNE/MIX/MULTI to switch the filter envelopes off; holding SYNC starts an EEPROM update; firmware updates from the memory card via Special 28 | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |

Related: [SP-12](https://wiki.jamtronix.com/sp-12/index.md), the same design with sounds in ROM; [Emax II](https://wiki.jamtronix.com/emax-ii/index.md), the E-mu sampler of the time that swaps samples with it over MIDI.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/sp-1200/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
