# Lexicon 300 (M300): file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory, kind not stated | 50 setup registers, 50 effect registers, the MIDI map table, the time code event list, the Control mode settings | the panel; MIDI dumps | documented (the contents) |
| M2 | Program ROMs | the program, the 11 algorithms, 100 setup presets and 100 effect presets | a ROM change | documented (algorithms in ROM); inferred (the presets there too) |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Setup | one or two effects, the configuration, input levels and balances, wet/dry mix, meters, LFO rate and shape, two patches, the soft-knob value and a name; not decoded | documented (the contents) |
| R2 | Effect | an algorithm, its parameter values, four patches and a name; not decoded | documented (the contents) |
| R3 | Event list | up to 50 entries of a time code and a setup or effect, with optional glides | documented (the contents) |
| R4 | Dumps | all registers, current setup, map table, event list; SysEx, not decoded | documented (that they exist) |

Numbering: setup presets 101–150 Single, 201–225 Dual Mono, 301–325 Cascade; effect presets by algorithm in hundreds
(101–115 Random Hall, 201–210 Random Ambience, 301–308 Rich Plate, 401–409 Stereo Adjust, 501–508 Stereo Pitch Shift,
601–616 Dual Delays, 701–720 Split Chamber, 801–810 Mono Pitch Shift, 901–902 Compressor, 001 PONS, 010 Small Stereo
Adjust) (documented). The 300L numbers its 150 setup presets differently (documented).
