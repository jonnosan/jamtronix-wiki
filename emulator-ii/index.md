# Emulator II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emulator II (EII), EII+ (double memory) and EII+HD (hard disk) |
| I3 | Firmware studied | none read. The boot and scanner ROM versions known to [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) are listed in [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1984: shown at Winter NAMM, shipping from June at $7,995 (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| I8 | Latest official firmware | operating system 3.1, and 3.1 HD for the hard-disk model, late 1987 (the versions documented: [E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf); the date reported: the restoration notes of the [EII+ owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI set-up (channel, modes, program change, local control, reset), from an online copy | [midi-documented.md](https://wiki.jamtronix.com/emulator-ii/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no SysEx document for this model was found | [midi-undocumented.md](https://wiki.jamtronix.com/emulator-ii/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the processors, peripheral chips and memory paging from the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) skeleton driver; the voice circuits from articles | [hardware.md](https://wiki.jamtronix.com/emulator-ii/hardware/index.md) |
| S4 | Boot and firmware update | operating system on disk, ROM versions, hard-disk boot order, a debug ROM | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media; disk images handled by other people's tools; byte layout not described here | [file-formats.md](https://wiki.jamtronix.com/emulator-ii/file-formats/index.md) |
| S6 | Menu map | the modules and the hard-disk special functions; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emulator-ii/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two Z80A processors at 4 MHz**: a main one with DMA, a paged 512 KB address space and a serial chip for the disks, and a "scanner" one for keys and sliders | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| F2 | **A 1986 E-mu debug ROM** exists that takes the place of the main boot ROM, for diagnostics | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| F3 | The operating system loads from disk at every start; it reached 3.1 in late 1987. The hard-disk model boots from the hard disk unless a floppy is in drive 1 | documented ([EII+ owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)); reported (the version and its date: the manual's [restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| F4 | The sample rate is 27,777 Hz; the owner's manual prints 27,500 Hz, and a 1984 preview gave 30 kHz | reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md), from the loop periods of factory voices; [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| F5 | The Special module holds test routines, and lists what it contains | documented ([EII+ owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)) |
| F6 | Disk images: [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) (`.emuiifd`, `.eii`, with the OS image beside the banks); banks read by [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) and converted by the E6400's EOS on loading ([E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#formats)) | reported |
| F7 | A USB-to-RS-422 adapter (EMuSer, EmuComBox) and a Mac editor let a modern computer edit it | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/); [sequencer.de](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434)) |

Related: [Emulator I](https://wiki.jamtronix.com/emulator/index.md), [Emax](https://wiki.jamtronix.com/emax/index.md) (its sample format is the Emulator II's), [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md).

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
