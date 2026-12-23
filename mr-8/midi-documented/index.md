# Fostex MR-8: documented MIDI implementation

What the maker documents, restated in our own words. Rows say where the unit was found to differ.

## Sources

Fostex never published a MIDI implementation chart for the MR-8. The only statement about MIDI is in the retail
specification and feature pages (details in [sources.md](https://wiki.jamtronix.com/mr-8/sources/index.md)): the MR-8 has one MIDI OUT (5-pin DIN) and can
act as a sync master.

## Conventions

Standard MIDI at 31.25 kbaud, **transmit only**: one MIDI OUT jack, no MIDI IN. The MR-8 is always the master of a
MIDI sync; it never follows an external clock or timecode.

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Sync out | The maker says the MR-8 can be a sync master, sending "MTC / MIDI clock" to a sequencer | [Sound On Sound review](https://www.soundonsound.com/reviews/fostex-mr8), Fostex feature pages | reported |

## Where the unit differs from the documents

| ID | Difference | Tag |
|---|---|---|
| X1 | The "MTC / MIDI clock" wording is accurate: `Midi Sync Out = On` sends 24-PPQN **MIDI clock** (with transport and Song Position Pointer), and `= MTC` sends **MTC** (quarter-frame and Full Message). The document doesn't spell out that the On mode also sends transport and SPP, that the MTC mode also sends an MTC Full Message and MMC, or the message details — all in [undocumented MIDI](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md) | code |
| X2 | There is **no MIDI IN**. The MR-8 receives nothing over MIDI, so none of the usual remote controls (program change, notes, clock) reach it | code |
| X3 | The sync is richer than "MTC": the MR-8 also transmits MIDI Machine Control and an MTC Full Message as [Universal Real-Time SysEx](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md), which the spec does not mention | code |
