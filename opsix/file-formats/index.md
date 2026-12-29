# Korg opsix: file and filesystem formats

What the opsix stores for the user, read from Korg's OS 3.1.2 update file and the code in it; **nothing here has
been tried on a unit**. The OS image format and the update path are in
[boot-and-firmware.md](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md); the network API that moves files and sounds over USB is in
[midi-undocumented.md](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md). Below is the stored data itself.

## Storage

All rows: code (the OS update), unless a row says otherwise.

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| M1 | eMMC partition `mmcblk0p3`, mounted at `/Korg` | the synth program and its data, the waveforms, user sounds, the Updater staging area | the OS; the network API's file and sound-library calls (midi-undocumented.md) |
| M2 | eMMC (other partitions) | the Linux base system (kernel, root) | not in the OS update; only the USB Boot Utility image (boot-and-firmware.md, U3) |

The opsix runs Linux, so sounds are ordinary files in the filesystem rather than records in a fixed memory map.
Their container format is below.

## Formats

| ID | File | Layout | Tag |
|---|---|---|---|
| C1 | `.op6All`, `.op6lib`, `.op6favs` | ASCII `Korg`, a little-endian u32 header length, a protobuf header naming the extension, a u32 body length equal to the rest of the file, then a protobuf body | code (the length checks in all three files read) |
| C2 | the factory sound set | a `SoundListBundle`: product code `x18101`, a sound list, and 500 items of `ObjectInfo` (name, category, author, dates, product version) plus a full `Performance` (every parameter). It decodes with the rebuilt schema, apart from the two fields in C5 | code (decoded) |
| C3 | `.op6lib` | a `SoundListBundle`, the same type as `.op6All`: product type, a sound list and repeated items of `ObjectInfo` plus a performance or a program (opsix programs are stored as `Performance`) | code (sample files decoded, 29 Dec 2026) |
| C4 | `.op6favs` | a `SoundList`: name, a system flag, a note and repeated items | code (sample files decoded, 29 Dec 2026) |
| C5 | Fields the schema lacks | two fields are in stored programs but not in the 3.1.2 program's own schema, so they decode as unknown: the arpeggiator's tag 5 and the sequencer's tag 8, each a one-field sub-message at its default (`12 00`) | code |

The `.op6All` body is the whole sound set.
