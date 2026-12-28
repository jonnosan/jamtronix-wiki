# Kurzweil 1000 series: documented MIDI implementation

## Sources

No MIDI implementation chart or SysEx document for the 1000 series was found. What is here comes from a review
([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) and is tagged reported. Details in
[sources.md](https://wiki.jamtronix.com/k1000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Parts | 16-part multitimbral; 20 voices (PX: 24), fewer when a program layers soundfiles | reported |
| V2 | Chaining | up to 12 modules can be linked over MIDI for 288 voices | reported |
| V3 | SysEx | not found. Kurzweil's later instruments use maker ID `07` ([K2000](https://wiki.jamtronix.com/k2000/midi-documented/index.md)) | inferred for this series |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Program change 0–99 | selects a program | review | reported |
| D2 | Program change 101 and up | selects a playlist of 100 programs, then a second program change picks one (program 925 is sent as 109, then 25) | review | reported |
| D3 | MIDI controllers | the version 5 OS adds more MIDI control sources, and keeps MIDI channel assignments through power-off | review | reported |
| D4 | SysEx dumps | used by Kurzweil's ObjectMover librarian and by the third-party editors K-edit and Kurle (named in [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) | review | reported |

## Where the unit differs from the documents

No documents to compare with.
