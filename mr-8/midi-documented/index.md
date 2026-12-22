# Fostex MR-8: documented MIDI implementation

What the maker documents, restated in our own words. Rows say where the unit was found to differ.

## Sources

Fostex never published a MIDI implementation chart for the MR-8. The only statement about MIDI is in the retail
specification and feature pages (details in [sources.md](sources.md)): the MR-8 has one MIDI OUT (5-pin DIN) and can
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
| X1 | Despite the "MIDI clock" wording, the firmware sends **no MIDI clock (`0xF8`)** at all. It syncs a slave by MTC, transport (Start/Continue/Stop) and Song Position Pointer. What it actually transmits, with the firmware addresses, is in [undocumented MIDI](midi-undocumented.md) | code |
| X2 | There is **no MIDI IN**. The MR-8 receives nothing over MIDI, so none of the usual remote controls (program change, notes, clock) reach it | code |
| X3 | The sync is richer than "MTC": the MR-8 also transmits MIDI Machine Control and an MTC Full Message as [Universal Real-Time SysEx](midi-undocumented.md), which the spec does not mention | code |
