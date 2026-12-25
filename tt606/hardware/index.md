# TT-606: hardware

**Not studied.** No firmware image was read and the unit has not been opened, so there is no CPU, chip list or
memory map here yet.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | jack (size not stated) | mono (balance not stated) | main mix |
| IO2 | PHONES | out | jack (size not stated) | stereo (unbalanced/balanced not stated) | amplified |
| IO3 | Instrument outputs | out | 3.5 mm TS | mono unbalanced, each | one per voice or submix (number not stated); a plug removes it from the mix |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO5 | MIDI OUT/THRU | out, thru | 5-pin DIN | MIDI | rear switch picks out or thru |
| IO6 | Power (9 V DC) | in | DC barrel (9 V) | power | centre negative, 300 mA or more |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voices | analogue 606-style: BD, SD, LT, HT, CY, OH, CH, RS, CP | documented |
| H2 | Outputs | a mono main output; an amplified stereo headphone jack; 3.5 mm per-voice (or submix) outputs, each removing its voice from the main mix when plugged | documented |
| H3 | Memory | 64 patterns (4 pages × 16), 1–64 steps each with a fill; 9 tracks of up to 240 bars; kits | documented |
| H4 | MIDI | DIN IN; DIN OUT/THRU (rear switch) | documented |

## Chips

Not identified.

## Memory map

Not determined.

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | Cyclone Analogic, TT-606 / TT-78 manual | H1–H4 |

Details in [sources.md](https://wiki.jamtronix.com/tt606/sources/index.md).
