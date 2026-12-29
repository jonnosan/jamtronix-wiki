# Fairlight Voicetracker VT-5: file and filesystem formats

The unit has no disk or card known. It keeps a few presets; where, and whether they can leave the unit over MIDI or
the serial port, is not known. Nothing here is decoded.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Not known (battery-backed RAM is likely) | four presets on the Range function, each a sensitivity and a dynamic response, not a sound; six harmony set-ups | the panel | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845), [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)); the medium inferred |
| M2 | RAM | up to 48 s of tracked pitch, to scroll back on the monitor; lost at power-off (inferred) | the Display function | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| M3 | Two PROMs | the program | read only | reported (the [collection](https://archive.org/details/vintage-synth-firmware-collection)'s file list) |

## Formats

Not decoded. Whether presets or the MIDI and RS-232 settings can be dumped, and in what form, is an open question
([midi-undocumented.md](https://wiki.jamtronix.com/vt-5/midi-undocumented/index.md#open-questions)).
