# Emax II (Emax II, Emax II Turbo)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emax II keyboard and rack, mono (1 MB) and stereo (2 MB) models, and the Emax II Turbo with an internal hard disk; model numbers 2201 to 2214 (reported: [Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax)). The 12-bit [Emax](https://wiki.jamtronix.com/emax/index.md) is a different design |
| I3 | Firmware studied | boot ROM IP43A/IP43B, its texts and its monitor's commands read. The address map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp); operating system versions from reviews and an owners' FAQ |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | autumn 1989; the Turbo in 1990 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emax)); made until 1995 (reported: [Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| I8 | Latest official firmware | 2.14 (reported: [Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| I9 | Program storage | OS on every Emax II floppy and hard disk, loaded at every power-on (documented: [V2](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#V2)); a 16 KB boot PROM in two 27C64 EPROMs, IC19 and IC20, loads it (reported: [H2](https://wiki.jamtronix.com/emax-ii/hardware/index.md#H2)); options in a serial EEPROM (reported: [H8](https://wiki.jamtronix.com/emax-ii/hardware/index.md#H8)); whether the EPROMs are socketed is not known |
| I10 | Update path | boot a disk with the new OS, then Copy Software writes it to disk (documented: [U1](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#U2)); the target can be a floppy or a hard disk, and its samples and presets are kept; Install Disk adds features from an E-mu kit disk (documented: [U3](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#U3)) |
| I11 | Tools to start with | an NS32000 disassembler for the NS32CG16 (reported: [F3](#F3)); [MAME `emax`](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) is a skeleton driver with no sound (reported: [A1](https://wiki.jamtronix.com/emax-ii/sources/index.md#A1)); [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt) and [EMXP](https://www.emxp.net/) read Emax floppies and copy the OS to a file (reported: [A3](https://wiki.jamtronix.com/emax-ii/sources/index.md#A3), [A5](https://wiki.jamtronix.com/emax-ii/sources/index.md#A5)); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | the hidden diagnostics' floppy and hard-disk write tests destroy the disk's data (documented: [G4](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#G4), [G8](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#G8)); Adjust Features rewrites the EEPROM's memory and stereo options (documented: [G7](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#G7)); the Emax document's erase messages are untried on the Emax II (inferred: [E8](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md#E8)) |
| I13 | How a custom build gets in | an OS of your own on a boot disk, as the stock OS loads (inferred: [U4](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#U4)); nothing is written to a chip, so any good OS disk undoes it (inferred: [U4](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#U4)); the boot ROM's texts include a refusal of a disk that is not an Emax II disk ([X1](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md#X1), strings) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: E-mu's chart and MIDI functions from the operation manual; the Emax II SysEx document (offered on request) was not found in any archive searched | [midi-documented.md](https://wiki.jamtronix.com/emax-ii/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx messages of a third-party editor, the [CTRLR panel for the Emax II](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel), which match E-mu's SysEx document for the first Emax | [midi-undocumented.md](https://wiki.jamtronix.com/emax-ii/midi-undocumented/index.md) |
| S3 | Hardware and memory map | processor, peripherals and address map from the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp) skeleton driver; the sound chips not identified | [hardware.md](https://wiki.jamtronix.com/emax-ii/hardware/index.md) |
| S4 | Boot and firmware update | boot PROM with a power-on LED self-test and a debug monitor; OS loaded from floppy or hard disk, copied to every formatted disk; **hidden diagnostics behind a code**, every test documented | [boot-and-firmware.md](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | floppy geometry and bank file sizes from [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt); hard disk banks; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/emax-ii/file-formats/index.md) |
| S6 | Menu map | every module's numbered functions and the Master Special submodule, from the operation manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emax-ii/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hidden diagnostics**: Master, 9 (Special) offers 1 to 8; press 9, then enter the code 3629 (the letters EMAX on a phone keypad). Nine tests: CPU and sound RAM, an RS-422 loop-back, floppy and SCSI disk tests (some destroy the disk's data), a panel test, and **Adjust Features**, which rewrites the memory size and stereo option kept in the EEPROM | documented ([E-mu, Emax II Diagnostics and Trims, 1990](https://web.archive.org/web/2002/http://www.emulatorarchive.com/assets/PDF/Emax%20II%20Diagnostics.pdf)); reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone); [Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| F2 | The same scheme as the first Emax, whose hidden diagnostics are one number past the last Special item, and the Emulator III, which also asks for a code | inferred, from [Emax](https://wiki.jamtronix.com/emax/index.md) and [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md) |
| F3 | A National NS32CG16 at 10 MHz with a 16 KB boot PROM, an NCR 5380 SCSI chip, a WD1772 floppy controller, two 6850 serial chips, an 8254 timer, a 2 × 16 character LCD and a small serial EEPROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)) |
| F4 | The OS loads from disk at every power-on, and formatting a disk writes the running OS onto it; an install disk unlocks memory upgrades | documented ([operation manual, Master](https://synth-diy.org/yg-archives2/raw/emax/files/18_Emax-II-manual/11_06-Master.pdf)); reported ([Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| F5 | A third-party editor sends `F0 18 02 …`: E-mu's ID, the first Emax's product byte `02`, and commands `1A`, `1B` and `1E` laid out as in E-mu's 1986 Emax document; an owner reports the `1A` voice edit working on an Emax II. The Emax II apparently keeps the Emax command set, without a whole-preset dump | reported ([CTRLR panel for the Emax II](https://synth-diy.org/yg-archives2/raw/emax/files/8_CTRLR-Panel-EmaxII/1_emaxII.panel); [Emax users' group, Oct 2003](https://synth-diy.org/yg-archives2/group/emax/thread/1567/); [Oct 2000](https://synth-diy.org/yg-archives2/group/emax/thread/165/)); documented for the Emax ([E-mu, Emax MIDI and RS-422 specs, 1986](https://synth-diy.org/yg-archives2/raw/emax/files/32_EmaxMIDI.pdf)); inferred |
| F6 | Floppies are 3.5-inch double density with 10 sectors of 512 bytes a track, 80 tracks, two sides; Emax I and II floppies share the format | reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt), [emaxio.h](https://synth-diy.org/yg-archives2/raw/emax/files/4_EMAX-SRC-FOLDER/9_EMAXIO.H)) |
| F7 | Hard disks hold 100 banks; a bank is as large as the unit's memory, so a disk over 800 MB is wasted | reported ([Emax II FAQ, Feb 1993](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |

Related: [Emax](https://wiki.jamtronix.com/emax/index.md), its 12-bit predecessor; [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md), with the same processor family; [ESI](https://wiki.jamtronix.com/esi/index.md), which replaced it and imports its banks.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emax-ii/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
