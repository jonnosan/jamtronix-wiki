# Roland JP-8080: file and filesystem formats

What user data the JP-8080 and JP-8000 store and how. The dumps are in [midi-documented.md](https://wiki.jamtronix.com/jp-8080/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed SRAM, 256 KB | user patches, user performances, motion sets, RPS patterns, system settings | the panel; SysEx | documented; size reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)) |
| M2 | SmartMedia card, S2M-5 (2 MB) or S4M-5 (4 MB), JP-8080 only | performance groups (32 on an S2M-5, 64 on an S4M-5), patches; the unit formats it | the front slot; the INIT/UTIL card pages | documented |

## Formats

### Patch and performance

The patch and performance parameters are the address map's areas ([A3](https://wiki.jamtronix.com/jp-8080/midi-documented/index.md#A3), [A4](https://wiki.jamtronix.com/jp-8080/midi-documented/index.md#A4)); in the program image a patch is `A0` bytes on the JP-8000 and `B0` on the JP-8080, a performance `180` and `1E0` (reported: [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/rom.cpp)).

### Card

The SmartMedia layout is not decoded.
