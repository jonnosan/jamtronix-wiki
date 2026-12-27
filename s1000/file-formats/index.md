# Akai S1000 family: file and filesystem formats

What user data the sampler stores and how. Akai published no disk format; everything below comes from people who
worked it out, and nothing was checked against a disk here.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | CPU RAM and wave memory | programs, samples, drum settings, while powered | the panel; SysEx | documented |
| M2 | 3.5 inch floppy, DD or HD | programs, samples, drum settings, the OS | DISK mode | documented |
| M3 | SCSI hard disk, magneto-optical or CD-ROM | the same, in partitions and volumes; the OS on the first volume | DISK mode, through the IB103 card or the S1100's SCSI | documented (version 2.0 notes) |
| M4 | DAT, through the IB104 digital interface | a backup of memory or a hard disk, as a digital audio stream | DISK mode | documented (version 2.0 notes); format reported ([kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode)) |
| M5 | S900 and S950 floppies | read: samples and, from version 2.0, programs; converted as they load | DISK mode | documented (version 2.0 notes) |

## Formats

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Low-level format | 80 cylinders, 2 sides, 1,024-byte sectors: 10 a track on HD (1.6 MB), 5 on DD | reported ([lakai](https://lakai.sourceforge.net/docs/readfloppy.html)); DD inferred from the S2000's code ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| L2 | Directory | in block 0: 64 entries of 24 bytes | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)), for the shared S1000/S3000 layout |
| L3 | Allocation table | at `0x600`, a 16-bit little-endian word per 1 KB block: `0x0000` free, `0x4000` reserved, `0xC000` end of file, anything else the next block | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| L4 | Label | at `0x1280`, 12 characters in Akai's code | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |

### Hard disk

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Block | 8 KB (`0x2000`) | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| H2 | Partitions | from version 2.0, a disk over 60 MB is split into partitions lettered A, B, …; older disks stay readable | documented (version 2.0 notes) |
| H3 | Partition layout | `0x0000` disk information; `0x00CA`–`0x0709` 100 volume entries of 16 bytes; `0x070A` the allocation table; `0x6000` the first volume's file entries | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| H4 | Entries per volume | 128 on the S1000; the S3000 doubles the directory to two blocks for 512 | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| H5 | Volume load number | each volume can carry a MIDI program number that loads it | documented (version 2.0 notes) |

### Directory entry

24 bytes, numbers little-endian (reported: [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| E1 | `0x00` | 12 | name, Akai's character code | reported |
| E2 | `0x0C` | 4 | not known | reported |
| E3 | `0x10` | 1 | type: `0x64` drum settings, `0x70` S1000 program, `0x71` QL, `0x73` S1000 sample, `0x78` effects; `0x63` the OS | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)); `0x63` reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| E4 | `0x11` | 3 | size in bytes | reported |
| E5 | `0x14` | 2 | first block | reported |
| E6 | `0x16` | 2 | OS version, on an OS entry | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |

### Names

12 characters from a set of about 40: the digits 0–9, a space, A to Z, `#`, `+`, `-`, `.` (documented: the SysEx document; reported on disk by [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)).

### Sample

The S1000 sample file is the S1000 header with sample header ID 1; the S3000 uses ID 3 and a longer header. Field table: [S3000 family](https://wiki.jamtronix.com/s3000/file-formats/index.md#sample). Selected S1000 facts:

| ID | Field | Value | Tag |
|---|---|---|---|
| S1 | header | about 150 bytes in memory, as in the SysEx blocks | documented (SysEx document) |
| S2 | sample data | 16-bit linear after the header; [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) calls it unsigned | reported |
| S3 | rates | 44,100 or 22,050 Hz natively | documented |

### Program

A common block, then one block per keygroup with four velocity zones each (documented: SysEx document). The S1000
allows up to 16 voices per program where the S3000 allows 32 (reported: [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)). Field table: [S3000 family](https://wiki.jamtronix.com/s3000/file-formats/index.md#program).

### DAT backup

A backup through the IB104 is recorded as digital audio; [kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode) turns a bit-exact
recording of it back into disk images (reported).

### Converters

[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes S1000 and S3000 volumes, programs and samples in disk and CD-ROM images (`.iso`, `.img`) (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-s1000s3000-series-disk-image)).
