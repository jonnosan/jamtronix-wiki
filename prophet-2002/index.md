# Sequential Prophet 2002 (and Prophet 2000)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Sequential Circuits (Sequential) |
| I2 | Model(s) covered | Prophet 2002 (rack) and the "2002+" or Plus units with more memory and eight single outputs; the Prophet 2000 keyboard, which runs the same system and disks. The Studio 440 and Prophet 3000 are mentioned only |
| I3 | Firmware studied | none read; facts from Sequential's operation and technical manuals and other people's published findings |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Prophet 2000 1985, shown in Milan that year and shipping from about September; Prophet 2002 a few months later, at the 1986 Frankfurt fair (reported: [Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| I8 | Latest official firmware | 4.3B (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)); Sequential's manuals document 2.1 (1985) and 3.0 (January 1986, every 2002) ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| I9 | Program storage | One 27256 EPROM (32 KB), U214, on the computer board (documented: [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)); the ROM fills the upper 32 KB (inferred, [H3](https://wiki.jamtronix.com/prophet-2002/hardware/index.md#H3)); a diagnostic disk's program runs from RAM ([K1](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#K1)); sound disks carry extra code with a bootstrap (reported: [p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I10 | Update path | A new EPROM in U214, with no MIDI loader (documented: [technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)); the absence is inferred ([U1](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#U1)); Sequential issued no image files ([firmware images](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#firmware-images)) |
| I11 | Tools to start with | Ghidra's 6809 setting for the 68B09 (inferred from the documented CPU, [P1](https://wiki.jamtronix.com/prophet-2002/hardware/index.md#P1)); no emulator was found ([F6](#F6), inferred); [p2000floppy](https://sourceforge.net/projects/p2000floppy/) for disks and [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) over MIDI (reported) |
| I12 | Hazards | SysEx deletes sample memory and overwrites sounds (documented); `F0 01 11 7E nn F7` deletes ([D6](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#D6)); a sound dump takes its sample addresses as given ([D3](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#D3)); the baud-rate command `F0 01 7A bb F7` cuts the unit off from standard-rate MIDI ([D8](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#D8)); the version check W2 deletes all sample memory ([W2](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#W2)) |
| I13 | How a custom build gets in | A new EPROM in U214 (inferred); refitting the original undoes it (inferred); code on a disk runs from RAM, as the Model 879 diagnostics do ([K1](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#K1), documented), but how the ROM starts it is open ([Q3](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#Q3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the operation manual: the V3.0 SysEx document (dumps, delete, recover, baud rate), the sample dump as implemented, and the channel and real-time specification | [midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the editors' messages are all in Sequential's document | [midi-undocumented.md](https://wiki.jamtronix.com/prophet-2002/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the 68B09 CPU and every chip's role from Sequential's technical manual; memory map only in outline (ROM in the upper half, inferred) | [hardware.md](https://wiki.jamtronix.com/prophet-2002/hardware/index.md) |
| S4 | Boot and firmware update | one 27256 EPROM; 2.1 and 3.0 documented with a panel check for each, 4.3B reported; disk compatibility rules; **a factory diagnostic disk** autoloaded with a footswitch in AUX | [boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the whole floppy layout, from [p2000floppy](https://sourceforge.net/projects/p2000floppy/) | [file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md) |
| S6 | Menu map | the preset, disk and parameter states from the manual, the full matrix not transcribed; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/prophet-2002/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The MIDI Sample Dump Standard was designed on this machine**: Sequential's Chris Meyer and E-mu's Dave Rossum drafted it in mid-1985, and the Prophet 2000 shipped it in September 1985, before the MMA and JMSC approved it in January 1986 | reported ([Music Technology, December 1986](https://www.muzines.co.uk/articles/the-new-standard/211)) |
| F2 | Sequential's own SysEx (ID `01`) dumps and requests every sound, preset and map, can force where a sample sits in memory, and can delete or recover sample memory | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)); implemented by [p2000floppy](https://sourceforge.net/projects/p2000floppy/) and [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) |
| F7 | **MIDI at 2 or 3 times the standard rate (4 on some units)**: `F0 01 7A bb F7` sets 500,000 / `bb` baud, for fast transfers to a computer; the panel's double-speed switch sends it to a second unit too | documented ([operation manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf)) |
| F8 | The CPU is a Motorola **68B09** with a 32 KB EPROM; a 68B01 scans the keys, a 68B50 does MIDI, a WD 1770 the floppy, and four Sequential custom chips play the samples | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| F9 | **Factory diagnostics on disk** (Model 879): autoloaded at power-on with a footswitch in AUX, eight tests from the preset switches; the program then runs from RAM | documented ([technical manual](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf)) |
| F3 | **The floppy carries code as well as sounds**: the short 256-byte sectors from track 1 on hold "extra code" with a bootstrap, and the disk's ID block says how many; formatting also stamps the unit's software level on the disk | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)); the level documented |
| F4 | The disk is not a PC format: 80 tracks of five 1,024-byte sectors and one 256-byte sector; one side on 256 K-word units, two on 512 K-word units | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f)) |
| F5 | The three sample rates are an 8 MHz clock divided by 512, 256 and 192: 15.625, 31.25 and 41.67 kHz | documented (periods); reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| F6 | No emulator was found; two open-source editors, [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) and [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus), and the disk tool [p2000floppy](https://sourceforge.net/projects/p2000floppy/) exist | inferred (from the search for this page) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
