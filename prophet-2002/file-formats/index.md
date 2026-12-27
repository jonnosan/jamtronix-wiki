# Sequential Prophet 2002: file and filesystem formats

Klaus Michael Indlekofer worked out the disk format and published it as working code, [p2000floppy](https://sourceforge.net/projects/p2000floppy/)
(GPL; release 1.2.1 of December 2019 read here). This page summarises its definitions. [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus)
reimplemented the format independently and checked it against 227 real disks (reported: [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample and parameter RAM | 16 sounds, 16 maps, 12 presets and the sample memory; lost at power-off | the panel | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| M2 | 3.5-inch floppy, Sequential's own layout | one whole memory image a disk: all parameters and all sample memory, and extra program code | the disk functions | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| M3 | MIDI | parameters as Sequential SysEx, samples as SDS | see [midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

## Formats

There is no directory or file system: each disk is a fixed image of memory.

### Geometry

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | Track | five sectors of 1,024 bytes (numbered 0–4), then one of 256 bytes (numbered 5): 5,376 bytes | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f)) |
| G2 | Side | 80 tracks: 430,080 bytes | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f)) |
| G3 | Disk | one side (420 KB image) for 256 K-word units; two sides (840 KB) for 512 K-word units, whose first side 256 K-word units can use | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f)) |
| G4 | Studio 440 | the same physical layout, its own contents | reported ([computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus), [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5648)) |

### Track 0, side 0

| ID | Sector | Holds | Tag |
|---|---|---|---|
| T1 | 0 | the 8 sounds of half A, 76 bytes each | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| T2 | 1 | the 8 sounds of half B | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| T3 | 2 | the 6 presets of half A (47 bytes each), then from `0x11A` its 8 maps (22 bytes each) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| T4 | 3 | the same for half B | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| T5 | 5 | the disk ID | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

The record layouts are those of the SysEx dumps ([midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#parameter-dumps)), one byte a field instead of two nibbles.

### Disk ID

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| I1 | `0x00` | 17 | `(C)SEQUENTIAL1985` | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I2 | `0x11` | 4 | `2000` | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I3 | `0x15` | 1 | sides minus one | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I4 | `0x16` | 1 | version: `0x10` for 1.0, `0x30` for 3.0 | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I5 | `0x17` | 3 | extra code parameters | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I6 | `0x1A` | 1 | how many short sectors hold extra code, bootstrap included | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| I7 | `0x1B`, `0x1C` | 1 each | half A, half B of sample memory: `0xF8` empty, `0xFB` used | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

The extra code's bootstrap is the first 29 bytes of the short sector of track 1 (reported: [p2000floppy](https://sourceforge.net/projects/p2000floppy/)).

### Sample memory

| ID | Item | Value | Tag |
|---|---|---|---|
| S1 | Word | 12-bit signed linear | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| S2 | Units | 1 K-word blocks; 128 K-word chunks; two halves, A from address 0 and B from the middle | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| S3 | On disk | sectors 0–4 of tracks from 1 up, two words in three bytes (`AB CD EF` = `DAB`, `CEF`), 682 words a sector; the sector order turns by one each track | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| S4 | Placement | half A from track 1, half B after it on side 0; on two-sided disks each half's second chunk at the same tracks on side 1 | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

### Sound record (76 bytes)

| ID | Offset | Contents | Tag |
|---|---|---|---|
| R1 | `0x00`–`0x0B` | amplitude and filter envelopes: release, second release, decay, sustain, attack, peak velocity sensitivity | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R2 | `0x0C`, `0x0E` | resonance, cut-off (16 bits each) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R3 | `0x10`–`0x13` | filter envelope amount, key tracking, attack and release velocity sensitivity | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R4 | `0x14`–`0x2B` | eight 24-bit addresses: begin, start, sustain loop start and end, release loop start and end, end, final | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R5 | `0x2C` | flags: sustain loop, release loop, back-and-forth, reverse, not deleted, sampled | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R6 | `0x2D`–`0x2F` | velocity mode, root key, tuning table | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R7 | `0x30`, `0x38`, `0x40` | for each of the half's 8 maps: transpose (or off), top key, relative mix | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| R8 | `0x48` | rate: `0xFF` 15.6 kHz, `0x00` 31.25 kHz, `0x01` 41.7 kHz | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

### Images

Disk images circulate as raw 420 KB or 840 KB `.img` files and as HxC `.hfe` files; p2000floppy converts an image to SysEx files, WAV and
a text listing, and SysEx back to an image; [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus) imports and
exports both kinds (reported: [p2000floppy](https://sourceforge.net/projects/p2000floppy/), [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus)).
