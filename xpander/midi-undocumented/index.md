# Oberheim Xpander and Matrix-12: undocumented MIDI

Everything the firmware accepts or sends that no Oberheim document for these models describes.

## Summary

None found. The Matrix-12 main 1.1, the Xpander mains 1.2 and 1.0 and voice 1.4 were read: the code builds the documented
header `F0 10 02` and sends the documented page-select echo (`0B`); the receive dispatch goes through a routine address kept in RAM (at `0x0ED0`, called from
`0xC960`), which the parser sets after the system-message split at `0x8087`; no command beyond the specification's `00`–`10`
was found in the code traced, though the branches near `0x8391` sit among data tables and were not all followed, so
that is not proved. Oberheim's own specification already documents a
remote panel and display writes ([midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md#sysex)); the displays cannot be read back.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none known | nothing beyond the specification found in the code so far; the receive commands not yet enumerated | code (so far) |

## How it was found

The images were read off line (Matrix-12 main 1.1 the main target); nothing was sent. [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)
runs both CPUs' programs from the schematics without sound; its author has published no SysEx findings (reported).
An owner on the AH list wanted the ROM images to look for undocumented SysEx for a librarian; no result was posted
in that thread (reported: [AH list, Nov 2018](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9)).

## Open questions

| ID | Question |
|---|---|
| Q1 | What the command numbers the specification skips (`03`, `08`, `09`, `11` and up) do, if anything |
| Q2 | Whether any message returns display contents, an edit buffer value or the software versions: the specification lists none, and the code read so far has none |
| Q6 | Whether any branch of the receive parser near `0x8391` takes a command beyond the specification's `00`–`10` |
| Q3 | What the page numbers missing from the transcribed list (`0A`–`0E`, `1C`, `1E`, `1F` and others) select, the SERVICE page among them |
| Q4 | Whether the service tests can be started over MIDI by selecting their page with X8 ([midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md#X8)) |
| Q5 | Whether the Matrix-6 family's `0D` handling ([Matrix-6R](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md)) is code inherited from the Xpander, and what else came with it |
