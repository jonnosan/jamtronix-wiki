# Yamaha SU200: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found, and none looked for in code:** the firmware sits in the CPU's on-chip flash and was not read
([boot-and-firmware.md](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md)). What the hardware rules out:

| ID | Point | Tag |
|---|---|---|
| X1 | The unit has no MIDI OUT socket and no unpopulated one on the main board, so no reply, dump or screen read can come back over MIDI | documented (ports); measured 20 Dec 2026 (board) |
| X2 | SysEx is marked ✕ received. Without the firmware we can't say whether some message is accepted anyway; the chart's other columns don't hint at one | documented; inferred |
| X3 | No firmware update arrives over MIDI (see [boot-and-firmware.md](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#firmware-update)) | inferred |

## Messages

None.

## How it was found

The unit was opened and its chips identified (20 Dec 2026). The firmware read was ruled out: the code is inside
the CPU, readable only with the chip off the board.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does a MIDI Note Off stop a gate-mode pad, or does each note toggle the pad (the chart says Note Off is not recognised)? |
| Q2 | Does velocity change a pad's level? |
| Q3 | With EXT sync: does Start begin on the downbeat, and what does Continue do? |
| Q4 | Is any SysEx accepted despite the chart (a Yamaha identity request, for example)? Without MIDI OUT a reply could only show on the display |
