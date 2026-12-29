# Behringer Feedback Destroyer Pro DSP1100P: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Nonvolatile memory, kept without a battery; kind not known | ten presets, the MIDI settings | the panel; bulk dump; CC 18 | documented |
| M2 | Program memory | the program and, very probably, the factory presets | a chip programmer | inferred |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Preset | 24 filters (12 per channel), each with mode, frequency, fine tune, bandwidth and gain, plus the coupling; not decoded | documented (the contents) |
| R2 | Default preset `--` | every filter parametric, 1 octave wide, 500 Hz, 0 dB | documented |
| R3 | Bulk dump | all presets and settings; not decoded | documented (that it exists) |

A preset is fully described by CCs 10–17 sent filter by filter ([midi-documented.md](https://wiki.jamtronix.com/dsp1100p/midi-documented/index.md#controllers)),
so a set of controllers is a readable backup of one preset (inferred).
