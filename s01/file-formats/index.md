# Akai S01: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | sample memory, 1 or 2 MB | 8 samples, one per bank, and their settings, while powered | the panel; MIDI bulk dumps | documented |
| M2 | 3.5 inch floppy, 2DD or 2HD (HD up to 1.44 MB as reviewed) | single samples, or the whole memory as one "All" file; files are numbered in turn and cannot be named | DISK in the parameter matrix: load, save, delete, format | documented; reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| M3 | S1000 and S1100 floppies | samples only, not programs; their 44.1 and 22.05 kHz samples need retuning, for which the manual has a table | DISK | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| M4 | S900 and S950 floppies | read, staying 12-bit, by [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001); not compatible, by [Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362) | DISK | reported |

## Formats

Not decoded. The disk tools that read the S1000 and S3000 filesystems, such as [akaiutil](https://sourceforge.net/projects/akaiutil/), do not list
the S01. Whether S01 disks use the S1000 layout ([S1000 family](https://wiki.jamtronix.com/s1000/file-formats/index.md#formats)) is not known; that the S01
reads S1000 disks makes it likely (inferred). An owner gives the OS 1.0 floppy as two sides of 80 tracks, ten 1,024-byte
sectors a track, 500 kbit/s MFM: 1,638,400 bytes (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=12827)), the S1000's HD geometry; the 1.44 MB
figure in a review is then the PC format's (inferred).
