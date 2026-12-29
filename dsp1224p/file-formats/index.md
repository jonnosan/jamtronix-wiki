# Behringer Modulizer Pro DSP1224P: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 1 KB I²C EEPROM, `0x000`–`0x3FF`, the only writable store | 100 presets, the MIDI and global settings | the panel; bulk dump; the store controller; the SysEx dump request | documented (100 presets); code |
| M2 | Program EPROM, 64 KB | the 32 KB program twice, with the preset defaults (about `0x0B00`–`0x0D90`) and the seven DSP programs | a chip programmer | code |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Preset | effect, variation, edit A–D, EQ low and high, mix; not decoded | documented (DSP1200P, the contents) |
| R2 | Bulk dump | the whole 1 KB EEPROM: 146 blocks of 7 bytes packed into 8, ending ASCII `AllOK` ([X4](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X4)); the DSP1000P's has 147; the preset layout not decoded | documented (that it exists); code |

A preset is fully described by the DSP1200P's CCs 50–59 and 61–62 ([midi-documented.md](https://wiki.jamtronix.com/dsp1224p/midi-documented/index.md#controllers)),
so a set of controllers is a readable backup of one preset, if the DSP1224P keeps them (inferred).
