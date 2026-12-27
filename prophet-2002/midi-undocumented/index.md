# Sequential Prophet 2002: undocumented MIDI

## Summary

No firmware was read for this folder and nobody has published a study of the program. One message beyond the documented set is in use by
an editor; everything else known is in [midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 01 7A bb F7` | sent by [wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) to set a transfer rate (`10` for normal) when its "burst" option is used with a custom fast interface; whether a stock unit acts on it is not stated | reported ([wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)); effect unknown |

## How it was found

Read in the editor's published source (`SRCDIR/midi.cpp`, `SRCDIR/proph2000.cpp`). Its manual describes the burst interface only as custom
hardware, with details on a web site it does not name.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether U1 is in Sequential's firmware or needs the custom interface's own program (on a floppy, see [boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#boot-sequence)) |
| Q2 | What the "extra code" sectors on a floppy add to the program, and whether some disks bring their own MIDI handling |
| Q3 | Whether the unit answers anything to an Identity Request (it predates it) |
| Q4 | A test or calibration mode, which none of the sources mention |
