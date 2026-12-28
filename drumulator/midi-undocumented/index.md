# Drumulator: undocumented MIDI

## Summary

The stock Drumulator has no MIDI (documented). Its MIDI came later, as retrofits, and what is known of them is from
owners and makers of replacement boards, not from an E-mu document seen here. The most useful report: **with the final
P3.00 software, MIDI notes are played through the same "External Computer Control" mode that E-mu documented for
RS-232** ([midi-documented.md](https://wiki.jamtronix.com/drumulator/midi-documented/index.md#serial-control-bytes)), entered the same way, and the MIDI channel is stored in the same place as the
external clock divider (reported: [HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MIDI note on, in (E-mu retrofit) | plays a sound; MIDI In only, no MIDI Out; notes only | reported ([HKA Design](https://hkadesign.org.uk/d8km.html); [Electronic Music Wiki](https://electronicmusic.fandom.com/wiki/Drumulator)) |
| U2 | MIDI note on, in (P3.00) | in the mode entered by EXT CLOCK + RUN/STOP, notes on the chosen channel play the sounds, velocity setting the level; panel and sequencer stop until ENTER | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U3 | MIDI channel (P3.00) | set while holding EXT CLOCK with < and >; the same number divides the external clock, so channel 4 also means divide by 4 | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U4 | MIDI clock, Start, Stop (D8KM board only) | the [D8KM](https://hkadesign.org.uk/d8km.html)'s own microcontroller turns MIDI clock into the external clock, with EXTERNAL CLOCK on and the divider at 1; Start and Stop start and stop the sequencer | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| U5 | note map | the D8KM manual prints a note map for the stock kit in the 35–60 range | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |

How a 31,250-baud MIDI stream reaches a mode E-mu specified for 9,600-baud RS-232 is not described; the
retrofit must add hardware or the P3.00 software must time bits differently (inferred).

## How it was found

From E-mu's service manual and [HKA Design's page](https://hkadesign.org.uk/d8km.html) and [manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf) for its replacement board. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | What E-mu's retrofit kit contained (an EPROM, an interface board, or both) and its own note map |
| Q2 | Whether P3.00 still accepts 9,600-baud RS-232 bytes |
| Q3 | Whether P3.00 changed anything else; what P2.00 to P3.00 added |
