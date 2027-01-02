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

The same dump loads back through the panel's receive page, which does not check the content
([Loading a dump back](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#loading-a-dump-back)).

### The 1,024 bytes

| ID | Address | Content | Tag |
|---|---|---|---|
| E1 | `0x000`–`0x3E7` | the 50 presets, 20 bytes each: preset *n* (0–49) at 20 × *n* | code |
| E2 | `0x3E8`–`0x3FA` | not used by any routine found; zero in the factory table | code |
| E3 | `0x3FB` | MIDI channel, 1–16; 0 = off | code |
| E4 | `0x3FC` | bit 0: Omni on | code |
| E5 | `0x3FD` | low nibble: the controller and program-change modes, as in the [`45` reply](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#F5) | code; meaning inferred |
| E6 | `0x3FE` | bit 7: in/out (1 = in); bits 3–0: the band mutes, as in the [`45` reply](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#F1) | code |
| E7 | `0x3FF` | the current preset, 0–49 | code |

In/out and the band mutes belong to the unit, not to a preset (code).

### A preset

The 20 bytes are one continuous string of 160 bits, highest bit of the first byte first. Each value is stored highest bit
first, in the range of its controller ([midi-documented.md](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md#controllers)).

| ID | Bits | Value | CC | Tag |
|---|---|---|---|---|
| N1 | 0–5, 6–11 | MAX. OUT LEVEL, left then right | 70 | code |
| N2 | 12–18, 19–25 | Ultramizer density, left then right | 73 | code |
| N3 | 26–32, 33–39 | Ultramizer speed, left then right | 74 | code |
| N4 | 40–44, 45–49 | Ultramizer range, left then right | 75 | code |
| N5 | 50–56, 57–63 | Denoiser threshold, left then right | 76 | code |
| N6 | 64–70, 71–77 | Denoiser sensitivity, left then right | 77 | code |
| N7 | 78–84, 85–91 | Exciter process, left then right | 79 | code |
| N8 | 92–98, 99–105 | Exciter tune, left then right | 80 | code |
| N9 | 106–112, 113–119 | Super bass process, left then right | 81 | code |
| N10 | 120–126, 127–133 | Super bass tune, left then right | 82 | code |
| N11 | 134–138, 139–143 | Crossover, left then right | 83 | code |
| N12 | 144–150 | Stereo width (3D surround) | 72 | code |
| N13 | 151 | 1 = channels coupled | 78 | code |
| N14 | 152 | 1 = right channel being edited (when not coupled) | 78 | code |
| N15 | 153, 154 | RMS mode, left then right | 71 | code |
| N16 | 155–159 | not used | — | code |

Two checks on this layout: the firmware's own unpacking (`0x172A`) and packing (`0x15E8`) routines, run one after the
other on random values, give the same values back; and all 50 presets of the factory table decode to values inside
their ranges (code; not compared with a unit's dump).
