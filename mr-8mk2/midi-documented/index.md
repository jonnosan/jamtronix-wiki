# Fostex MR-8mkII / MR-8HD: documented MIDI implementation

## Sources

Fostex published no MIDI implementation chart for the MR-8mkII/HD. The device is a sync master over one MIDI OUT,
as the original MR-8 is (details in [sources.md](https://wiki.jamtronix.com/mr-8mk2/sources/index.md)).

## Conventions

Standard MIDI, transmit-oriented: a MIDI OUT for sync. The setup menu offers the same sync options as the original
MR-8 — `Midi Sync Out` (Off / On / MTC), `MTC Frame Rate`, `Bar Offset` — plus `Tempo` / `Tempo Map`.

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Sync out | The unit can master a MIDI sync (MTC / transport), as the original MR-8 does | the sync menu, read from the image | code |

## Where the unit differs from the documents

| ID | Difference | Tag |
|---|---|---|
| X1 | The transmit surface is fully traced and mirrors the original MR-8 — transport, Song Position Pointer, MTC quarter-frame, 24-PPQN MIDI clock, an MTC Full Message and a MIDI Machine Control builder. `Midi Sync Out = On` is a MIDI-clock master; `= MTC` an MTC master. Details and firmware addresses in [undocumented MIDI](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md) | code |
