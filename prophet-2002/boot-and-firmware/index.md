# Sequential Prophet 2002: boot and firmware

## Firmware images

The program is in EPROMs ("Op ROM"); no Sequential document listing the versions was found. Versions named by owners:

| ID | Version | Seen | Tag |
|---|---|---|---|
| V1 | 2.1 | on an early Prophet 2000 | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)) |
| V2 | 4.3B | called the latest; fitted with a 1 M-word memory expansion in one Plus unit offered for sale | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |

Aftertouch on the Prophet 2000 arrived with a later software update (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)).
Sequential did not issue the images as files; copies of the EPROMs circulate among owners, and none is linked here.

### Code on the floppy

Every Prophet disk has a 29-byte ID block in the short sector of track 0 ([file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md#disk-id)) that names a disk
version (1.0 or 3.0), gives three bytes of "extra code parameters" and counts the short sectors that hold extra code with its bootstrap,
which starts at track 1 (reported: [p2000floppy](https://sourceforge.net/projects/p2000floppy/)). So part of the program can come from the disk.
That fits an owner being told a unit failed because it lacked "the right OS floppy disk" (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)).
What the extra code does was not found (open question Q1).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Power-on: the unit starts in preset mode; a disk in the drive is loaded at once | reported ([International Musician](https://www.muzines.co.uk/articles/sequential-circuits-prophet-2000/5102)) |
| B2 | It looks at both sides of the disk at start-up, so a one-sided disk on a two-sided unit may matter | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)); untried |
| B3 | The extra code and bootstrap on the disk (see above) are presumably read during this load | inferred |

No power-on key combination is documented in the sources found.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the EPROMs with a newer set; there is no loader over MIDI | reported ([Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)); the absence inferred |
| U2 | Use a system disk that matches the unit's version and memory | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11455)) |
| U3 | Memory: Sequential's 256 K-word expansion for the 2000 (the 2002+ name was also used for memory-upgraded units); a later third-party 1 M-word board | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| U4 | Disk drive: replaced by USB floppy emulators (Gotek, HxC), which take `.hfe` images | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5648), [polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the extra code on a floppy is: patches, the sampling program, or a loader |
| Q2 | Which versions came between 2.1 and 4.3B, what each changed, and the dates |
| Q3 | Whether the program has a test mode |
