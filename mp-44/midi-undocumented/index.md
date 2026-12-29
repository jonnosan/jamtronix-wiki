# MIDItemp MP-44: undocumented MIDI

## Summary

None in 1.09: the code passes SysEx on and records it as data, and answers none; the unit has no SysEx command of its own.
No maker's document was found to compare against, and no unit was tried.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none | the MIDI engine buffers SysEx as data (`0xEB0C`) and has no handler for a message of its own | code |

## How it was found

Searches of reviews, forums, MAME and code hosts on 29 Dec 2026 found no description of any message the unit takes
beyond those the [Music Technology review](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463) names.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a later version (4.41, a different line) has a SysEx of its own; 1.09 has none (code) |
| Q2 | How matrix programs are called over MIDI, and on which channel and port |
| Q3 | What a Job call is: program change on which channel, or another message |
| Q4 | Whether the function-file loader (.MPF) can be reached over MIDI |
