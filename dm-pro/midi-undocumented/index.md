# Alesis DM Pro: undocumented MIDI

## Summary

None found. The receive code takes exactly the documented set: opcodes `04`, `05`, `0D`, `16` and `17`, and anything
above `18`, are thrown away, and note chase is `18`, so the specification's `19` is a slip in its summary (code).

## Messages

None.

## How it was found

From the 2.00 main image, with each 16-bit word's bytes swapped (code). At 0x0BBA9 the receiver compares the bytes
after `F0` with `00 00 0E` and `19`, rejects an opcode above `18`, and jumps through a 25-entry table at 0x0BBD8.
The entries for `04`, `05`, `0D`, `16` and `17` all branch to the same discard routine at 0x113C8. A first ID byte
other than `00` goes to a Universal SysEx handler at 0x0CA71 ([U1](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md#U1)).

## Open questions

| ID | Question |
|---|---|
| Q2 | Whether the trigger processor's program can be reached over MIDI |
| Q3 | Whether a sector request (`13`) on a ROM QCard reads it back, making it a card reader |
