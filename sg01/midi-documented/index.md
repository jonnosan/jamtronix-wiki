# Akai SG01: documented MIDI implementation

## Sources

The SG01v operator's manual has a System Exclusive chapter and a MIDI implementation chart (its pages 34 and 36,
[manualslib.com](https://www.manualslib.com/manual/997910/Akai-Sg01v.html)), not read for this page. What is here comes
from [Sound On Sound's review](https://www.soundonsound.com/reviews/akai-sg01v) and owners' pages
([polynominal](https://www.polynominal.com/akai-sg01k/)), and is tagged reported. Details in [sources.md](https://wiki.jamtronix.com/sg01/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | SysEx | Akai's own (maker ID `47` inferred); header and model bytes not found | inferred |
| V2 | Modes | Single (one part) and Multi (16 parts) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `Bn 07`, `Bn 0A` | level, pan | owners | reported ([polynominal](https://www.polynominal.com/akai-sg01v/)) |
| D2 | `Bn 10` | Shape: attack and release, or an effect's shape | owners | reported |
| D3 | `Bn 11` | Tone: filter cut-off | owners | reported |
| D4 | `Bn 12` | Special: resonance or effect speed, by patch | owners | reported |
| D5 | `Bn 01` | modulation: the LFO | owners | reported |
| D6 | NRPN, SysEx parameters | envelopes, LFOs, filters, portamento, the 16 reverb types | review | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |
| D7 | SysEx dump | the sounds and settings as a bulk dump, to save and reload | review, owners | reported |
| D8 | Pitch bend | range 2 semitones by default | review | reported |

## Where the unit differs from the documents

Nothing was tried on a unit.
