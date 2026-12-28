# TC-Helicon VoicePrism Plus: file and filesystem formats

What user data the VoicePrism Plus stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md); the dumps over MIDI are in [midi-documented.md](https://wiki.jamtronix.com/voiceprism-plus/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Program flash (shared with the program) | user presets and preferences, as the flash erase removes them; very probably the songs (step sequences) too | the panel; SysEx dumps | documented (presets and preferences); inferred (songs) |
| M2 | EEPROM | not stated; checked by the self test | — | documented (the part) |
| M3 | SysEx | one or all presets, one or all songs | Utility, MIDI DUMP | documented |

The unit has 128 factory presets (documented); a preset holds the harmony mode and settings, voices, dynamics, EQ,
the two effects and its mix. A song is an ordered list of steps, each a preset with its key, scale or chord, stepped by
footswitch or CC 17/18 (documented). No disk, card or USB storage.

## Formats

Not decoded. The dump layout is not published, and no dump was examined. The host OS's strings show the preset and song
dumps grouped and packed, and songs held internally in the shape of a standard MIDI file (MThd, MTrk)
([X8](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#X8); code, strings; the packing inferred).
