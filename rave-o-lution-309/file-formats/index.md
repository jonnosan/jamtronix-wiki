# Quasimidi Rave-O-Lution 309: file and filesystem formats

The unit has no disk or card. User data lives in battery-backed RAM and leaves only as SysEx dumps, whose format is not
in the only manual found (see [midi-documented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-documented/index.md#dumps)). Nothing here is decoded.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM (CR2025 cell) | user sounds of all sections, percussion sets, user motifs, 100 patterns, 16 songs, system settings | the panel; WRITE pages 1–3 store sound, pattern and song | documented |
| M2 | ROM | 99 preset motifs, preset patterns, the drum samples and waves; the Drums & Percussion expansion adds 38 preset patterns and more samples | read only | documented; reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| M3 | MIDI | the temporary, sound and song dumps | WRITE pages 7–9 | documented |

## Formats

### Dumps

| ID | Dump | What is known | Tag |
|---|---|---|---|
| X1 | Temporary | the current pattern and sound settings | documented |
| X2 | Sounds | the whole sound memory | documented |
| X3 | Songs | the whole song memory | documented |

Header, size, packing and checksum of each are not known; they start `F0 3F` if they follow the forum example in
[midi-undocumented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-undocumented/index.md#messages) (inferred).

### Names

Songs can be named; sounds, patterns and motifs are numbered only (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)).
