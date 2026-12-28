# Yamaha A3000, A4000 and A5000: file and filesystem formats

Yamaha published the bulk dump layouts (see [midi-documented.md](https://wiki.jamtronix.com/a5000/midi-documented/index.md#bulk-dump)) but not the disk formats. What is below comes
from [tphzz/axklib](https://github.com/tphzz/axklib), whose [format pages](https://tphzz.github.io/axklib/axklib/formats.html) describe all
three media and were tested against A4000 and A5000 hardware, and from the [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample RAM (SIMMs) | samples, banks, programs, sequences in use; lost at power-off | the panel | documented |
| M2 | EEPROM | system settings | the OS | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| M3 | Floppy, 1.44 MB or 720 KB | volumes of objects, one file each | DISK mode | documented |
| M4 | Hard disk, ZIP, MO (SCSI or internal) | up to 8 partitions of volumes | DISK mode; FORMAT makes 2 to 8 partitions | documented |
| M5 | CD-ROM | factory and third-party libraries; reads only | DISK mode | documented |
| M6 | CD-R/RW (A4000/A5000) | backups of up to 8 disks, or audio CDs | DISK, COMMAND: BACKUP, CD-DA | documented |
| M7 | MIDI | every object as Yamaha bulk data; samples by SDS | see [midi-documented.md](https://wiki.jamtronix.com/a5000/midi-documented/index.md#bulk-dump) | documented |

## Formats

### Objects

Every stored object is a file that starts with `FSFSDEV3SPLX` followed by four type letters: `SMPL` sample, `SBNK` sample bank, `PROG`
program, `SEQU` sequence, and others (reported: [axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).
A volume groups them in folders named after the types (`PROG`, `SBNK`, `SMPL`, `SBAC`, `SEQU`).

Sample parameters come in two generations (reported: [axklib](https://tphzz.github.io/axklib/axklib/sample-formats.html)):

| ID | Format | Parameter bytes | Written by | Tag |
|---|---|---|---|---|
| G1 | A3000 | 188 | A3000 | reported ([axklib](https://tphzz.github.io/axklib/axklib/sample-formats.html)) |
| G2 | A4000/A5000 | 224: the A3000's 188 plus 36, some earlier fields widened or no longer used | A4000, A5000 | reported ([axklib](https://tphzz.github.io/axklib/axklib/sample-formats.html)) |

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Filesystem | FAT12, MS-DOS layout; 1.44 MB: 512-byte sectors, 1 per cluster, 224 root entries, media byte `0xF0` | reported ([axklib](https://tphzz.github.io/axklib/axklib/floppy.html)) |
| F2 | File names | 8.3 names whose extension is a running number (`SMP_2555.004`); the real name and type are inside the file | reported ([axklib](https://tphzz.github.io/axklib/axklib/floppy.html), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| F3 | `YAMAHA.SYM` | the catalogue: 9,766 bytes, 257 records of 38 bytes: the volume name, one record per file slot with its long path (`\SMPL\…`, `\PROG\001`), and the folders | reported ([axklib](https://tphzz.github.io/axklib/axklib/floppy.html)) |
| F4 | Marker files | empty `A3000_SY.0nn` files; on a set of floppies, `A3000F.SYM` on each but the last and `A3000E.SYM` on the last | reported ([axklib](https://tphzz.github.io/axklib/axklib/floppy.html)) |
| F5 | Multi-floppy | only wave data may run across disks; each disk has its own catalogue | reported ([axklib](https://tphzz.github.io/axklib/axklib/floppy.html)) |

The A4000 loads A3000 floppies; at power-on it loads one in the drive by itself (reported: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).

### OS update file

The A4000/A5000 `.pgm` files of the 1.50 update, as read here (code). Big-endian.

| ID | Offset | Holds | Tag |
|---|---|---|---|
| O1 | `0x00` | 16 bytes of ASCII naming the product and CPU | code |
| O2 | `0x10` | the version, `V1.50` | code |
| O3 | `0x30` | the tag `AOSF`, then the file's CPU type at `0x34`: `01` master, `02` second CPU (the loader also takes `00`, a boot or monitor file) | code |
| O7 | `0x2C` | a word, `0x23000000` in both files; its role is not known | code |
| O4 | `0x78`, `0x7C` | load address (`0x040000`) and end address; the decoded size is end minus load | code |
| O5 | `0x80` | a dictionary of 256 two-byte words | code |
| O6 | `0x280` on | compressed blocks: a 16-bit length, then control bytes whose bits each pick a dictionary word or two literal bytes, so every token makes two bytes | code |

The [A-Series emulator](https://github.com/finny76/A5005-FB) decodes the same format.

### MIDI update file

The 1.07 update's `main.mid` (master) and `sub.mid` (A5000 second CPU): Standard MIDI Files, format 0, sent into MIDI IN-A
in the update mode ([K2](https://wiki.jamtronix.com/a5000/boot-and-firmware/index.md#K2)). Each holds Yamaha SysEx only: the OS as about 32,770 packets
`F0 43 00 58 00 …` of about 69 bytes of 7-bit data, framed by the control messages `F0 43 10 58 08` to `0F`
([U5](https://wiki.jamtronix.com/a5000/midi-undocumented/index.md#U5)) (code).

### Hard disk: SFS

Yamaha's own filesystem; all numbers big-endian (reported: [axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)).

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Disk header | sector 0, copy in sector 2: `YAMAHA_dev3`; sector size at `0x09C`, total sectors at `0x0A0`, 8 partition entries (start, length) from `0x0A8` | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H2 | Partition header | `YAMAHA_dev3`, name at `0x040` (16 bytes), sectors a cluster at `0x080`, cluster count at `0x090`, two bitmap locations, the index start and span; a copy one cluster on | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H3 | Cluster | usually 1,024 bytes; 4,096 also seen | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H4 | Bitmap | one bit a cluster, highest bit first; two copies that must agree | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H5 | Index | 72-byte records: extent count, clusters, size, up to four extents (cluster, count, bytes) or a pointer to a list, times, a type word (`dir`, `lnk`, file) and a link count | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H6 | Directories | 32-byte entries: entry size, name length, index number, name; deleted entries keep a marked number | reported ([axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html)) |
| H7 | Reserved records | 0 `sfserram`, 1 the root, 2 `sfserrlog`. A disk holding folders whose `sfserrlog` flag is still 0 hangs an A4000 when it lists the disk | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |

The A4000 loads and imports from FAT hard disks and CD-ROMs but saves only to SFS (reported: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).

### CD-ROM

ISO 9660, with volumes as folders (reported: [axklib](https://tphzz.github.io/axklib/axklib/cdrom.html), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).

### Imports

| ID | Format | Models | Tag |
|---|---|---|---|
| X1 | WAV, AIFF (8.3 names) | all | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| X2 | Akai S1000/S3000 | all | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| X3 | E-mu (EIII, EIIIx) | all | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| X4 | Roland S-700 series | A3000 Version 2, A4000/A5000 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| X5 | Yamaha [TX16W](https://wiki.jamtronix.com/tx16w/file-formats/index.md#wave-files), A7000, some synth waves | A3000; A4000/A5000 some Yamaha synth data | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
