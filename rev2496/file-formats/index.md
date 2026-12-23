# Behringer REV2496: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | the 512 KB flash, `0x5C000`–`0x5FFFF` | combinations: ROM 1–100 (factory) and USER 101–200 | SysEx `21` / `61`; the panel's store | documented |
| S2 | the same flash, `0x60000`–`0x67FFF` | engine memories: ROM 1–100 and USER 101–200 | SysEx `20` / `60` | documented |
| S3 | the same flash, `0x68000`–`0x69FFF` | temporary buffers: the edit buffer (both engines and the combination); two units' reads differ only here | SysEx `20` / `60` with memory 0 | documented; code (the difference) |
| S4 | the same flash, `0x6A000`–`0x7FFFF` | hardware configuration | flash blocks only | documented |

There is no removable medium and no battery-backed RAM: everything the user stores is in the program flash
[documented].

## Formats

Not decoded. Behringer documents the dump frames (memory number, a length byte, then the data) but not the records
themselves ([midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md)). A memory stores its algorithm and that algorithm's
parameters, a 12-character name, and nothing else; a combination stores the routing, two memory numbers and each
engine's four quick parameters [documented]. The algorithm of a memory can't be changed: the 14 algorithms are ROM
memories 1–14 [documented].
