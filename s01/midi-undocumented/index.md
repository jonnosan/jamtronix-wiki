# Akai S01: undocumented MIDI

Everything accepted or sent that the documents leave out.

## Summary

Akai documented that the S01 has its own SysEx (model byte `57`) but never published the format. The OS 1.0 code,
read off line, gives its command set: a command byte below `0x0E` after the Akai header, of which seven commands
are live, each a **real-time edit of one of 24 parameters** that the front panel edits too. They are **write-only**:
none sends a reply. The other seven command numbers are refused. Among the commands decoded, none reads the display,
presses a key, or reads, writes or runs arbitrary memory; command 0's end-of-message routine and the Sample Dump
handlers are not decoded. Nothing here was tried on a unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 47 … 57 …` | the S01's own sample and settings dumps (SOI). Layout not known; where the unit takes them in its command set was not found | documented (that it exists); layout not found |
| U2 | `F0 47`, header, command, data, `F7` | after the header a command byte below `0x0E` (held at `0x0096`) picks a handler twice: one per data byte from a table at `0xAAF8`, as the bytes arrive, and one at `F7` from a table at `0xABB0`. An edit takes effect as its bytes arrive, then sets a "changed" flag (bit 6 of `0x0075`) | code |
| U3 | commands 4, 5, 6, 7, 9, 10, 13 | the live ones: each stores a selector and a value into the engine's current-value registers (selector `0x0069`, `0x008d`, a 14-bit value in `0x005b`/`0x005c`, `0x0105`), within its own range: command 4 a block of up to `0x5D` bytes; 5 and 7 a value below 8 at index 5; 6 up to `0x16` bytes; 9 a value below `0xC`; 13 a value below `0x30`; 10's range not read. None replies | code |
| U4 | commands 0, 1, 2, 3, 8, 11, 12 | refused: each per-byte handler goes to a common abort (`0xACD4`). Command 0 alone has an end-of-message routine, a far one at `0x89B2`, not decoded | code |
| U5 | the 24 parameters | the selector indexes a 24-entry table at `0xB30E` (`0x00`–`0x17`; `0x18` up read as `0xFF`, no slot) giving a slot in a parameter record array at `0x010f`; the value is clamped to that parameter's minimum and maximum, held as BCD (`0x0112`, `0x0113`). Selectors 0–7 step through records 23 bytes (`0x17`) apart, which the reset code sets up; selectors 8 to `0x17` are 16 single settings. The control-change handler writes the same value registers, and the panel edits the same table. Which musical parameter each slot is was not found: the operator's manual ([Internet Archive](https://archive.org/details/synthmanual-akai-S01ownersmanual)) gives only the SysEx IDs, with no parameter numbers | code; documented (the manual) |

## How it was found

The two EPROM images of OS 1.0 were read in Ghidra with a MELPS 740 processor module ([Ghidra-Rare's M740](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Mitsubishi-M740)),
starting from the interrupt vectors. The serial receive interrupt leads to the status-class table, its system
entry to the SysEx parser, and that to the two Akai command tables. No third-party work on the S01's MIDI was found
in searches of the usual archives and code hosts.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| N1 | An edit is applied as each data byte arrives, so a message cut short may still have changed a parameter | code (per-byte handlers); inferred (the effect) |
| N2 | A Sample Dump Standard message is ignored unless it carries the unit's device ID or `0x7F` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the SOI dumps and of the dump request (the manual says a request is answered: [D15](https://wiki.jamtronix.com/s01/midi-documented/index.md#bulk-dump)); whether command 0's routine is that request |
| Q2 | Whether the S01 answers a Universal Identity Request: the code matches only the Sample Dump Standard's sub-IDs ([X5](https://wiki.jamtronix.com/s01/midi-documented/index.md#where-the-unit-differs-from-the-documents)) |
| Q3 | Which of the two MIDI inputs a dump goes to, or both |
| Q4 | The bytes of the Akai header between `47` and the command byte, and whether `57` is checked there |
| Q5 | Which of the 24 parameters each selector edits |
