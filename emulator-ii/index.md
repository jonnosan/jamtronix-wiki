# Emulator II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emulator II (EII), EII+ (double memory) and EII+HD (hard disk) |
| I3 | Firmware studied | main boot 2.1 and the hard-disk boot, scanner 2.1 and 3.1, E-mu's debug ROM IP341 and the hard-disk/SCSI ROM, compared and their texts read; the IP341 debug monitor and the scanner ROMs disassembled off line. Other versions from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1984: shown at Winter NAMM, shipping from June at $7,995 (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| I8 | Latest official firmware | operating system 3.1, and 3.1 HD for the hard-disk model, late 1987 (the versions documented: [E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf); the date reported: the restoration notes of the [EII+ owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| I9 | Program storage | OS loaded from disk at each boot, over 8 KB boot and scanner EPROMs (documented); the boot ROM IC42 is socketed, as the debug ROM takes its place, and the scanner ROM is IC28 ([hardware.md](https://wiki.jamtronix.com/emulator-ii/hardware/index.md#P2), [V2](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#V2)) |
| I10 | Update path | A new OS on floppy, booted (documented); OS 3.1 also needs a new scanner EPROM fitted by a service person ([V4](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#V4)); the EII+HD copies its software to the hard disk with Special 17 ([U2](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Z80 disassembly of the 8 KB ROMs, [MAME's skeleton `emu2` driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) (code, reported); the driver has no sound and does not work ([sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md#A1)); [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) for disk images (reported); no OS disk image was read here |
| I12 | Hazards | Special 14 rewrites the OS on every sound disk (documented); the debug ROM's `E D` formats a disk (documented); the debug ROM's `T C` and `E` tests are destructive ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#X9), code); no MIDI hazard is known, as the OS that handles MIDI was not read ([F10](https://wiki.jamtronix.com/emulator-ii/index.md#F10)) |
| I13 | How a custom build gets in | A boot disk, the way E-mu's own OS updates went in (inferred); or an EPROM in the boot socket, as E-mu's debug ROM IP341 does ([V2](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#V2), documented); either is undone by booting the stock disk or refitting the stock ROM (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI set-up (channel, modes, program change, local control, reset), from an online copy; the MIDI hardware and controller routing from E-mu's service manual; no chart found | [midi-documented.md](https://wiki.jamtronix.com/emulator-ii/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found in the ROMs: no board ROM in hand carries any MIDI or SysEx handling, and the operating system that implements MIDI loads from floppy (no disk image read); no SysEx document for this model was found | [midi-undocumented.md](https://wiki.jamtronix.com/emulator-ii/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from E-mu's 1985 [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) and schematics: both Z80 computers, the microcontroller, the segmented DRAM, the output channels; I/O addresses from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) | [hardware.md](https://wiki.jamtronix.com/emulator-ii/hardware/index.md) |
| S4 | Boot and firmware update | operating system on disk, ROM versions, hard-disk boot order, E-mu's test disks, **the debug ROM's terminal settings and its fourteen-command dispatch, read from the image**, and a dormant debug monitor in the scanner ROM | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media; disk images handled by other people's tools; byte layout not described here | [file-formats.md](https://wiki.jamtronix.com/emulator-ii/file-formats/index.md) |
| S6 | Menu map | the modules, the filter pages, channel disable and the hard-disk special functions; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emulator-ii/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two Z80A processors at 4 MHz**: a main one with DMA, a 512 KB space of sixteen 32 KB segments and a serial chip for the disks and SMPTE, and a "scanner" one for keys, sliders and the display | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| F2 | **E-mu's debug EPROM** (IP341) takes the main boot ROM's place and gives a terminal monitor on the rear RS-232 port at 9600 baud, 7 data bits: memory and port read and write, disk tracks in and out, disk and memory tests. It runs from reset `0x0000`, and its fourteen-command dispatch table and handlers were read from the image | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); code (the dispatch); reported (the 1986 version: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| F9 | The **scanner ROM** (2.1 and 3.1) carries its own dormant IP341-style debug monitor off the normal boot path — a register-saving fault handler and a Display-style line parser; whether it can be reached on a running unit is unconfirmed | code; inferred (reachability) |
| F10 | **No MIDI or SysEx surface in any EII ROM in hand**: boot, scanner, debug and hard-disk/SCSI ROMs only; the MIDI-capable operating system loads from floppy and no disk image was read | code |
| F3 | The operating system loads from disk at every start; it reached 3.1 in late 1987. The hard-disk model boots from the hard disk unless a floppy is in drive 1 | documented ([EII+ owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)); reported (the version and its date: the manual's [restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| F4 | The sample rate is 27,777 Hz; the owner's manual prints 27,500 Hz, and a 1984 preview gave 30 kHz | reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md), from the loop periods of factory voices; [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| F8 | Sound comes from E-mu's own **microcontroller**, a logic-built state machine (PROMs, register file, ALU) that fetches each channel's samples from 512 KB of segmented DRAM; each channel then has a 6072 companding DAC and an SSM2045 filter and amplifier, and channel 0's DAC doubles as the sampling ADC | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| F5 | The Special module holds test routines, and lists what it contains | documented ([EII+ owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)) |
| F6 | Disk images: [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) (`.emuiifd`, `.eii`, with the OS image beside the banks); banks read by [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) and converted by the E6400's EOS on loading ([E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#formats)) | reported |
| F7 | A USB-to-RS-422 adapter ([EMuSer](https://www.tindie.com/products/epromfoundry/emu-emuser-emxp-usb-to-rs422-adapter-w-emax-cable), [EmuComBox](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434)) and a Mac editor let a modern computer edit it | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/); [sequencer.de](https://sequencer.de/blog/usb-rss422-adapter-for-emu-emax-emax-ii-emulator-ii/8434)) |

Related: [Emulator I](https://wiki.jamtronix.com/emulator/index.md), [Emax](https://wiki.jamtronix.com/emax/index.md) (its sample format is the Emulator II's), [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md).

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
