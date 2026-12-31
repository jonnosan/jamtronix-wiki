# Roland Juno-106: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Nothing undocumented. The CPU board's program (v5) takes only `F0 41`, then function type `30`, `31` or `32`, then
its channel; anything else is dropped, so there is no dump request and no reply to an Identity Request (code). Two
reported behaviours of the documented messages (a double patch message on patch change, and All Notes Off in place
of the last note-off) are under
[where the unit differs](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#where-the-unit-differs-from-the-documents). The service notes add one
thing the owner's manual leaves out, the test mode at power-on ([K1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#K1)); it is a panel mode,
not a MIDI message.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | the parser takes only the documented header and function types | code |

## How it was found

From the CPU board's program v5 ([sources.md](https://wiki.jamtronix.com/juno-106/sources/index.md#firmware-builds-read)), a µPD7810 image. The SysEx parser
starts at `0x0679`: it compares the byte after `F0` with `41` (`0x067D`), then the function type with `30`
(`0x0687`), `31` (`0x068F`) and `32` (`0x0692`), and the channel byte with the unit's own; any other byte sends it
back to waiting for `F0`.

## Open questions

| ID | Question |
|---|---|
| Q2 | Whether a `32` message for a number above `11` (17) does anything |
| Q3 | Whether the test program can be started over MIDI: the master sends the slave a command that runs the test program over their serial link (documented: service notes), and the link shares the MIDI OUT port |
| Q5 | Whether MIDI received changes the display beyond the edit dots, so that a script could read back state |
