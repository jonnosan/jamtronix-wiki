# Lexicon JamMan: undocumented MIDI

## Summary

None found. The chart marks SysEx as neither sent nor received, and no firmware was read. Diagnostics items 11
(MIDI loop-back test) and 12 (MIDI troubleshooting tool) test the port but are not MIDI commands (reported:
[Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)).

## Messages

None.

## How it was found

From the user guide and owners' copies of the service manual's diagnostics.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the ROM has any SysEx parser at all (the chart says no) |
| Q2 | What the MIDI troubleshooting tool (diagnostics item 12) shows |
| Q3 | Whether a Stec ROM with SysEx control was ever released |
