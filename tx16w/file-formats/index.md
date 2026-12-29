# Yamaha TX16W: file and filesystem formats

What user data the TX16W stores and how. The OS file itself is in [boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Wave and system RAM | everything in use; lost at power-off | the panel | documented |
| M2 | 3.5-inch 720 KB floppy | the OS, waves, filter tables, voices with timbres, performances, setups | Utility, disk jobs | documented |
| M3 | MIDI | waves by Sample Dump Standard; other memories as Yamaha bulk data | Utility, job 7 | documented |

## Formats

### Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Geometry | 80 tracks, 2 sides, 9 sectors of 512 bytes: 720 KB, MFM, 300 rpm | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5938)) |
| D2 | Filesystem | MSX-DOS (a FAT12 close to MS-DOS's); boot sector with the BPB at `0x0B`, two FATs of 3 sectors, 112 root entries, 2 sectors a cluster, media byte `0xFE` | documented (MSX-DOS); reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| D3 | Sector-0 mark | the first two sectors of track 0, side 1 carry sector number 0 in their headers; that cluster is marked bad. Yamaha's OS refuses a disk without them, and a PC cannot make such a disk with its usual format | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| D4 | FATs | the TX reads and writes only the first FAT; an Atari ST, which uses the second, sees a stale disk | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| D5 | Typhoon | reads ordinary 720 KB DOS disks; names of eight characters at most | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html), [NuEdge](http://www.nuedge.net/typhoon2000/WhatIsTyphoon2000.htm)) |

### File names

| ID | Extension | Holds | Tag |
|---|---|---|---|
| N1 | `.W` + two characters | one wave | reported ([yu2924/TXWConvert](https://github.com/yu2924/TXWConvert)) |
| N2 | `.V` + two characters | 32 voices with 64 timbres | reported ([yu2924/TXWConvert](https://github.com/yu2924/TXWConvert)) |
| N3 | `.U` + two characters | 32 performances | reported ([yu2924/TXWConvert](https://github.com/yu2924/TXWConvert)) |
| N4 | `T8WSYS.SYS` | the OS | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |

The manual lists the types a disk holds: filter tables and waves one to a file; 32 filters, voices with timbres, and performances each as one
file; and a setup, which names the files it needs and can load a whole machine (documented).

### Wave files

A 32-byte header, then the samples. Worked out by others and implemented in [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c)
(its `txw` format, which reads and writes these files).

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| W1 | `0x00` | 6 | `LM8953` | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c)) |
| W2 | `0x06` | 10 | zero; the first byte doubles as a copy-protect flag on commercial disks (1 or 2 = protected) | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W3 | `0x10` | 6 | amplitude EG (not decoded) | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W4 | `0x16` | 1 | `0x49` looped, `0xC9` not looped | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W5 | `0x17` | 1 | rate: 1 = 33 kHz, 2 = 50 kHz, 3 = 16 kHz | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W6 | `0x18` | 3 | attack length in words, low byte first; only bit 0 of the third byte belongs to it, the other 7 bits hold a rate code | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W7 | `0x1B` | 3 | loop (repeat) length, the same way | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W8 | `0x1E` | 2 | unused, zero | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |
| W9 | `0x20` | to the end | 12-bit samples, two in three bytes: first sample's high byte, the two low nibbles, second sample's high byte | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)) |

There is no loop point as such: a wave is an attack part played once and a repeat part looped while the key is held, each at most 128 K words,
so a wave holds at most 256 K words. The rate codes in W6 and W7 are `0x06`/`0x52` for 33 kHz, `0x10`/`0x00` for 50 kHz and `0xF6`/`0x52` for 16 kHz
(reported: [Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec)); SoX uses them when byte W5 is not one of 1 to 3 (reported: [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c)).

### Data files in OS 2.06

| ID | File | What it is | Tag |
|---|---|---|---|
| X1 | `FILSYS.SYS` (20,480 bytes) | data, not code: the velocity, key-scale and spread curves, labelled version 01.09 of 21 Nov 1987 inside; loaded by name by the OS and the filter page | code |
| X2 | the 16 `.T` filter tables | coefficient sets for the LM8953 filter (low, high, band and notch pass, shelves, peak and Q variants), tagged `LM8953` in each header; a new response could be a new table, data only | code; inferred (a new table) |

### Voices, performances, setups

Not decoded in any public document found. [yu2924/TXWConvert](https://github.com/yu2924/TXWConvert) reads them to turn a whole disk into SFZ, so its
source holds a working layout; it was not read for this page.

### Typhoon files

Typhoon's own wave format is AIFF-C with a lossless compression (DWVW); it also writes plain AIFF and reads Yamaha waves (reported:
[Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)). Its voice and performance files are not described in public.
