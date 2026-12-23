# Behringer FBQ2496: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | internal memory, not identified | the mono or stereo mode (stored at power-off), and presumably the filter settings, counts and MIDI settings | the panel; no dump is documented | documented (the mode); inferred (the rest) |

There are no presets or programs to store or recall, no removable medium, and no documented dump [documented].
Nothing has been decoded: no firmware was read and no unit examined.

## Formats

Not decoded.
