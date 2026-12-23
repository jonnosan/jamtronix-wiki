# Elektron Octatrack: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | the working copy of the project's patterns and parts | the panel; cleared by EMPTY RESET | documented |
| M2 | Compact Flash card (FAT16/32, up to 64 GB) | sets: each with an audio pool and projects; projects hold banks, arrangements, sample-slot lists and settings | the panel; USB DISK MODE mounts it on a computer | documented |

No project, pattern or sample transfer over MIDI is documented.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Set | a folder holding an `AUDIO` pool folder and one folder per project | documented |
| F2 | Project | 16 banks × 16 patterns; 4 parts per bank, 16 scenes per part; 8 arrangements; 128 Flex and 128 Static sample slots | documented |
| F3 | Audio | WAV or AIFF, mono or stereo, 16 or 24 bit at 44.1 kHz | documented |
| F4 | Sample attribute file (`.ot`) | beside a sample: trim, loop, slices, tempo and gain; 832 bytes | reported ([slevental/octaslice](https://github.com/slevental/octaslice), [KaiDrange/OctaChainer2](https://github.com/KaiDrange/OctaChainer2)) |
| F5 | Project, bank, arrangement and markers files | layouts decoded by others | reported ([ot-tools](https://gitlab.com/ot-tools/ot-tools), [jhw/octapy](https://github.com/jhw/octapy)) |

Byte layouts are not restated here; the projects in F4 and F5 carry them.
