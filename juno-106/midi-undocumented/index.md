# Roland Juno-106: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Nothing undocumented is known yet: neither program has been read for this folder. Two reported behaviours of the
documented messages (a double patch message on patch change, and All Notes Off in place of the last note-off) are
under [where the unit differs](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#where-the-unit-differs-from-the-documents). The service notes add
one thing the owner's manual leaves out, the test mode at power-on ([K1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#K1)); it is a panel mode,
not a MIDI message.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | no firmware read | — |

## How it was found

Not yet: this folder restates the owner's manual and service notes. The images that
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)'s juno106 set names (CPU board `v5 a_5.ic2`,
module board `v2 b_2.ic37`, 8 KB each) are where a read would start ([V1](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md#V1)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the master CPU's MIDI parser takes function types other than `30`–`32`, or a dump request, in function III |
| Q2 | Whether a `32` message for a number above `11` (17) does anything |
| Q3 | Whether the test program can be started over MIDI: the master sends the slave a command that runs the test program over their serial link (documented: service notes), and the link shares the MIDI OUT port |
| Q4 | Whether an Identity Request (`F0 7E 7F 06 01 F7`) gets any answer; the unit predates it, so likely not |
| Q5 | Whether MIDI received changes the display beyond the edit dots, so that a script could read back state |
