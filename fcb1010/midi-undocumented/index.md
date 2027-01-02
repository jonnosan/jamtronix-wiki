# Behringer FCB1010: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

Behringer's stock firmware **2.4.1B** takes four SysEx commands in the byte after `0C`, where Behringer's
document has none: the dump itself (`0F`), and three requests the document never names: `4F` makes the unit send
its whole memory as a dump, `40` returns an identity and `45` two status bytes. The byte the document calls the
global channel is fixed at `01`. Nothing received presses a switch or drives the display (code).

## Messages

All `F0 00 20 32 01 0C cc … F7`; the unit checks every header byte (code).

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `0F`, then the 8-byte packets | load a dump: unpacked as the document says ([C2](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md#C2)) into the 2 KB memory image; the unit's own dumps start with the same `0F` | code |
| X2 | `4F` | **dump request**: the unit copies its ten function channels into the image at `0x7E0`–`0x7E9`, then sends the whole image as X1 | code |
| X3 | `40` | identity request: the reply is `F0 00 20 32 01 0C 1B 0D F7` | code |
| X4 | `45` | status request: the reply is `F0 00 20 32 01 0C ss tt F7`, two bytes of the unit's state (not traced) | code |
| X5 | the byte before `0C` | taken and sent as `01` only, not the global channel the document names ([C1](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md#C1)) | code |

## How it was found

From Behringer's 2.4.1B image for a 27C256 ([sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md#firmware-builds-read)), an 8051 program with
no text. MIDI comes in by the serial interrupt at `0x0CD2`. The parser at `0x0680` checks the header byte by
byte, and `0x06E1`–`0x0718` sends each command to its handler: the dump load at `0x12AA`, identity at `0x1236`,
status at `0x1270`, and `0x11B3` for `4F`, which runs straight on into the unit's dump sender at `0x11DD`. No
received byte reaches the panel latches.

## Open questions

| ID | Question |
|---|---|
| Q2 | Whether a dump shorter than 2 KB is taken, and whether it is refused outside the wait-for-dump page ([S11](https://wiki.jamtronix.com/fcb1010/menu-map/index.md#S11)) |
| Q3 | Can the self-test (1+3 at power-on) be entered, or report, over MIDI? It already uses MIDI OUT→IN in its loop test |
| Q5 | Which Behringer firmware versions exist (the manual mentions 1.4 as a threshold), and how they differ |
| Q6 | What the two status bytes of X4 hold; what is stored beyond the documented presets and channels in the 2 KB image |
