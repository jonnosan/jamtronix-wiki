# Akai S612: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | RAM | one sample and its settings; lost at power-off | the panel | documented |
| M2 | 2.8" Quick Disk in the MD280 drive | one sample a side, with its loop and edit settings and tuning | SAVE, VERIFY, LOAD; about 8 s each | documented |
| M3 | Commodore cassette recorder | the same | SAVE, VERIFY, LOAD; about 120 s each | documented; the socket only on early units, reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| M4 | S700 and X7000 | can load S612 disks; the S612 can't read theirs | — | reported ([Sound On Sound, Jan 1987](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493)) |

## Formats

### Quick Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| Q1 | Disks | 2.8", the same blanks as Sharp's and Korg's Quick Disk machines | reported ([Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209)) |
| Q2 | Drive | the MD280 holds its own controller (a Z80 SIO and logic) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| Q3 | Emulation | the [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) lists the MD280 as tested; `.QD` images, formatted on the sampler | reported |
| Q4 | Against the S700 | the S612's Quick Disk format differs from the S700's and X7000's | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288)) |

The byte layout of a Quick Disk sound (one sound a side: 32 parameter bytes, then the wave memory) and of the SysEx sound dump is described by [ConvertWithMoss's S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md), and [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads `.qd` images (reported); it is not restated here. No description of the tape format was found.
