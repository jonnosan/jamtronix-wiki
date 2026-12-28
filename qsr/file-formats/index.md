# Alesis QSR: file and filesystem formats

What user data the QSR stores and how. The SysEx dumps are in [midi-documented.md](https://wiki.jamtronix.com/qsr/midi-documented/index.md#qs-sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery SRAM, 128 KB | the user bank: 128 programs, 100 mixes, effects, Global settings | the panel, SysEx | documented; size reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| M2 | PCMCIA SRAM card, 256 KB | four banks | Store pages 8, 9; slot A advised | documented |
| M3 | PCMCIA SRAM card, 512 KB (third party) | eight banks | the same | documented |
| M4 | Flash card, 2, 4 or 8 MB | samples, programs, mixes and up to 50 sequences, burnt by Sound Bridge | SysEx `11`, `12` | documented; opcodes reported |
| M5 | QCards | samples with their programs and mixes, read only; the ROM bank shows as bank 1 | either slot | documented |

A program that uses a card's samples must find the same card in the same slot (documented). At most 11 card banks
are reachable across both slots (documented).

## Formats

### Cards

Not decoded here. [peatlabs/project-q](https://github.com/peatlabs/project-q) (QForge) opens, builds and burns QCard
images and promises a write-up of the layout; [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61)
loads card images at `800000` and `C00000` in sound space (reported).

### Sequences on cards

Standard MIDI files compiled by Sound Bridge, 50 per card, played from Mix mode (documented). Not decoded.
