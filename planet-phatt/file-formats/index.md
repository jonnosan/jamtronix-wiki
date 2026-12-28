# E-mu Planet Phatt and Carnaval: file and filesystem formats

What user data the modules store and how. The messages are in [midi-documented.md](https://wiki.jamtronix.com/planet-phatt/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | 256 user presets, master settings, program map, user tuning table, user beat settings, 28 Songs | the panel; SysEx | documented (what is kept); battery reported (the Orbit's board) |
| M2 | ROM | 384 presets, 100 beat patterns, the samples | the panel | documented |

## Formats

### Preset (command `01`)

| ID | Part | Content | Tag |
|---|---|---|---|
| P1 | header | `F0 18 0A dd 01`, then the preset number as two bytes | documented |
| P2 | parameters | one 14-bit word per parameter from number 0 upward: 0–11 the name, 12–14 links, 15–22 link key ranges, 23 onward the primary layer (instrument, sound start, tuning, volume, pan, delay, key range…), then the secondary, filters, envelopes, LFOs, modulation | documented |
| P3 | checksum | the sum of the parameter bytes, modulo 128 | documented |
| P4 | instruments | a 13-bit number: the sound set in the top 5 bits, the instrument (1 up, 0 = none) in the low 8; the Planet Phatt's two sets start at 3328 (`0D` × 256, instruments 1–242) and 3584 (`0E` × 256, 243–482) | documented |

The full parameter list is in the [Planet Phatt manual](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf),
chapter 7; not restated. The Orbit's layout, read from its code (132 bytes per preset in RAM), is in
[its file formats](https://wiki.jamtronix.com/orbit-9090/file-formats/index.md).

### Beats and Songs

| ID | Record | Content | Tag |
|---|---|---|---|
| B1 | user beat (`31`) | beat number, tempo 0–240, X-Factor −36 to +36, preset 0–639, as four 14-bit pairs | documented |
| B2 | Song (`33`) | Song 0–27, 80 bytes: events with tempo, X-Factor, repeats and jumps | documented |

### Tables

| ID | Record | Content | Tag |
|---|---|---|---|
| T1 | tuning table | 128 words in 1/64 semitones from key 0 | documented |
| T2 | program map | each MIDI program number's preset | documented |
