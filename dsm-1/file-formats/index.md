# Korg DSM-1: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | wave memory (RAM) | the current system: 4 banks of samples, multisounds, programs, combinations | lost at power-off | documented |
| M2 | 3.5-inch 2HD floppy, Performance disk | one whole system | System mode functions 1 and 2 | documented |
| M3 | 3.5-inch 2HD floppy, Work disk | single multisounds and harmonics data | Edit Multisound, Harmonic Synthesis and Disk Utility modes | documented |
| M4 | DSS-1 disk (DD) | up to four DSS-1 systems (A–D), read only | System mode function 3 | documented |

A DSS-1 system holds up to 32 programs, 32 multisounds and about 520,000 words of sound (documented). Only oscillator 1's multisounds play on the DSM-1 (reported: [Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)).

## Formats

### Disk geometry

| ID | Disk | Geometry | Tag |
|---|---|---|---|
| G1 | DSM-1 | 80 cylinders, 2 sides, 10 sectors of 1,024 bytes, high density: 1,600 KB | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)) |
| G2 | DSS-1 | 80 cylinders, 2 sides, 5 sectors of 1,024 bytes, double density: 800 KB | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)) |

Neither is a PC format. Owners make images with CopyQM on a PC drive and convert them for floppy emulators (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)); the [R-Massive archive](https://zine.r-massive.com/?p=6555) offers converters from CopyQM images to raw and HFE images, and a DSS-1 program lister.

The manual advises reformatting Work disks from time to time because access slows after many saves (documented), which suggests the files fragment (inferred).

### Directory and file layout

Not decoded. No published description of the directory, the allocation table or the system file was found.

### Data as sent over MIDI

The multisound, program and combination records have documented byte layouts in their SysEx dumps ([midi-documented.md](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#sysex-function-byte-after-f0-42-3n-15)); whether the disk files use the same layout is not known.
