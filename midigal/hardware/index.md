# MidiSizer MidiGAL: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | not stated | MIDI, also firmware updates | |
| IO2 | MIDI OUT | out | not stated | MIDI | |
| IO3 | Power | in | DC barrel (9 V), 2.1 mm | power | centre positive |

The maker's text does not state the MIDI connector type. No USB.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Microchip (Atmel) ATmega328P, 20 MHz crystal; a 16 MHz crystal is reported not to work with the published fuse values | documented; reported (16 MHz) |
| H2 | Fuses | low `FF`, high `D4`, extended `FD` | documented |
| H3 | Display and controls | 8×2 character LCD, clickable encoder, one push switch (the MIDIpal has an 8×1 LCD and no switch) | documented |
| H4 | MIDI | one IN (6N137 optocoupler), one OUT; red and green activity LEDs as on the MIDIpal | documented |
| H5 | Storage | the CPU's internal EEPROM, plus an optional external I²C EEPROM (a 24LC128 was used) | documented |
| H6 | Expansion | 4 I/O ports (the MIDIpal has 8) | documented |
| H7 | Programming header | optional 3×2 ISP header for an AVR programmer | documented |
| H8 | Power | 9 V DC, centre positive, 2.1 mm (the MIDIpal allows 5–9 V or a 9 V battery) | documented |
| H9 | USB | none | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ATmega328P | CPU, flash, RAM, EEPROM | — | documented |
| P2 | 24LC128 (optional) | external EEPROM, I²C | not stated | documented |
| P3 | 6N137 | MIDI IN opto | — | documented |

## Memory map

The ATmega328P's own map (32 KB flash including the boot-loader section, 2 KB RAM, 1 KB EEPROM) applies; how
MidiSizer divides the flash between its boot loader and the application is not published (inferred: the
datasheet; not read from an image).

## Sources

The designer's [MidiGAL page](https://midisizer.com/midigal/) and [build page](https://midisizer.com/midigal/building-midigal/),
and the published [schematic](https://midisizer.com/wp-content/uploads/2015/03/midigal_sch.pdf) (details in
[sources.md](https://wiki.jamtronix.com/midigal/sources/index.md)). Gerbers are not published.
