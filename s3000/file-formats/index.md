# Akai S3000 family: file and filesystem formats

What user data the samplers store and how. Akai published no disk format; the tables below are Hiroyuki Ohsaki's,
from his 1993 analysis, as given in [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html), with other projects where they add to it. Nothing
was checked against a disk here.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | CPU RAM and wave memory | programs, samples, effects, cue and take lists, while powered | the panel; SysEx | documented (SysEx document) |
| M2 | 3.5 inch floppy, DD or HD | the same | DISK mode | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
| M3 | SCSI hard disk, magneto-optical, CD-ROM | the same, in partitions and volumes; hard-disk recording takes on the S3200 | DISK mode | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |
| M4 | DAT, through the IB-302D | a backup of programs and samples | DISK mode | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)); format reported ([kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode)) |
| M5 | older Akai disks | S900, S950, S1000 and S1100 disks are read; the S1000 and S1100 could not read S3000 disks until an update | DISK mode | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525)) |

## Formats

The floppy and hard-disk layout is the S1000's with a larger directory ([S1000 family](https://wiki.jamtronix.com/s1000/file-formats/index.md#formats)): numbers
are little-endian, names use Akai's 40-character code, and a hard disk is in 8 KB blocks.

### Directory

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Entries | two directory blocks a volume, for 512 entries (the S1000 has 128) | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| L2 | Floppy | the 512-entry directory starts at `0x1400`, after the 64 entries the S1000 layout keeps in block 0 | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| L3 | Types | `0xF0` S3000 program, `0xF3` S3000 sample, besides the S1000 types | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| L4 | Allocation | the value `0x0080` reserved, on the S3000 only | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| L5 | Tags | the CD3000 adds tags (user subfolders), on hard disks only | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |

### Sample

A header of `0x00`–`0xBD`, then the data from `0xBE` (reported: [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)).

| ID | Offset | Field | Tag |
|---|---|---|---|
| S1 | `0x00` | header ID: 1 = S1000, 3 = S3000 | reported |
| S2 | `0x01` | bandwidth: 0 = 10 kHz, 1 = 20 kHz | reported |
| S3 | `0x02` | original pitch, 24–127 (C0 to G8) | reported |
| S4 | `0x03`–`0x0E` | name | reported |
| S5 | `0x13` | playback: 0 loop in release, 1 loop until release, 2 no loop, 3 play to end | reported |
| S6 | `0x1A`–`0x1D` | length, in sample frames | reported |
| S7 | `0x1E`–`0x25` | play start and end | reported |
| S8 | `0x26`–`0x87` | eight loops, each start, length and times | reported |
| S9 | `0x88`–`0x89` | stereo partner (internal) | reported |
| S10 | `0x8A`–`0x8B` | sample rate in Hz | reported |
| S11 | `0x8C` | hold loop tune offset | reported |
| S12 | data | 16-bit linear; [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) calls it unsigned | reported |

### Program

A common part of `0xC0` bytes, then one `0xC0` slot per keygroup (reported: [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)).

| ID | Offset | Field | Tag |
|---|---|---|---|
| P1 | `0x00` | header ID, 1 | reported |
| P2 | `0x03`–`0x0E` | name | reported |
| P3 | `0x0F`–`0x10` | MIDI program number and channel (`0xFF` = omni) | reported |
| P4 | `0x11` | polyphony, 1–32 (1–16 on the S1000) | reported |
| P5 | `0x13`–`0x14` | play range, low and high key | reported |
| P6 | `0x2A` | number of keygroups, 1–99 | reported |
| P7 | `0x41`–`0x42` | tune offset | reported |
| G1 | keygroup `0x00` | block ID, 2 | reported |
| G2 | keygroup `0x03`–`0x04` | key range | reported |
| G3 | keygroup `0x07` | filter frequency | reported |
| G4 | keygroup `0x0C`–`0x0F` | amplitude envelope: attack, decay, sustain, release | reported |
| G5 | keygroup `0x22`–`0x2D` | sample name of the first zone | reported |
| G6 | keygroup `0x2E`–`0x2F` | velocity range | reported |

Many fields are left as unknown by the source. Over SysEx the S3000-family headers are 192 bytes (reported: [michaelsanois/mesa2-research](https://github.com/michaelsanois/mesa2-research), for the S2000).

### Setups (CD3000)

A Setup file keeps a list of marked CD-ROM files and the edits made to them, on floppy, and works only with named CD-ROMs (reported: [Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)). Not decoded.

### Converters

[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes S1000 and S3000 volumes, programs and samples in disk and CD-ROM images (`.iso`, `.img`), and MESA `.S3P` programs (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-s1000s3000-series-disk-image)).
