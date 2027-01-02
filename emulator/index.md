# Emulator (Emulator I)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | Emulator, later called the Emulator I: the two-, four- and eight-voice models, and the 1982 revision (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| I3 | Firmware studied | the 1 KB 2708 Z80 boot ROM, read off line from public EPROM dumps (several per-unit images and the WILDCARD master); no OS image (the OS loads from disk and none is in hand) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1981: shown at the Winter NAMM show, first unit delivered in June (reported: [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| I8 | Latest official firmware | not found. Multisampling came later as a software upgrade on disk; a multisample disk is marked by an M suffix to its serial number (reported: [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| I9 | Program storage | A 1 KB 2708 boot EPROM loads the OS from floppy at each boot (code); the EPROM's lines are scrambled; whether the EPROM is socketed is not stated; no OS disk image is in hand ([V1](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#V1), [L1](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#L1), [S4](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#S4)) |
| I10 | Update path | A disk: the multisampling upgrade was sold as software (reported: [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)); whether it also needed a chip change is not stated ([U1](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#U1), [V3](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#V3)) |
| I11 | Tools to start with | Z80 disassembly after the line descramble of [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator) (code); no device emulator and no MAME driver exist (reported: [MAME source tree](https://github.com/mamedev/mame/tree/master/src/mame/emusys)); for disks and banks: [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/), [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471), [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) ([F5 to F7](#F5)); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | A boot ROM whose key doesn't match the unit's serial hangs at start-up (code); the copy-protection gate reads port `0x80` and compares it with the serial-low byte ([P1, P2](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#P1)); no other hazard is known |
| I13 | How a custom build gets in | Probably a boot disk, since the boot ROM loads the OS from floppy (inferred); untried; a new 2708 boot ROM would have to pass or bypass the copy-protection gate, as the WILDCARD master does (code, [S4](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#S4), [P3](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md#P3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: no MIDI as built. The RS-232 port, pedals and interfaces are listed instead | [midi-documented.md](https://wiki.jamtronix.com/emulator/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: the boot ROM carries no MIDI or SysEx code (the OS, which would implement MIDI, loads from disk and is not in hand). A late MIDI retrofit is reported | [midi-undocumented.md](https://wiki.jamtronix.com/emulator/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the main parts from magazine articles; no schematic or service manual was found, and there is no memory map | [hardware.md](https://wiki.jamtronix.com/emulator/hardware/index.md) |
| S4 | Boot and firmware update | the 1 KB Z80 boot ROM is read and descrambled: it initialises the I/O ports, sets interrupt mode 2, then loads the OS from floppy, behind a serial-keyed copy-protection gate. The multisampling upgrade was sold as software on disk | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the disk holds two sounds; the byte layout is described by [ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR1_FORMAT.md) and summarised here; disk images are read and written by other people's tools | [file-formats.md](https://wiki.jamtronix.com/emulator/file-formats/index.md) |
| S6 | Menu map | the panel's functions from a magazine article; no display, and no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/emulator/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | A Z80, 128 KB of memory and two four-voice sound cards; samples are 8-bit and companded | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)); companding also documented by E-mu in its [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable) |
| F2 | The sample rate is given as 30 kHz by one source and 27 kHz by another; [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)'s [disk notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR1_FORMAT.md) give 27,778 Hz at unity pitch, varied for each key by a table of sample clocks | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784); [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| F3 | The keyboard is split in two halves, each holding one sound of about two seconds; a disk holds one such pair | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| F4 | No MIDI as built. E-mu added MIDI late in its life, and retrofit kits are reported | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator)) |
| F5 | Its floppy disks can be imaged and served by the [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) (`.emufd`), [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) reads its banks, and [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes them | reported |
| F6 | No MAME driver exists for it (MAME has the Emulator II, Emulator III and Emax, as skeletons) | reported ([MAME source tree](https://github.com/mamedev/mame/tree/master/src/mame/emusys)) |
| F7 | The boot ROM dumps are stored in physical board order (address and data lines permuted). Descrambled with the line mapping from [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator), they run as clean Z80 code from reset `0x0000`, and carry a serial-keyed copy-protection gate that the WILDCARD master image bypasses | code; descramble mapping from [unknown-technologies/emulator](https://github.com/unknown-technologies/emulator) |

Later models: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md), [Emax](https://wiki.jamtronix.com/emax/index.md), [Emulator III](https://wiki.jamtronix.com/emulator-iii/index.md), [E6400 (Emulator IV family)](https://wiki.jamtronix.com/e6400/index.md).

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
