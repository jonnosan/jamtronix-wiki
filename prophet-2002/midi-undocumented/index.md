# Sequential Prophet 2002: undocumented MIDI

## Summary

One message, found in the code and not tried on a unit: `F0 01 7E` sets every bit of the byte that holds the MIDI options
switches. Everything else the SysEx dispatch accepts is in Sequential's own System Exclusive document or the Sample Dump
Standard, and the dispatch is the same in 3.0, 4.x and 4.3B (code). The baud-rate command `F0 01 7A bb F7` that
[wusel76/Prophet2012](https://github.com/wusel76/Prophet2012) sends for its "burst" mode is in Sequential's document; it and
everything else documented are on [midi-documented.md](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md), with what the code does with each.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 01 7E` | sets the direct-page byte `$5283` (`$527F` on 3.0 and 4.x) to `$FF`, then waits for the next message; that byte's bits are tested before received controllers are acted on and elsewhere in the MIDI code, so it most likely switches all eight MIDI Options transmit and receive settings on ([C4](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#C4)) | code (the write and the tests); inferred (the eight switches) |

## How it was found

The three program images were read with radare2 ([sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md#tools)): the MIDI receive loop at `$F83B`, the SysEx
dispatch at `$FB32` and each branch of it, in 4.3B, then the same dispatch found in 3.0 and 4.x by its byte pattern. The
editors' published source (`SRCDIR/midi.cpp`, `SRCDIR/proph2000.cpp` in
[wusel76/Prophet2012](https://github.com/wusel76/Prophet2012)) and [p2000floppy](https://sourceforge.net/projects/p2000floppy/)
were compared with the operation manual's System Exclusive document (V3.0 firmware, 27 Jan 1986); every message they send
is in it, and none sends `F0 01 7E`.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| P1 | U1 overwrites the panel's MIDI Options settings; set them again on the panel to undo it | inferred |
| P2 | The unit answers no Identity Request ([E6](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#E6)), so a tool has to request a preset (`F0 01 00 40 F7`) to find it | code (no answer); inferred (the work-around) |
| P3 | No message reads the display or presses a switch: the panel is only read by the program ([memory map](https://wiki.jamtronix.com/prophet-2002/hardware/index.md#input-ports)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which bit of the options byte is which of the eight MIDI Options switches |
| Q2 | What the "extra code" sectors on a floppy add to the program, and whether some disks bring their own MIDI handling |
| Q3 | Whether the factory diagnostic disk ([boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md#hidden-modes)) reports over MIDI |
