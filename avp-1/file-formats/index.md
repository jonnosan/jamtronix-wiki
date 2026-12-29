# Antares AVP-1 Vocal Producer: file and filesystem formats

The unit has no disk or card. What it stores leaves it only as SysEx dumps sent from its MIDI Out, whose byte layout
is not documented ([midi-documented.md](https://wiki.jamtronix.com/avp-1/midi-documented/index.md#sysex)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Preset memory, kind not stated | 35 presets and the Setup values | the panel; SysEx dumps out and in | documented |
| M2 | Program memory, not identified | the firmware and, very probably, the 35 factory presets the restore page copies back | a chip programmer | inferred |

## Formats

### Records

| ID | Record | Contents | Tag |
|---|---|---|---|
| R1 | Preset | every module's values and on/off state, one scale (only the scale selected when it was saved), and a name; layout not known | documented (the contents) |
| R2 | Setup | input trim, audio type, detune, sensitivity, MIDI channel and program change, 32 controller assignments, footswitch assignments, SysEx reception, LCD contrast; layout not known | documented (the pages); inferred (that all are in the dump) |
| R3 | Dump | one preset, all presets, Setup only, or all presets and Setup; a received one is checked well enough to report bad data | documented; inferred (some check) |

### Names

A preset name is edited character by character with the cursor keys and the data knob, from letters, digits and
punctuation (documented); its length is not stated, and the stock names run to 13 characters, the ATR-1a's program
name length (inferred).

### Factory presets

| ID | Presets | Kind | Tag |
|---|---|---|---|
| E1 | 1–17 | vocal treatments (male, female, pop, ballad, backing and others) | documented |
| E2 | 18–29 | instruments: drums, bass, guitar, sax, synth, piano | documented |
| E3 | 30–31 | special effects | documented |
| E4 | 32–35 | utility: a live vocal fix and three drum gates | documented |

Auto-Tune is off in every factory preset except where it is the effect; presets with double tracking are set to
stereo and a chromatic scale; mic-modeler presets have the source mic on bypass (documented).
