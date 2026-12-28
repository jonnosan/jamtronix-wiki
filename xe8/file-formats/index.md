# Akai XE8: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery-backed RAM | 32 programs of 16 sounds: sample, key range, pitch, sweep, level, envelope and output settings per sound; MIDI channel; memory protect | panel; SysEx out | documented |
| M2 | the lithium battery | keeps M1; lasts about 3 years; changing it loses the memory | service only | documented |
| M3 | internal ROM | 16 factory sounds (4 kicks, 3 hi-hats, 3 snares, 2 toms, crash, ride, clap, one percussion) | read only | documented |
| M4 | card slots EXT1, EXT2 | Akai ROM sound cards, up to 16 sounds each | read only | documented |

## Formats

Not decoded: Akai published no layout for the program dump, and none was captured. The manual's program chart, a
paper copy of every parameter, gives the fields a dump must carry (M1).
