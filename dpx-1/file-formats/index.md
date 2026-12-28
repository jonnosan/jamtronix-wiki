# Oberheim DPX-1: file and filesystem formats

What user data the device stores and how. The DPX-1 reads other makers' disks and converts them; none of the formats
is decoded here. The source machines' own formats are described in their folders where they exist.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample RAM, 1 MB | the loaded sounds and presets; lost at power-off | — | documented |
| M2 | 5.25" floppy | Emulator II performance disks | LOAD DISK | documented |
| M3 | 3.5" floppy | Prophet 2000-series, Mirage, Akai S900 and DPX backup disks | LOAD DISK | documented |
| M4 | CD-ROM (CDS3) | Optical Media's libraries, loaded as if from floppy; the drive starts the load | the CDS3's keypad | documented |
| M5 | HDX-20 hard disk | 20 MB in 19 banks | its own manual (not seen) | documented |

## Formats

### What it reads

The display shows the format found while loading (documented).

| ID | Format | Display | Data on the source | Notes | Tag |
|---|---|---|---|---|---|
| R1 | E-mu [Emulator II](https://wiki.jamtronix.com/emulator-ii/file-formats/index.md) | `E2` | 8-bit companded | performance disks only: library disks lack data the DPX-1 needs | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| R2 | Sequential [Prophet 2000, 2002, 2002+](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md) | `P2` | 12-bit linear | disks of samples without presets cannot be used; dynamic allocation, mode 4 and the 2002+'s fixed outputs are reproduced; a bad block can be skipped by pressing EXECUTE again | documented |
| R3 | Ensoniq Mirage (DSK-8, DMS-8) | `En` | 8-bit | all three of a disk's setups load at once; mono mode mapped to fixed voices | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| R4 | [Akai S900](https://wiki.jamtronix.com/s900/file-formats/index.md) | not stated | 12-bit | from 2.1; one-shot, reverse, velocity to filter and bend range from 2.2 | documented |
| R5 | CD-ROM | `Cd` | the library's own | | documented |
| R6 | Sample dump | `UF` | universal format | received over MIDI, not a disk | documented |
| R7 | DPX backup | `dP`, or the source's code with the right-hand decimal point lit | Oberheim's own | from 2.2; the left decimal point shows saved settings | documented |

### The DPX backup disk

Written from 2.2, on 3.5" double-sided double-density disks only, after formatting them in the unit (about two
minutes, with a verify). It holds the samples and their playback settings in Oberheim's own layout, so only a DPX-1
reads it; it loads faster than the source disk. The SP function adds the panel settings: patch number, channel and
omni, fine tune, controllers, MIDI echo, filter limit, dual oscillator, filter and transpose offsets. The layout itself
is not published (documented: [addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)).

### Floppy emulators

Owners recommend HFE images for every format, IMG being enough for S900 disks; an Emulator II image cannot be loaded
from an emulator fitted in the 3.5" bay, so Emulator II sounds are kept as DPX backups ([r-massive.com](https://zine.r-massive.com/oberheim-dpx-1-archive/)) (reported).

The DPX-1's own disk format, presumably that of its backup disks (inferred), is 80 cylinders on two sides at
250 kbit/s MFM, with six sectors a track of mixed sizes, five of 1,024 bytes and one of 512 (IDs 0 to 5), which a PC
floppy controller does not write; [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) takes it as a `.DPX` image (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=2669)).
