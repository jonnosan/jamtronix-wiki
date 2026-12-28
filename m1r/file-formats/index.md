# Korg M1R: file and filesystem formats

What user data the M1R stores and how. The dumps are listed in [midi-documented.md](https://wiki.jamtronix.com/m1r/midi-documented/index.md#sysex-functions).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 64 KB | 100 programs, 100 combinations, the sequencer's songs and patterns, global settings; the program/combination split can be 50/50 to give the sequencer more room | the panel, SysEx | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| M2 | MCR-03 RAM card, 32 KB, in PROG/SEQ DATA | programs and combinations, or sequences, or both, by how it is formatted; two cards hold everything | Global 8-1, 9-1, 9-2 | documented; size reported ([tfraudet/za0](https://github.com/tfraudet/za0)) |
| M3 | ROM program cards | factory programs and combinations, read only | PROG/SEQ DATA | documented |
| M4 | PCM cards | extra multisounds and drum sounds, read only | PCM DATA | documented |

Cards for the M1 and the M1R are interchangeable (documented). The program cards are rebranded Bee Cards; the RAM
card holds a CR2016 cell (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)).
Korg lists which PCM cards go with which program cards in its
[M1/PCM card list](https://cdn.korg.com/us/support/download/files/d2bc9ad55e2fec9e5084f522d230cd41.pdf) (documented).

## Formats

### Cards and memory

Not decoded here. A card image is a straight 32 KB copy of the card, which the emulators load as a file (reported:
[tfraudet/za0](https://github.com/tfraudet/za0)). The program and combination parameter layouts are in Korg's SysEx
tables (the dumps in [midi-documented.md](https://wiki.jamtronix.com/m1r/midi-documented/index.md#sysex-functions)); a card very probably stores the same
records (inferred).

### Factory data

Korg publishes the M1's factory programs, combinations and demo songs as an all-data SysEx file
([korg.com](https://www.korg.com/us/support/download/software/1/139/3374/), documented); the emulators reload it after a
reset. That it suits the M1R too is inferred from the shared model byte.
