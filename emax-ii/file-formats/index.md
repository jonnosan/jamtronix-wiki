# Emax II: file and filesystem formats

What user data the Emax II stores and how. The OS image is in [boot-and-firmware.md](https://wiki.jamtronix.com/emax-ii/boot-and-firmware/index.md); how a
dump travels over MIDI is in the midi-* files.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample DRAM, 1 to 8 MB | the bank in use: samples, presets, sequences | the panel; lost at power-off | documented |
| M2 | 3.5" floppy, double density | the OS and one bank, or part of one: a large bank spans several floppies, up to 16 for 8 MB | Load Bank; Backup/Restore | documented; reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |
| M3 | SCSI hard disk | the OS and 100 bank slots, each as large as the unit's memory | Load Bank; Master 5, 6, 8 | documented; reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| M4 | SCSI CD-ROM | sample libraries; E-mu suggested Toshiba or Sony drives | Load Bank | reported ([Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)) |
| M5 | Serial EEPROM | probably calibration and settings | the panel | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emax.cpp)); contents inferred |

## Formats

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Geometry | 80 tracks, 2 sides, 10 sectors of 512 bytes a track (800 KB), sectors numbered from 1 | reported ([emaxio.h](https://synth-diy.org/yg-archives2/raw/emax/files/4_EMAX-SRC-FOLDER/9_EMAXIO.H), [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)) |
| L2 | Sharing | the Emax and Emax II use the same floppy format; an Emax II bank saved compressed loads on an Emax | reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)); documented |
| L3 | Layout | the OS on the formatted disk, then bank and sample data | reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)) |
| L4 | PC copy | [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt) saves a floppy's bank and sample data as a `.em2` file of 552,999 bytes: a 39-byte header of its own, then the data; the OS goes in a separate `.emx` file | reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)) |
| L5 | Capacity | 524,286 bytes of sample data a floppy | reported ([Sound On Sound, Jul 1998](https://www.soundonsound.com/reviews/emu-systems-emax-ii-retrozone)) |

A PC reads these floppies only with a driver that lets it handle 10-sector tracks (reported: [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt)).
[EMXP](https://www.emxp.net/) reads and writes Emax II files and floppies, and floppy-emulator images (reported).

### Bank

Not restated here: [ConvertWithMoss's Emax bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMAX_FORMAT.md) describe the bank the Emax and Emax II share, and [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes it (reported). Samples are 16-bit (documented). A bank holds 100 presets and the sequences (documented). Banks of
1 MB or less can be saved in a compressed form the first Emax loads (documented; reported:
[Music Technology, Feb 1990](https://www.muzines.co.uk/articles/e-mu-systems-emax-ii/300)). The Emulator III, ESI and
EOS samplers import Emax II banks (reported: [Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32);
see [ESI](https://wiki.jamtronix.com/esi/file-formats/index.md) and [E6400](https://wiki.jamtronix.com/e6400/index.md)).

### Hard disk

Not decoded. The disk is divided into 100 banks, each the size of the unit's memory, so a 2 MB unit uses at most
200 MB of a disk (reported: [Emax II FAQ](https://synth-diy.org/yg-archives2/raw/emax/files/5_EMAX-SDSLOADER-Program/7_emax.faq.htm)).
Whether this is the EMU3 filesystem of the Emulator III and later is not known.
