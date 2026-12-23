# Korg electribe 2: hardware

All chip facts here are other people's; we have not opened a unit or read an image.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Texas Instruments AM1802 (ARM926EJ-S) | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H2 | DSP | Analog Devices Blackfin ADSP-BF523 | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H3 | Voices, parts | 24 voices, 16 parts, 250 patterns | documented |
| H4 | Storage | SD/SDHC card for patterns, audio export and updates | documented |
| H5 | Audio | stereo out (two 1/4" jacks, mono on L alone), headphones, an audio input | documented |
| H6 | Sync | SYNC IN / OUT (3.5 mm, 5 V pulses, 1 or 2 steps per pulse) | documented |
| H7 | Power | 9 V DC or six AA cells | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | TI AM1802 | main CPU | DDR at `0xC0000000` | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| P2 | ADSP-BF523 | DSP | — | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |

## Memory map

No map of our own. The open replacement firmware [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)
and the [Hacktribe wiki](https://github.com/bangcorrupt/hacktribe/wiki) carry the board support and memory layout;
JTAG recovery loads code into DDR at `0xC0000000` (reported).

## Sources

No schematic or service manual is public that we found. The facts are from the projects linked above
([sources.md](https://wiki.jamtronix.com/electribe-2/sources/index.md)).
