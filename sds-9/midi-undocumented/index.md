# Simmons SDS 9: undocumented MIDI

## Summary

None found; no firmware was read, and the byte-level MIDI document was not found either. The dump chapter of the user
guide is the first thing to read; after that, the 16 KB program is small enough to read whole for its SysEx handler.

## Messages

None.

## How it was found

From the user guide's contents and reviews.

## Open questions

| ID | Question |
|---|---|
| Q1 | The kit-dump SysEx: its header, layout and whether a single kit can be requested |
| Q2 | Whether the unit receives a dump while in play mode, or only from MIDI mode |
| Q3 | Whether anything besides notes, programs and the dumps is accepted |
