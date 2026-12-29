# Behringer Feedback Destroyer Pro DSP1124P: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 1 KB I²C EEPROM, kept without a battery | ten presets, the MIDI settings | the panel; bulk dump; CC 18 | documented; code (the chip) |
| M2 | Program EPROM, 32 KB | the 8051 program, its tables and the two DSP programs; very probably the factory presets and the default preset | a chip programmer | code; inferred (the presets) |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Preset | 24 filters (12 per channel), each with mode, frequency, fine tune, bandwidth and gain, plus the coupling; not decoded | documented (the contents) |
| R2 | Default preset `--` | every filter parametric, 1 octave wide, 500 Hz, 0 dB | documented |
| R3 | Bulk dump | the whole memory with all parameters (documented): 145 blocks, 7 bytes packed into 8, after a header whose one checked byte is `03` ([X1](https://wiki.jamtronix.com/dsp1124p/midi-undocumented/index.md#X1)); the layout not decoded | documented; code |

A preset is fully described by CCs 10–17 sent filter by filter ([midi-documented.md](https://wiki.jamtronix.com/dsp1124p/midi-documented/index.md#controllers)),
so a set of controllers is a readable backup of one preset (inferred).
