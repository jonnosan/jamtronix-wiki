# SP-12: file and filesystem formats

What user data the SP-12 stores and how. The program is in [boot-and-firmware.md](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed static RAM | segments, songs, mixes, settings; user sounds | the panel; kept at power-off by a lithium cell | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)) |
| M2 | Sound ROMs | the 24 factory sounds | read by the microcontroller only | documented |
| M3 | Cassette | sequences and user sounds | CASSETTE/DISK 1, then the operation | documented ([owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)) |
| M4 | Commodore 1541 floppy | the same, stored as a Commodore 64 would store files; a full Turbo's sounds may need two disks | CASSETTE/DISK 2, then the operation | documented |
| M5 | JL Cooper MIDIdisk | the same, over MIDI, with software 2.4 | not described | reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)) |

## Formats

### Cassette and disk operations

The Cassette/Disk module: 1 for cassette or 2 for disk, then (documented: [owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)):

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Key | Operation |
|---|---|---|
| D0 | 0 | format (disk only) |
| D1 | 1 | save sequences |
| D2 | 2 | save sounds |
| D3 | 3 | load sequences |
| D4 | 4 | load one segment (cassette; the manual prints another number for disk) |
| D5 | 5 | load sounds |
| D6 | 6 | load one sound |
| D7 | 7 | verify sequences |
| D8 | 8 | verify sounds |
| D9 | 9 | catalog |

### Disk and tape data

Not decoded. Tape data runs at 2400 baud with an encoding of E-mu's own, through the SMPTE circuit (documented:
[service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)).
The SP-1200's power-on importer reads these tapes and MIDIdisk data (documented: [SP-1200 owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)).
The [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/) stores sound and sequence files on a Mac (reported).

### Sound ROMs

| ID | Item | Value | Tag |
|---|---|---|---|
| R1 | Chips | four MS ROMs hold the high 8 bits of the samples, two LS ROMs the low 4 bits, two samples to a byte: LS12 serves MS1 and MS2, LS34 serves MS3 and MS4 | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)); reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| R2 | Contents | MS1: electronic snare, rim, cowbell, tom. MS2: bass, electronic tom, hi-hat, claps. MS3: ride, snare. MS4: crash | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| R3 | Samples | unsigned 12-bit, mono | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| R4 | Sound settings | 19 bytes a sound: pitch, decay, start, length, loop, name, output channel | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| R5 | Replacement | a sound can be replaced only by one of the same length at the same place, and transposed sets (the toms) as a group; changing only the MS ROMs leaves 8-bit quality | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |

Where the 19-byte settings live (ROM or the program) is not stated (open).
