# E-mu Morpheus and UltraProteus: file and filesystem formats

What user data the units store and how. Dumps travel as SysEx ([midi-documented.md](https://wiki.jamtronix.com/morpheus/midi-documented/index.md)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | presets 0–127, hyperpresets 0–127, midimaps 0–15, master settings | panel; SysEx | reported ([emorphed](https://github.com/lentferj/emorphed)) |
| M2 | Sample and preset ROM | presets 128–255 (read only) and the samples | panel | reported |
| M3 | Memory card | presets 256–383, hyperpresets 128–255, midimaps 16–31 | the front slot | reported ([emorphed](https://github.com/lentferj/emorphed)) |

## Formats

Not decoded. A preset index is what SysEx addresses; a program map decides which program change reaches it (reported:
[emorphed](https://github.com/lentferj/emorphed)). The card's layout is not described in any source read.
