# Drumulator: undocumented MIDI

## Summary

The stock Drumulator has no MIDI (documented). Its MIDI came later, as retrofits, and what is known of them is from
owners and makers of replacement boards, not from an E-mu document seen here. The most useful report: **with the final
P3.00 software, MIDI notes are played through the same "External Computer Control" mode that E-mu documented for
RS-232** ([midi-documented.md](https://wiki.jamtronix.com/drumulator/midi-documented/index.md#serial-control-bytes)), entered the same way, and the MIDI channel is stored in the same place as the
external clock divider (reported: [HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)).
The [Lemus emulator's notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md), from running and disassembling OS 3.00, describe the receive: no UART, a CTC
interrupt on each byte's start edge and a timed loop reading the bits (reported). An OS 3.00 image was read here
off line; the read covered the reset and boot, about a fifth of the image, and found no MIDI code there (code).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MIDI note on, in (E-mu retrofit) | plays a sound; MIDI In only, no MIDI Out; notes only | reported ([HKA Design](https://hkadesign.org.uk/d8km.html); [Electronic Music Wiki](https://electronicmusic.fandom.com/wiki/Drumulator)) |
| U2 | MIDI note on, in (P3.00) | in the mode entered by EXT CLOCK + RUN/STOP, notes on the chosen channel play the sounds, velocity setting the level; panel and sequencer stop until ENTER | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U3 | MIDI channel (P3.00) | set while holding EXT CLOCK with < and >; the same number divides the external clock, so channel 4 also means divide by 4 | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U4 | MIDI clock, Start, Stop (D8KM board only) | the [D8KM](https://hkadesign.org.uk/d8km.html)'s own microcontroller turns MIDI clock into the external clock, with EXTERNAL CLOCK on and the divider at 1; Start and Stop start and stop the sequencer | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U5 | note map | the D8KM manual prints a note map for the stock kit in the 35–60 range | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U6 | MIDI receive (OS 3.00) | entered at `0x1749`; the expected status byte is kept complemented at RAM `0x604D`; CTC channel 3 counts one rising edge and interrupts, and three handlers (`0x178C` status, `0x17C1` note, `0x17EE` velocity) each read eight bits from I/O port `0x28` bit 4, 80 clock cycles (32 µs) apart, the first 46 µs after the edge | reported ([Lemus firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| U7 | note map (OS 3.00) | notes 35–60 through a table at `0x18A3`; the level is the velocity shifted right three bits, and velocities under 8 play nothing; note 60 is the metronome click | reported ([Lemus firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |

The P3.00 software times the bits differently: 32 µs a bit is MIDI's 31,250 baud (inferred from U6). Which jack or
board feeds port `0x28` bit 4, and what E-mu's kit held, is not known ([Q1](#Q1)).

## How it was found

From E-mu's service manual and [HKA Design's page](https://hkadesign.org.uk/d8km.html) and [manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf) for its replacement board, and the [Lemus emulator's firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md). An OS 3.00 image was read off line in Ghidra ([boot-and-firmware.md](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#ghidra-quick-start)): the reset, boot and restart routines; the MIDI routines Lemus names were not reached.

## Open questions

| ID | Question |
|---|---|
| Q1 | What E-mu's retrofit kit contained (an EPROM, an interface board, or both) and its own note map |
| Q2 | Whether P3.00 still accepts 9,600-baud RS-232 bytes; U6 and U7 are still to be checked in our own read of the image |
| Q3 | Whether P3.00 changed anything else; what P2.00 to P3.00 added |
