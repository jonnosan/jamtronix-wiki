# Behringer Ultramizer Pro DSP1424P: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | A 1 KB serial EEPROM on the controller's I²C lines | 50 presets, the MIDI settings | the panel; bulk dump; SysEx `4F`; CC 86 | documented; code (the EEPROM) |

## Formats

### Whole-unit dump

| ID | Part | Bytes | Content | Tag |
|---|---|---|---|---|
| D1 | header | 7 | `F0 00 20 32 dd 05 0F` | code |
| D2 | data | 1,176 | 147 blocks of 8 bytes, each 7 bytes packed as a continuous MSB-first bitstream of 7-bit bytes: the EEPROM's 1,024 bytes from address 0, then the ASCII marker `AllOK` | code |
| D3 | end | 1 | `F7` | code |

The order of the presets and settings inside the 1,024 bytes is not decoded. A preset is fully described by controllers 70–85 and 87 ([midi-documented.md](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md#controllers)),
so a set of controllers is a readable backup of one preset (inferred).
