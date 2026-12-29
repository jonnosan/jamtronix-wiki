# MIDItemp MP-44: file and filesystem formats

All from the [Music Technology review](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463); nothing is
decoded beyond what it says.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Floppy, 3.5-inch double density, Atari ST or PC format | songs, matrix programs, assignments, Jobs, function files | Load (EXIT/LOAD pressed twice) and Save | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| M2 | Song RAM, 247 KB to 4 MB | the songs loaded; lost at power-off (inferred: only the matrix RAM is said to be battery-backed) | the sequencer | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); inferred |
| M3 | Battery-backed RAM | two banks of 128 matrix programs | matrix mode | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Formats

### Filesystem

Atari ST and PC double-density floppies share the FAT12 layout of a 720 KB disk, so the unit's disks are FAT12 (inferred).
The unit itself could not format a disk on the reviewed version without a function file.

### File types

| ID | Extension | Holds | Tag |
|---|---|---|---|
| X1 | Standard MIDI File (no extension given) | a song; always saved as format 1, a one-track song with an extra empty track; other sequencers' SMFs load without conversion | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X2 | `.M44` | all the matrix programs, in one file | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X3 | `.ASG` | an assignment: which songs go in which slots and to which outputs; several can be merged, and loaded while a song plays; `Assign.asg` can load at power-on | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X4 | `.MPJ` | a Job, a macro of up to six step types: 0 stop, 1 matrix, 2 song, 3 footswitch, 4 start, 5 wait for stop | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X5 | `.MPF` | a function file that adds functions, formatting among them | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

The layouts of X2 to X5 are not published.
