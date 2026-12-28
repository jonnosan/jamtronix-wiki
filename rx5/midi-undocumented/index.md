# Yamaha RX5: undocumented MIDI

## Summary

None found. The bulk dump and dump request are documented as functions ([midi-documented.md](https://wiki.jamtronix.com/rx5/midi-documented/index.md)),
but their SysEx header, format bytes and data layout are not in the owner's manual, and no published decoding was
found. No firmware was read.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | bulk dump, `F0 43 …` | all sequence and voice data; the format byte and layout not found | documented (that it exists); layout not found |
| U2 | bulk dump request | sent by job #09 and answered by job #10's unit; its bytes not found | documented (that it exists); bytes not found |

## How it was found

From the owner's manual and a search of owners' tools and forums. The owners' tools found
([gligli/rx5usb](https://github.com/gligli/rx5usb), [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom),
[MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg)) work on the wave cartridge or on the RAM chips
directly, not over MIDI. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The bytes of the dump request and bulk dump; recording job #10's output would show them |
| Q2 | Whether the RX5 answers a request while not in job #10, and whether it can send part of its memory |
| Q3 | Whether the RX5 answers anything to an unknown SysEx |
