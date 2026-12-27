# Sequential Prophet 2002 (and Prophet 2000)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Sequential Circuits (Sequential) |
| I2 | Model(s) covered | Prophet 2002 (rack) and the "2002+" or Plus units with more memory and eight single outputs; the Prophet 2000 keyboard, which runs the same system and disks. The Studio 440 and Prophet 3000 are mentioned only |
| I3 | Firmware studied | none read; facts from documents and other people's published findings only |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Prophet 2000 1985, shown in Milan that year and shipping from about September; Prophet 2002 a few months later, at the 1986 Frankfurt fair (reported: [Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| I8 | Latest official firmware | 4.3B (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)); no document from Sequential with the version history was found |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the parameter dump SysEx and the sample dump, as implemented by two open-source tools from Sequential's manual; the manual itself not obtained | [midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md) |
| S2 | Undocumented MIDI | one message an editor sends for a faster interface, of unknown effect on a stock unit | [midi-undocumented.md](https://wiki.jamtronix.com/prophet-2002/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and voice chips; the CPU not found in public sources; no memory map | [hardware.md](https://wiki.jamtronix.com/prophet-2002/hardware/index.md) |
| S4 | Boot and firmware update | EPROM versions as reported; code also carried on the floppy | [boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the whole floppy layout, from [p2000floppy](https://sourceforge.net/projects/p2000floppy/) | [file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md) |
| S6 | Menu map | modes and the row-and-column parameter scheme only; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/prophet-2002/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The MIDI Sample Dump Standard was designed on this machine**: Sequential's Chris Meyer and E-mu's Dave Rossum drafted it in mid-1985, and the Prophet 2000 shipped it in September 1985, before the MMA and JMSC approved it in January 1986 | reported ([Music Technology, December 1986](https://www.muzines.co.uk/articles/the-new-standard/211)) |
| F2 | Sequential's own SysEx (ID `01`) dumps and requests every sound, preset and map, and can delete or recover sample memory | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) |
| F3 | **The floppy carries code as well as sounds**: the short 256-byte sectors from track 1 on hold "extra code" with a bootstrap, and the disk's ID block says how many | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| F4 | The disk is not a PC format: 80 tracks of five 1,024-byte sectors and one 256-byte sector; one side on 256 K-word units, two on 512 K-word units | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f)) |
| F5 | The three sample rates are an 8 MHz clock divided by 512, 256 and 192: 15.625, 31.25 and 41.67 kHz | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| F6 | No emulator was found; two open-source editors, [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) and [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus), and the disk tool [p2000floppy](https://sourceforge.net/projects/p2000floppy/) exist | inferred (from the search for this page) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
