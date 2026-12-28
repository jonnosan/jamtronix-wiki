# Alesis QSR: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the QSR describes.

## Summary

None found by reading firmware; none was read. [peatlabs/project-q](https://github.com/peatlabs/project-q) reports a
little-known way to copy the sample ROMs out of a QS .1 keyboard or a QSR through a spare card, without opening the
unit, and has published a listen-only [QS MIDI test](https://peatlabs.dev/qs-midi-test/) to learn more models'
replies; how the ROM copy works is not yet published.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | not published | a sample-ROM read through a card, an hour or so per chip | reported ([peatlabs/project-q](https://github.com/peatlabs/project-q)) |

## How it was found

From the projects' own notes. Nothing here was read or tried by us.

## Open questions

| ID | Question |
|---|---|
| Q1 | How the sample-ROM read (U1) works, and whether it uses documented messages |
| Q2 | Whether the QSR's parser accepts opcodes beyond `15` |
| Q3 | Which SysEx the QSR's own 1.x firmware lacks that the 2.00 keyboards have (the new mix format, `0E`) |
