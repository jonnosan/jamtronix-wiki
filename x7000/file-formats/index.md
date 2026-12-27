# Akai X7000 and S700: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM | samples and programs; lost at power-off unless the battery option is fitted | the panel, MIDI | documented; the option reported ([polynominal.com](https://www.polynominal.com/akai-s700)) |
| M2 | 2.8" Quick Disk, built in | one side a sample: its sound, edit settings and the programs that use it; 128 KB over the two sides | SAVE, VERIFY, LOAD | documented |
| M3 | S612 disks | read: an S612 sample loads into an S700 or X7000; the other way is not possible, because programs are stored with the sample | LOAD | reported ([Sound On Sound, Jan 1987](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493), [Sound On Sound, 2001](https://www.soundonsound.com/reviews/akai-s700)) |

## Formats

### Quick Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| Q1 | Medium | one spiral track a side; read and written by an MB87013 controller | documented; the chip reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| Q2 | Image files | `.QD`, used by the [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) and [FlashFloppy](https://github.com/keirf/FlashFloppy/wiki/Quick-Disk); a blank image comes with each and is formatted on the sampler | reported |
| Q3 | S700 against S612 | the X7000 uses the S700's Quick Disk format, not the S612's | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288)) |
| Q4 | Verify | compares the disk with memory, so it fails unless the disk was just saved or loaded | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288)) |

The byte layout of a saved sample (one sample a side, with the programs, rate codes and parameters) is described by [ConvertWithMoss's S700/X7000 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md), and [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads `.qd` images (reported); it is not restated here. MAME's driver does not yet
support the disk (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)).
