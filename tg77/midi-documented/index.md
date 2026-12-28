# Yamaha TG77: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing was tried on a unit.

## Sources

Yamaha, TG77 MIDI Data Format, a 19-page supplement to the owner's manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/); Yamaha lists it in its
[manual library](https://usa.yamaha.com/support/manuals/index.html)), and the TG77 owner's manual. Details in
[sources.md](https://wiki.jamtronix.com/tg77/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Bulk frame | `F0 43 0n 7A cc cc` then a ten-character ASCII header, data, a checksum, `F7`; n is the device number less one | documented |
| N2 | Headers | `LM  8101VC` voice, `LM  8101MU` multi, others for pan, micro tuning, system setup and the program-change table; `LM  8104MU` for the additional multi data | documented |
| N3 | Dump request | `F0 43 2n 7A` with the same header | documented |
| N4 | Parameter change | `F0 43 1n 34 gg …  F7`: group byte `00`–`0F` (voice common, elements, operators, multi, effects, system and others), then address and value | documented |
| N5 | Checksum | two's complement of the data sum, low seven bits | documented; reported ([nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77)) |
| N6 | Device number | set in Utility; Bulk Protect there blocks received bulk data | documented |

## Messages

### Bulk dumps

| ID | Dump | Contents | Tag |
|---|---|---|---|
| B1 | Voice | one of nine types by element count: 1, 2 or 4 AFM; 1, 2 or 4 AWM; 1 AFM + 1 AWM; 2 AFM + 2 AWM; a drum set | documented |
| B2 | Multi | one multi, or all, from Utility or on request | documented |
| B3 | Additional multi | the extra multi data, header `8104MU` | documented |
| B4 | Pan | the pan tables | documented |
| B5 | Micro tuning | the user tuning tables | documented |
| B6 | System setup | Utility settings, among them Bulk Protect | documented |
| B7 | Program-change table | the table used in table mode (P4) | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change, off | ignored | 2.1.3 | documented |
| P2 | Program change, normal | selects a voice or multi in the memory in use | 2.1.3 | documented |
| P3 | Program change, direct | as normal for 0–116; 117 and up switch Voice or Multi mode and memory (Preset 1 or 2, Internal, Card) for the next change | 2.1.3 | documented |
| P4 | Program change, table | a 128-entry table picks voice or multi and memory per number | 2.1.3 | documented |
| P5 | Note on, off | per voice-mode channel or multi part; a note range and odd/even filter per part | 2.1 | documented |
| P6 | Control change | modulation, breath, foot, volume, sustain 64, portamento 65, and others by assignment | 2.1 | documented |
| P7 | Pitch bend | MSB only | 2.1.4 | documented |
| P8 | Active sensing | received; sent about every 170 ms | 2.1, 3 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Voices made on an SY77 load into a TG77, but some SY77 settings behave differently on the
rack (documented, owner's manual).
