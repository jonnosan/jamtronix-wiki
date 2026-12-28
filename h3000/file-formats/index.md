# Eventide H3000 family: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 8 KB NVRAM (U55) with a built-in battery | user programs, the program change map, MIDI and system settings | the panel; preset, edit and map dumps | documented |
| M2 | effect EPROMs | factory programs and algorithms | read only | documented |

There is no filesystem and no removable medium. User data leaves the unit only as SysEx dumps.

## Formats

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Dumps | three kinds: all user programs, the current edit, the program change map ([midi-documented.md](https://wiki.jamtronix.com/h3000/midi-documented/index.md#dumps)) | documented |
| F2 | Program dump | depends on the algorithm; after an 18-byte start the data reads as ASCII-coded hex; the parameter offsets are tabulated by owners, with gaps | reported ([Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/)) |
| F3 | Memory use | Info (on the PROGRAM menu) shows how much memory a program takes and how much is left | documented |
| F4 | NVRAM layout | not decoded; the emulator [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) saves the unit's whole memory with a project | reported |

Not decoded further.
