# Drumulator: file and filesystem formats

What user data the Drumulator stores and how.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM: two 6116 (4 KB), lithium cell | segments, songs, mixes | the panel | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| M2 | Cassette | all songs and segments; one segment can be loaded alone | CASSETTE, then SAVE or LOAD | documented |
| M3 | Emulator disk | the cassette output can be stored on an Emulator disk | not stated | documented (specification) |
| M4 | Sound ROMs | the sounds | the controller only | documented |

## Formats

### Cassette

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Coding | made and read entirely in software; the input is a comparator, and the program times the edges with the CTC | documented |
| T2 | Time | about 15 s to save or load (E-mu's specification); a review gives about 30 s | documented; reported ([Electronics & Music Maker, June 1983](https://www.muzines.co.uk/articles/e-mu-drumulator/6047)) |
| T3 | Check | SAVE held with LOAD compares the tape with memory: GOOd or bAd | documented |
| T4 | One segment | LOAD held with a segment number loads only that segment | documented |
| T5 | Sound on the tape | a test tone like an insistent buzz | documented |

The bit timing and the record layout are not given in the service manual and were not decoded here; [drumucass](https://sourceforge.net/projects/drumucass/) is a set of tools for the format (reported).

### Memory

Not decoded. Each segment holds its time signature, length, notes and levels; songs hold up to 99 steps, each a segment,
a repeat mark, a tempo change or a trigger setting (documented).

### Sound ROMs

Raw companded 8-bit samples at addresses fixed in the program (inferred from the debug PROM's use of socket 1E and
from [HKA Design](https://hkadesign.org.uk/d8km.html)'s note that each kit needs its own program).
