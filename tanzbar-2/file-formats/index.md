# MFB Tanzbär 2: file and filesystem formats

What user data the unit keeps and how it moves. The sample protocol is in
[midi-undocumented.md](https://wiki.jamtronix.com/tanzbar-2/midi-undocumented/index.md#sample-transfer).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory, kept at power-off (type not known) | 99 pattern locations (01–16 MFB's), 16 chains, mutes stored with each pattern, the global settings | the panel | documented |
| M2 | Sample memory | the samples of the eight sample instruments; MFB's own fill part of it | MFB's Sample Transfer tool, or the third-party [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) | documented; the app reported |
| M3 | Pattern dump | the patterns, to a computer | Shift + key 8, over USB or MIDI | documented |

## Formats

### Patterns

A pattern has four bars (A–D) of 16 steps for each track; per step a trigger, accent (four levels), flam, sample
choice and, in Step Mode, its own settings of the track's knobs; per track a length and an LFO track (documented). The
dump's byte layout is not published.

### Sample slots

By the third-party uploader: 208 slots, 16 for each of 13 sample instruments, 16-bit mono at 44.1 kHz; it limits slot
lengths to 0.5, 1 or 2 s by slot number, while the manual allows 8 s a sample (reported:
[linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app); the manual documented). The memory's
total size is not known.
