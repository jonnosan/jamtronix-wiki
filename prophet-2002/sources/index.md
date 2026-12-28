# Sequential Prophet 2002: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Sequential, Prophet 2000 and Prophet 2002 operation manual, CM2000C, by Stanley Jungleib; with the 877/878 expansion addendum CN2000-2 and the System Exclusive document for V3.0 firmware (27 Jan 1986) | April 1986; scanned 2004 | [synthxl.com](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Operation-Manual.pdf) (scanned, read by OCR) | the whole MIDI and SysEx implementation, software levels 2.1 and 3.0, disk compatibility, the panel and disk functions |
| D4 | Sequential, Prophet-2000 technical manual TM2000A, by Rick Davies (including the 877/878 memory expansion) | December 1985 | [synthxl.com](https://www.synthxl.com/wp-content/uploads/2020/01/Sequential-Prophet-2000-Technical-Manual.pdf) (scanned, read by OCR) | CPU and every chip's role, interrupts, decoding, voice circuits, factory diagnostic disk, updates, software 2.1 |
| D5 | Sequential, Prophet 2000 manuel d'instructions CM2000B, French translation | October 1985 | [Audiofanzine](https://medias.audiofanzine.com/files/prophet-2000-2002-manuel-fr-480435.pdf) | the display-code list (`rO`), MIDI options of the earlier software |
| D2 | "MIDI Sample Dump Standard", Chris Meyer (Sequential), Music Technology | December 1986 | [muzines.co.uk](https://www.muzines.co.uk/articles/the-new-standard/211) | the sample dump, its history and the Prophet 2000's part in it |
| D3 | MIDI 1.0 specification, Sample Dump Standard | MMA | [MIDI Association](https://midi.org/midi-1-0-core-specifications) | the SDS messages |

Facts are paraphrased from these documents, not quoted. No copy was found on [soundprogramming.net](https://soundprogramming.net/synthesizers/sequential-circuits/sequential-circuits-prophet-2000/) (its links did not work on 28 Dec 2026); [ManualsLib](https://www.manualslib.com/manual/999433/Sequential-Prophet-2000.html) has the operation manual as images only.

## Firmware builds read

None, and none is linked: Sequential did not issue the EPROM images as files.

## Tools

| ID | Tool | What it does |
|---|---|---|
| L5 | Tesseract OCR | reading the scanned manuals |
| L1 | [p2000floppy](https://sourceforge.net/projects/p2000floppy/), Klaus Michael Indlekofer | disk images to SysEx, WAV and listings, and SysEx back to images; the source of the disk format here. A sister project, [kmi9000/p2000floppyio](https://github.com/kmi9000/p2000floppyio), reads and writes the floppies themselves; its GitHub page holds only the licence |
| L2 | [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) | editor and librarian over MIDI (macOS build; AGPL): samples by SDS, sounds, maps and presets by Sequential SysEx; WAV and SoundFont import |
| L3 | [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus) | a fork of it for Apple silicon, adding disk-image import and export (`.hfe`, `.img`) and Studio 440 tools |
| L4 | [HxC floppy emulator](https://hxc2001.com/floppy/forum/viewtopic.php?p=5648) | images the disks and stands in for the drive |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [p2000floppy](https://sourceforge.net/projects/p2000floppy/) | the complete disk layout and parameter records, in GPL code |
| A2 | [DOSputin's disk notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f) | geometry and capacities of the one- and two-sided disks |
| A3 | [Sound On Sound: Sequential's Prophet 2000 samplers, January 2004](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers) | Paul Wiffen's retrospective: models, dates, use, the panel |
| A4 | [International Musician, November 1985](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102) | review of a prototype |
| A5 | [Wikipedia: Prophet 2000](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000) | specifications, related models |
| A6 | [polynominal.com: Prophet 2002](https://polynominal.com/sequential-circuits-prophet-2002) | specifications, connections |
| A7 | [Synth DB: Prophet 2000/2002](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html) | the CEM3379 voice chip |
| A8 | [Vintage Synth Explorer: Prophet 2000](https://www.vintagesynth.com/sequential-circuits/prophet-2000) | overview |
| A9 | [HxC forum: old Prophet 2000](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455) | OS 2.1 and 4.3B, one- and two-sided disks |
| A10 | [Matrixsynth: Prophet 2002 Plus](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html) | a Plus unit: eight-output expander, 1 M-word memory, OS 4.3B |
| A11 | [Sound On Sound: Prophet 3000](https://www.soundonsound.com/reviews/sequential-prophet-3000-retrozone) | the 16-bit successor |
| A12 | [p2ksyx](https://sourceforge.net/projects/p2ksyx/) | by Klaus Michael Indlekofer, the author of [p2000floppy](https://sourceforge.net/projects/p2000floppy/): converts between p2k files and SysEx files for the Prophet 2000/2002 (GPL, 2019) |

No [MAME](https://github.com/mamedev/mame/tree/master/src/mame/sequential) driver for the Prophet 2000, 2002 or Studio 440 exists as of 28 Dec 2026.
