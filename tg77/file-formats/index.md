# Yamaha TG77: file and filesystem formats

What user data the TG77 stores and how. The bulk dumps are listed in [midi-documented.md](https://wiki.jamtronix.com/tg77/midi-documented/index.md#bulk-dumps).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM | 64 internal voices, 16 multis, pan tables, micro tunings, system setup | the panel, bulk dumps | documented |
| M2 | MCD64 RAM card, in DATA | 64 voices and the other internal data | Utility, Card: save, load, format | documented |
| M3 | Voice ROM cards, in DATA | voices, read only; SY77 cards are accepted | voice select | documented |
| M4 | Waveform cards, in WAVEFORM | extra AWM2 waves | element wave select | documented |

## Formats

### Voice and multi records

Laid out in Yamaha's MIDI data format, table by table (documented); the editors
[nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77) and [chriswareham/sy77](https://github.com/chriswareham/sy77)
decode them (reported). A card very probably holds the same records (inferred). Not decoded here.

### Waveform cards

Not decoded.
