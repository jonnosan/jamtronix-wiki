# Korg electribe 2: hardware

All chip facts here are other people's; we have not opened a unit or read an image.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio Out L, R | out | 2 × 1/4" TS | analogue audio, mono each; balanced or not: not stated | L alone gives a mono mix |
| IO2 | Audio In | in | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | |
| IO3 | Headphones | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | |
| IO4 | MIDI IN | in | 3.5 mm TRS | MIDI | supplied cable to 5-pin DIN |
| IO5 | MIDI OUT | out | 3.5 mm TRS | MIDI | supplied cable to 5-pin DIN |
| IO6 | Sync In | in | 3.5 mm TRS | analogue clock pulse (or audio) | |
| IO7 | Sync Out | out | 3.5 mm TRS | analogue clock pulse | 5 V, 15 ms |
| IO8 | USB | in, out | USB micro-B | USB MIDI | does not power the unit (the documents list other power sources only); no USB audio described |
| IO9 | SD card | in, out | SD / SDHC slot | memory card | SDHC up to 32 GB |
| IO10 | DC 9V | in | DC barrel (9 V) | power | centre positive; supplied adaptor |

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
