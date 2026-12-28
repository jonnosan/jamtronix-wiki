# Yamaha QX5FD: file and filesystem formats

What user data the QX5FD stores and how. The SysEx wrapping is in [midi-documented.md](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sequence RAM | tracks 1–8 and macros 1–32; about 20,000 notes | the panel | documented |
| M2 | 3.5" 2DD disk, 720 KB | up to 99 files, each tracks and macros chosen at save time plus the setup | Load/Save jobs ([menu-map.md](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#states)) | documented |
| M3 | SysEx dump | all or chosen tracks and macros | MIDI TRANSMIT and RECEIVE, or a dump request | documented |

## Formats

### Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| K1 | Format | the unit formats its own disks; the counter runs 00 to 80 while it does, so 80 tracks | documented; the track count inferred |
| K2 | Capacity | the manual's example shows 8 files of 159 KB with 554 KB free, about 713 KB in all | documented (the example) |
| K3 | Files | numbered 1–99; name of up to 8 characters (space, A–Z, 0–9 and punctuation), spaces when unnamed; size shown in kilobytes, not the memory blocks shown elsewhere | documented |
| K4 | Contents | the saved tracks and macros, with the setup data (setup memory chart, p. 59) | documented |
| K5 | Layout | not decoded. The SysEx header names NSEQ, and the Yamaha V50's NSEQ song files are reported to use the `.Axx` extension ([pekos.blogspot.com](http://pekos.blogspot.com/2010/01/)); [bendecaf/kseq2midi](https://github.com/bendecaf/kseq2midi) converts the derived KSEQ format and credits NSEQ as its parent; the V50 owner's manual is reported to describe NSEQ in its MIDI data format chapter ([Pekos Bill](http://pekos.blogspot.com/2010/01/)), a lead not read here. Whether a QX5FD disk is readable on a PC (a DOS-style FAT, as on later Yamaha gear) is not known | reported; the rest not known |
| K6 | Images | a Gotek with [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) works with HFE images | reported |

### Track and macro record

As held in memory and sent, nibble-split, inside a bulk dump ([QX5FD owner's manual](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 79); all documented.

| ID | Byte | Contents | Tag |
|---|---|---|---|
| L1 | `F0` | start of a record | documented |
| L2 | record number | 0–7 tracks 1–8; 8–39 macros 1–32 | documented |
| L3 | events | the sequence data; encoding not given | documented; the encoding not known |
| L4 | `F2` | end of record | documented |

The dump simply runs the records end to end, so a record can begin in one 4,096-byte block and finish in the next.

### Setup

Saved with every file and reset at power-on. From the setup memory chart (p. 59) and the job pages: time signature,
click, repeat, edit confirm, footswitch, locate delay, track labels; input and output assign, the five recording
filters; remote in and out, echo, device number; the three tempo memories and the clock source, as far as the scanned chart is legible. Byte layout not documented.
