# Akai S950: file and filesystem formats

The S950 uses the [S900's](https://wiki.jamtronix.com/s900/file-formats/index.md) filesystem and files, with high-density floppies added.
Klaus Michael Indlekofer's [akaiutil](https://sourceforge.net/projects/akaiutil/) reads, writes and formats both;
this page summarises it and links the S900 page for the byte tables. Nothing was checked on a unit or a disk by us.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM | everything; nothing survives power-off | the panel, MIDI | documented |
| M2 | 3.5" floppy: 800 KB double density, 1.6 MB high density | samples, programs, drum settings, a whole memory | DISK | documented; sizes reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| M3 | hard disk, CD-ROM: through the IB-105 (Atari, Supra) or IB-109 (SCSI); at most about 64 MB | volumes of S900 files | DISK | documented; size reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| M4 | S900 and S1000 disks | read: S900 disks fully, S1000 disks with the extra bits dropped (programs may load without their samples) | DISK | documented |

## Formats

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Low-level, DD | MFM, 80 tracks, 2 sides, 5 sectors of 1,024 bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| L2 | Low-level, HD | MFM, 80 tracks, 2 sides, 10 sectors of 1,024 bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| L3 | Header, DD | 4 blocks: 64 directory entries, a map entry for each of the 800 blocks | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| L4 | Header, HD | 5 blocks: the same, the map covering 1,600 blocks; identical to the DD header up to the 800th map entry | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |

Directory entries, file types, the sample, program, drum and overall-settings files and the compressed sample form
are as on the S900: [S900 file formats](https://wiki.jamtronix.com/s900/file-formats/index.md#formats) (reported:
[akaiutil](https://sourceforge.net/projects/akaiutil/)). A sample's rate field is in hertz, so 48 kHz samples fit
the same header (inferred).

### Conversions others report

| ID | Item | Tag |
|---|---|---|
| X1 | a full DD disk loads into an unexpanded S950 in about 40 seconds | reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| X2 | S900 velocity-switch programs load with their soft samples silent (start point at the end); setting the start to 0 fixes it | documented (the manual's addendum) |
| X3 | tools that repack DD images as HD images, and extract samples to WAV, are on [R-Massive's archive](https://zine.r-massive.com/akai-s900-archive/) | reported |
| X4 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) reads S950 floppy images and S950-format CDs | reported |
| X5 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads S900 and S950 disk images | reported ([ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-s900s950-series-disk-image)) |
