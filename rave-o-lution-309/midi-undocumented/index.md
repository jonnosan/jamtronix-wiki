# Quasimidi Rave-O-Lution 309: undocumented MIDI

## Summary

The OS 2.0E code was read, so the SysEx the manual's missing section would have described is known from the program: the
frame, a dump, a dump request, a wave-memory clear and an identity reply. No message reads the display or presses a key.
The one message known before, from a forum answer, fits the dump command ([U1](#U1)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 3F 01 25 44 05 00 07 vv F7` (given in decimal as 240 63 1 37 68 5 0 7, value, 247) | sets the kick section's level to `vv`; sent straight to the unit with no checksum | reported ([Cycling '74 forum](https://cycling74.com/forums/raveolution-309-sysex)); untried |
| U2 | `3F` in U1 | Quasimidi's maker ID; the receiver checks it, then the model `25` | code |
| U3 | `01 25 44 05 00 07` in U1 | the device number, the model `25`, the dump command `44`, and three type bytes naming the memory area; the value follows | code |
| U4 | `F0 3F dd 25 52` + type + length `F7` | dump request: the unit answers with `F0 3F dd 25 44` + the type + the data `F7`, sent from the main loop | code |
| U5 | `F0 3F dd 25 44 77 7F 7F …` | clears the wave memory | code |
| U6 | `F0 7E dd 06 01 F7` | Universal Identity Request: answered with `F0 7E dd 06 02 3F 25`, three expansion bytes and the version text | code |
| U7 | dump data | sent as plain bytes, except wave memory (type `77`), split into two nibbles a byte, high first | code |

## How it was found

U1 is a reply in a [Cycling '74 forum thread](https://cycling74.com/forums/raveolution-309-sysex) about driving the unit from a
Max patch. U2–U7 are from the OS 2.0E code: an 18-state receiver under the serial interrupt. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Every memory area's type bytes, and the layout of the sound and song dumps |
| Q4 | Whether OS 2.0 and 3.00a changed the SysEx, and how the expansions' parameters are reached |
