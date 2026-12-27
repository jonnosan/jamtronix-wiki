# Akai S3000XL family: file and filesystem formats

What user data the samplers store and how. The disk layout and the program and sample headers are the S3000 family's
([S3000 family](https://wiki.jamtronix.com/s3000/file-formats/index.md#formats)); this page adds what is particular to the XL models and the S2000.
Nothing was checked against a disk here.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | CPU RAM and wave memory | programs, samples, multis, effects, while powered | the panel; SysEx | documented (SysEx document) |
| M2 | Flash cards (FMX008, 8 MB) | samples and programs kept without power; samples play straight from them | LOAD and SAVE, which ask for DISK or FLASHROM when a card is fitted | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| M3 | 3.5 inch floppy, DD or HD | the same; on the S2000 also its OS | LOAD, SAVE | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| M4 | SCSI hard disk, CD-ROM, magneto-optical | the same, in partitions (60 MB by default on the S2000) and volumes; hard-disk takes | LOAD, SAVE | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| M5 | DOS floppy | Standard MIDI Files for playback (CD3000XL: up to 50 songs, 300 KB) | the SMF page | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| M6 | Older libraries | S900, S950, S1000, S1100, S2000 and S3000 disks, but not their effects files | LOAD | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |

## Formats

### Floppy

The HD floppy of the S2000 (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Low level | 80 cylinders, 2 heads, 10 sectors of 1,024 bytes, MFM at 500 kbit/s; from cylinder 1 each track starts at sector 6 | reported |
| L2 | Block 0 | 64 directory entries of 24 bytes in the older layout | reported |
| L3 | Allocation table | at `0x600`, two bytes a block: `0x4000` reserved, `0xC000` end of file | reported |
| L4 | Label | at `0x1280`, in Akai's character code | reported |
| L5 | Directory | the 512-entry S3000 directory from `0x1400` | reported |
| L6 | Entry | name (12), 4 reserved, type, size (3, little-endian), first block (2), OS version (2) | reported |
| L7 | OS file | `OS`, type `0x63`, `0x40000` bytes, blocks 17 to 272 in one run | reported |

### Operating system file

Loaded at address 0 and started at `0x50`; it begins with the interrupt vectors, and the version word sits at
`0x1C` (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)). The S3000XL's OS saved to disk is the input that [LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL) patches
(reported). Neither project publishes Akai's image.

### Multi

16 parts, each with a program pointer and a MIDI channel; a part holds the same fields as a program header (reported:
[lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)). Over SysEx the header and the parts are fetched separately (documented: SysEx document).
The byte layout on disk is not decoded here.

### Program and sample

As the [S3000 family](https://wiki.jamtronix.com/s3000/file-formats/index.md#sample); the S2000's headers in RAM are 192 bytes, with pan at `0x18`, loudness `0x19`,
velocity `0x1A`, LFO 1 rate, depth and delay `0x21`–`0x23`, mod wheel `0x24`, tune in semitones `0x42` (reported:
[yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).
