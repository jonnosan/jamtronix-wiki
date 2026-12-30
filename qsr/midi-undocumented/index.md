# Alesis QSR: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the QSR describes.

## Summary

The QSR's 1.02 code holds one SysEx message that the 1997 [Alesis QS SysEx specification](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/synthzoneftp-dump/QS8/Alesis-QS678R.txt) doesn't list: a complete
template `F0 00 00 0E 0E 17 F7` at `0xE7DE`, opcode `17` where the specification stops at `15`. The code refers to it in
the same way as it refers to the Flash ACK template, so a routine exists that sends it; when that routine runs is not
traced. No message that reads the screen or presses keys was found: remote control is the documented parameter edit
(`10`) and the dumps. Separately, [peatlabs/project-q](https://github.com/peatlabs/project-q) reports a
little-known way to copy the sample ROMs out of a QS .1 keyboard or a QSR through a spare card, without opening the
unit, and has published a listen-only [QS MIDI test](https://peatlabs.dev/qs-midi-test/) to learn more models'
replies; how the ROM copy works is not yet published.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | not published | a sample-ROM read through a card, an hour or so per chip | reported ([peatlabs/project-q](https://github.com/peatlabs/project-q)) |
| U2 | `F0 00 00 0E 0E 17 F7` | not known: a template at `0xE7DE`, referred to at `0xE7D2` by code shaped like the Flash ACK's sender (`0xEB27`); when it is sent is not traced | code; inferred (that it is sent) |

## How it was found

U1 is from the project's own notes. U2 is from our reading of the de-swapped 1.02 image: the four `F0 00 00 0E 0E`
templates and the places in the code that refer to them, compared with the 1997 specification. Nothing was tried on a
unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the sample-ROM read (U1) works, and whether it uses documented messages |
| Q2 | Whether the QSR's parser accepts opcodes beyond `15`, and when the 1.02 code sends `17` (U2) |
| Q3 | Which SysEx the QSR's own 1.x firmware lacks that the 2.00 keyboards have (the new mix format, `0E`) |
