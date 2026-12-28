# Kawai Q-80: file and filesystem formats

What user data the Q-80 stores and how. How SysEx travels is in [midi-documented.md](https://wiki.jamtronix.com/q-80/midi-documented/index.md).
Everything here is from Kawai's [owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html) unless a row says otherwise.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | 10 songs (26,000 notes in all, 15,000 at most in one), each with 32 tracks, a tempo track and 100 motifs; 10 SysEx data files in 64 KB | the panel | documented |
| M2 | 3.5" 2DD floppy | up to 112 song or data files, 150,000 notes, 640 KB | DISK LOAD, SAVE, DELETE, FORMAT ([menu-map.md](https://wiki.jamtronix.com/q-80/menu-map/index.md#states)) | documented |
| M3 | MIDI | SysEx stored in a data file, sent back block by block | DATA DUMP ([menu-map.md](https://wiki.jamtronix.com/q-80/menu-map/index.md#states)) | documented |

## Formats

### Disk

Not decoded. What the manual gives:

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Files | one internal song, or one data file, per disk file; a song must be named before it is saved | documented |
| L2 | Names | the song's name, entered with the dial at SAVE; a file of the same name on the disk is replaced after a second confirmation | documented |
| L3 | Size unit | the load and save pages show a file's size in units of about 60 notes | documented |
| L4 | Disk layout, whether MS-DOS readable | not known. Standard MIDI Files are described for the Q-80EXE only ([Sonic State](https://www.sonicstate.com/synth/kawai_q80exemidi/)) | reported |

### Data files

| ID | Item | Value | Tag |
|---|---|---|---|
| L5 | Organisation | 10 files × 16 tracks; each track holds up to 999 blocks; a block is one SysEx message as received | documented |
| L6 | Limit | 64 KB in all, shared freely between files, tracks and blocks | documented |
| L7 | Byte layout | not decoded | not known |
