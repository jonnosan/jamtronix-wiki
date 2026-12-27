# Sequential Prophet 2002: undocumented MIDI

## Summary

None known. No firmware was read for this folder and nobody has published a study of the program. The one message beyond
the dumps that editors use, the baud-rate command `F0 01 7A bb F7` sent by [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)
for its "burst" mode, is in Sequential's own System Exclusive document; it and everything else known are on
[midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

## How it was found

The editors' published source (`SRCDIR/midi.cpp`, `SRCDIR/proph2000.cpp` in [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012))
and [p2000floppy](https://sourceforge.net/projects/p2000floppy/) were compared with the operation manual's System Exclusive
document (V3.0 firmware, 27 Jan 1986); every message they send is in it.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether versions after 3.0 (up to 4.3B, reported) added messages |
| Q2 | What the "extra code" sectors on a floppy add to the program, and whether some disks bring their own MIDI handling |
| Q3 | Whether the unit answers anything to an Identity Request (it predates it) |
| Q4 | Whether the factory diagnostic disk ([boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#hidden-modes)) reports over MIDI |
