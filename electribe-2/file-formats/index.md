# Korg electribe 2: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md); the SysEx dumps
are in [midi-documented.md](https://wiki.jamtronix.com/electribe-2/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory | 250 patterns and the global settings | the panel; SysEx dumps | documented |
| M2 | SD/SDHC card (`KORG/electribe/`) | exported patterns, all-pattern files, audio exports, event recordings, the update file | DATA UTILITY | documented |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | Pattern (`.e2pat`; SysEx `40`/`4C`) | 16,384 bytes: 16 parts' sounds and sequences, motion sequences, tempo, length, beat | documented (size, contents) |
| F2 | All patterns (`.e2allpat`) | every pattern plus the globals in one file | documented |
| F3 | Globals (SysEx `51`) | 256 bytes | documented |
| F4 | Event recording (`.e2ev`) | a performance across patterns | documented |
| F5 | Audio export | WAV per part, optionally an Ableton Live set (`.als`, plus a Lite set when more than 8 parts play) | documented |
| F6 | Sampler library and patterns | decoded by others: [g-battaglia/e2s-tools](https://github.com/g-battaglia/e2s-tools), [konsumer/electribe_tools](https://github.com/konsumer/electribe_tools), [untergeekDE/electribe2-docs](https://github.com/untergeekDE/electribe2-docs) | reported |

Byte layouts are not restated here; the projects in F6 carry them.
