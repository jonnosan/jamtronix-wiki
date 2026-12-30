# Drumtraks: undocumented MIDI

## Summary

None found. Sequential documented the Drumtraks' MIDI byte by byte, including its SysEx, and one read of the OS EPROM
([R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1)) finds no other message: the program takes notes, Control Change, Song Select, the dump and its
request, and sends the pattern marker (code, [W1](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W1)). There is no remote panel: no message reads
the display or presses a key (code). What is left are disagreements inside Sequential's own manual and details the
manual doesn't give, listed below; how the code handles the documented messages is in
[midi-documented.md](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#where-the-unit-differs-from-the-documents).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Song Position Pointer, Continue, System Reset | listed on the manual's specification page as MIDI functions; absent from the implementation of 17 December 1983, which lists every message it recognises. Whether any version honours them is not known | documented (both pages of the [operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| U2 | Omni Off, Omni On | the sheet prints their status as `Fn`, not `Bn`; the program's parser has a `Bn` branch ([W4](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W4)), so `Bn` is the likely one | documented (the sheet); code (the branch); which one works inferred |
| U3 | `F0 01 06 …` from anything | a dump request needs no channel or device number, so any device that sends `F0 01 00 F7` fetches the memory, and any `F0 01 06` message replaces it and restarts the unit ([W8](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W8)) | documented; the restart code; the risk inferred |
| U4 | OS 0.4 and 0.5 | 0.4 said to bring omni and poly over 16 channels, pad-out MIDI and MIDI velocity, and 0.5 said to be the last; all of these are in the December 1983 manual | unverified: a seller of copied EPROMs claims it; no Sequential document found |
| U6 | keys 59–84 | the note-to-drum table runs to key 84, past the manual's last key, 58 ([W2](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W2)) | code; what those keys play not known |

## How it was found

By comparing the specification page with the implementation sheet of Sequential's operation manual, and by reading one
image of the OS EPROM in Ghidra ([quick start](https://wiki.jamtronix.com/drumtraks/boot-and-firmware/index.md#ghidra-quick-start)). Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a later EPROM added Song Position, Continue or System Reset |
| Q2 | Which software version the December 1983 implementation describes, and how the unit shows its version |
| Q3 | Whether a dump of a different length is rejected, or written in part |
| Q5 | What keys 59–84 and Control Change numbers other than the mode messages do |
