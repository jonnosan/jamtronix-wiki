# Akai S900: file and filesystem formats

Klaus Michael Indlekofer worked out the S900 and S950 filesystem and file layouts and published them as working code in
[akaiutil](https://sourceforge.net/projects/akaiutil/) (GPL, version 4.7). This page summarises that code; nothing
here was checked on a unit or an original disk by us. All values are little-endian (reported:
[akaiutil](https://sourceforge.net/projects/akaiutil/)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM | everything; nothing survives power-off | the panel, MIDI, RS-232 | documented |
| M2 | 3.5" double-density floppy, 800 KB | samples, programs, drum and overall settings, a whole memory | DISK function | documented; size reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| M3 | hard disk, up to about 64 MB, through an interface option | the same, in volumes | DISK function | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

## Formats

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Low-level | MFM, 80 tracks, 2 sides, 5 sectors of 1,024 bytes a track: not a PC format | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| L2 | Blocks | 1 KB, 800 of them | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| L3 | Header | the first 4 blocks: 64 directory entries of 24 bytes, then a 2-byte map entry for each of the 800 blocks; no volume label (zeros) | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| L4 | Map | each entry is the next block of the file, or `0x8000` for its last block; `0x0000` free, which is also the mark for the header's own blocks | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

### Directory entry (24 bytes)

| ID | Offset | Size | Field | Tag |
|---|---|---|---|---|
| E1 | `0x00` | 12 | name: 10 characters used, the rest zero | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E2 | `0x0C` | 4 | tags, all zero on the S900 | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E3 | `0x10` | 1 | file type, an upper-case letter (E10) | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E4 | `0x11` | 3 | size in bytes | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E5 | `0x14` | 2 | first block | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E6 | `0x16` | 2 | zero; for a compressed sample, its size uncompressed in blocks | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

| ID | Type | File | Tag |
|---|---|---|---|
| E10 | `S` | sample | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E11 | `P` | program | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E12 | `D` | drum-trigger settings, default name `DRUM SET` | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E13 | `O` | overall settings, default name `OVERALL SE` | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| E14 | `F`, `M` | a "fixup" file; a memory image (not decoded) | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

Upper-case types mark S900 and S950 files; the S1000 uses lower-case (reported: [akaiutil](https://sourceforge.net/projects/akaiutil/)).

### Sample file

A 60-byte header, then the sample data (reported: [akaiutil](https://sourceforge.net/projects/akaiutil/)).

| ID | Offset | Size | Field | Tag |
|---|---|---|---|---|
| S1 | `0x00` | 10 | name | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S2 | `0x10` | 4 | length in samples | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S3 | `0x14` | 2 | sample rate, Hz | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S4 | `0x16` | 2 | nominal pitch, 1/16 semitone (960 = C3) | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S5 | `0x18` | 2 | loudness offset, signed | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S6 | `0x1A` | 1 | replay mode `O`, `L`, `A` | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S7 | `0x1C` | 4, 4, 4 | end, start, loop length | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S8 | `0x28` | 2 | DMA list address, written by the sampler | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S9 | `0x2A` | 1 | type: `0x00` normal, `0xFF` velocity crossfade | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S10 | `0x2B` | 1 | direction `N` or `R` | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| S11 | `0x36` | 4 | absolute address in memory, written by the sampler | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

The same fields travel over MIDI in the sample-parameters message ([A11](https://wiki.jamtronix.com/s900/midi-documented/index.md#akai-exclusive-data-received-and-sent)).

### Sample data

| ID | Form | Layout | Tag |
|---|---|---|---|
| W1 | plain | 12-bit, 3 bytes for every 2 samples: the first half of the sample as 16-bit words (top 8 bits in the second byte, next 4 in the top of the first), then the top 8 bits of each sample of the second half, whose low 4 bits sit in the low nibbles of the first half's words | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| W2 | compressed (disk OS 4.0) | groups of 10 samples, each led by a 4-bit code giving how many bits the next change of slope takes (0 = no change); a delta code | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/), [R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |

### Program file

A 38-byte header (name, keygroup count, positional crossfade flag), then 70 bytes per keygroup: key range, velocity
switch point, flags (constant pitch, velocity crossfade, one-shot), output, MIDI channel offset, and for the soft and
loud sample its name, tuning in 1/16 semitone, filter and loudness. Addresses inside it are rewritten by the sampler
(reported: [akaiutil](https://sourceforge.net/projects/akaiutil/)). The MIDI form ([A10](https://wiki.jamtronix.com/s900/midi-documented/index.md#akai-exclusive-data-received-and-sent)) carries more fields
than akaiutil decodes from the disk form.

### Drum and overall settings

| ID | File | Layout | Tag |
|---|---|---|---|
| G1 | drum settings | 262 bytes: the trigger board's on and sensitivity bytes, then 8 × 30-byte input blocks (input, MIDI channel and note, gain, threshold, ASK90 or ME35T interface, times in quarter milliseconds) | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| G2 | overall settings | 40 bytes: selected program, test-note channel, key and velocity, basic channel and omni, CC 7 loudness, control port (1 MIDI, 2 RS-232), program change, pitch-wheel range, RS-232 rate in tens of baud | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

### Hard disk

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Blocks | 8 KB; at most 8,191 (about 64 MB). Usual sizes: Atari SH205 2,601 blocks, Supra 20M 2,500, Supra 30M 3,812, Supra 60M 7,624 | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| H2 | Header | 4 blocks: a root directory of 128 volumes (10-character name, start block), the disk size, a copy of the first map entries, then the map; `0xFFFF` marks system blocks, `0x8000` the end of a directory or file | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| H3 | Volume | one block: 128 directory entries as on the floppy | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

Other tools: [Awave Studio](https://www.fmjsoft.com/awavestudio.html) reads S900 and S950 floppy images
(reported), and the tools on [R-Massive's archive](https://zine.r-massive.com/akai-s900-archive/) extract samples
from and build disk images for floppy emulators (reported). [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)
reads and writes raw `.img` floppy images (reported). [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads S900 and S950 disk images (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-s900s950-series-disk-image)).
