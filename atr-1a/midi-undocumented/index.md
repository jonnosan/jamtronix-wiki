# Antares ATR-1a Auto-Tune: undocumented MIDI

## Summary

None known. No firmware image is public, so nothing has been read from the code, and no owner's report of an
undocumented message was found. Because the unit has no MIDI Out, anything undocumented would have to be found in the
firmware or by its effect on the audio and the display (inferred).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none known | — | not known |

## How it was found

Nothing was read or sent. The manual's SysEx appendix lists message numbers 0 to 6 only
([midi-documented.md](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#sysex)); the gaps a firmware read would check first are message numbers from 7 up, and
what a record sent with a different length byte does (inferred).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether message numbers above 6 exist: a dump to a MIDI Out that is not fitted, a factory test, or a version query |
| Q2 | Whether the ATR-1's SysEx set is the same as the ATR-1a's, and what its older software lacks besides Make Scale From MIDI |
| Q3 | How controller values map to speed, vibrato rate and vibrato delay |
| Q4 | Whether bass mode, LCD contrast and the owner message can be set by any message |
