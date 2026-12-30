# SP-1200

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1987–1998); Rossum Electro-Music (reissue, 2021–) |
| I2 | Model(s) covered | the SP-1200 sampling drum machine, grey and black (1993 on) E-mu units, from E-mu's documents; the Rossum Electro-Music reissue in the R rows, including the firmware read. The [SP-12](https://wiki.jamtronix.com/sp-12/index.md) is its predecessor |
| I3 | Firmware studied | the Rossum reissue's main firmware 1.04 (24,912 bytes), the file Rossum issues, also copied in [Lytrix/EMU-SP1200](https://github.com/Lytrix/EMU-SP1200) ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)); every address in this folder is 1.04's. **No E-mu firmware was read**: the E-mu units' boot, diagnostics and CPU are from E-mu's 1987 service manual |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | August 1987; reissued by E-mu in 1993 and made until 1998; Rossum's reissue announced in November 2021 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200); [Gearnews, 4 Nov 2021](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine)) |
| I8 | Latest official firmware | E-mu units: not found (the OS is on the floppy). Rossum reissue: main firmware 1.04, files dated 7 May 2024 (documented: [Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation); the date inferred from the file names); 1.04 is the build read here ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)) |
| I9 | Program storage | E-mu units: an 8 KB boot EPROM, the OS loaded from disk into RAM at power-on (documented: [P2](https://wiki.jamtronix.com/sp-1200/hardware/index.md#P2), [V2](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#V2)); Rossum reissue: firmware on the unit, updated from the memory card ([R1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#R1)) |
| I10 | Update path | E-mu: boot a new software disk, then DISK 9 and Copy Software onto each disk (documented: [U1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U1)); reissue: a firmware file on the memory card, then SETUP, 23, 28 ([U4](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U4)) |
| I11 | Tools to start with | Ghidra's built-in Z80, with the reissue's 1.04 loaded at `0x0000` ([J1–J6](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#ghidra-quick-start), code); E-mu's units have a Z80A too (documented: service manual); no emulator of the SP-1200 is known, but the [Lemus em-drums-12](https://github.com/lemus-dev/lemus/tree/main/machines/sp12) plug-in emulates the sibling SP-12 Turbo (reported); [HxC](https://hxc2001.com/floppy/forum/viewtopic.php?f=14&t=714) floppy emulation for disks (reported) |
| I12 | Hazards | The boot EPROM's test 12 write/verify erases the floppy in the drive (documented: [K1](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#K1)); the DISK importer overwrites the target disk's sequences and sounds ([K2](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#K2)); a Sample Dump replaces a sound ([S2](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md#S2)) |
| I13 | How a custom build gets in | a modified OS disk on E-mu units, since the OS loads from disk at each start (inferred); nothing is written to a chip, so any good boot disk undoes it ([U3](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#U3), inferred); on the reissue, [mod_pr4x1s](https://sp1200.pr4x1s.fm/) runs from memory only, built from Rossum's 1.04 (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's implementation of 21 May 1987 (notes, clock, song position, sample dump) | [midi-documented.md](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found for E-mu's software; Rossum's transfer disk adds a function that sends a classic unit's sounds and sequences to the reissue, and 1.04 has Special 29 to receive it (code); 1.04's sound dump is the documented Sample Dump Standard (code) | [midi-undocumented.md](https://wiki.jamtronix.com/sp-1200/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from the service manual's theory of operation; the reissue's I/O ports (SIO, CTC, display) and RAM from 1.04 (code); no addresses for E-mu's units | [hardware.md](https://wiki.jamtronix.com/sp-1200/hardware/index.md) |
| S4 | Boot and firmware update | boot EPROM, OS loaded from floppy, **two power-on modes in the boot EPROM: diagnostics and an SP-12 tape/MidiDisk importer**; the reissue's SD-card update, 1.04's start-up code and a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media and what each disk operation saves; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/sp-1200/file-formats/index.md) |
| S6 | Menu map | the modules, Special functions, both power-on modes and the diagnostics in full, from E-mu's manuals; the reissue's Special functions 11–29 from 1.04 (code); no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sp-1200/menu-map/index.md) |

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
| R2 | **The firmware read is the reissue's, not E-mu's**: the 24,912-byte image shows Main FW Rev 1.04 and is byte for byte the 1.04 file on Rossum's documentation page; its card, folder, backlight-colour and software-update functions are Rossum's additions, not E-mu's 1987 software | code; documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| R3 | 1.04 is Z80 code that runs from `0x0000`: reset jumps to `0x0079`, which sets up RAM, interrupt mode 2 with its vectors at `0x6150`, the CTC at I/O `0x48` and the SIO at `0x51`/`0x53`, as Rossum's page says the reissue keeps the original Z-80 and memory map | code; documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| R4 | MIDI goes through SIO channel A, data at I/O `0x50` and control at `0x51`, with polled send `0x4C70` and receive `0x4C7B` routines for the sound dump, as the service manual gives channel A to MIDI | code; documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| R5 | Special 23 and 24 (send and receive a sound) speak the Sample Dump Standard: data packets `F0 7E 00 02 nn`, 60 words and an XOR checksum, with ACK and cancel replies, as E-mu documents ([S1–S4](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md#S1)) | code |
| R6 | 1.04's Special list runs 11 to 29: 26 LCD control (backlight colour and brightness), 27 create folder, 28 update software, 29 receive legacy bank, which waits for a transfer over MIDI | code |
| R7 | No remote panel: the display is a two-line character LCD written at I/O `0xA0`/`0xA1`, whose busy flag (`0xA2`) is all the code reads back, and no MIDI message reads it or presses a key. A Lamp Test string sits among the Special functions' texts; the routine that shows it is not traced | code |

F rows are E-mu's units, from E-mu's documents; R rows are the Rossum reissue. R2–R7 come from the reissue's 1.04 and say nothing of E-mu's 1987 software, which was not read.

Related: [SP-12](https://wiki.jamtronix.com/sp-12/index.md), the same design with sounds in ROM; [Emax II](https://wiki.jamtronix.com/emax-ii/index.md), the E-mu sampler of the time that swaps samples with it over MIDI.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/sp-1200/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
