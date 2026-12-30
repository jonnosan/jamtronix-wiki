# Kurzweil 1000 series: undocumented MIDI

## Summary

Nothing beyond Kurzweil's documented set was found in the 2.1 code. The exclusive the developer information describes
([midi-documented.md](https://wiki.jamtronix.com/k1000/midi-documented/index.md)) is what the code takes: the remote front panel (button presses in, the
display text out) and the binary packet protocol. ObjectMover's front-panel view (reported: [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) is that documented
remote panel (D6, D7). One difference: the 2.1 code's table for the 1000's own messages lists only `01`.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | ObjectMover's front-panel view | shows a module's panel on a computer; it uses the documented remote front panel ([D6](https://wiki.jamtronix.com/k1000/midi-documented/index.md#D6), [D7](https://wiki.jamtronix.com/k1000/midi-documented/index.md#D7)) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)); documented ([Kurzweil 1000 Series Developer Information](https://www.k1000.net/downloads/Manuals/K1Ksysex.pdf)) |

## From the 2.1 code

| ID | Part | What the code does | Tag |
|---|---|---|---|
| C1 | Maker check | the byte after `F0` is looked up at `0x8230`: `07` Kurzweil (`0x8276`), `7E` universal non-real-time (`0x8242`), `7F` universal real-time (read and dropped) | code |
| C2 | Version request | `0x8242` takes `7F` or the unit's device ID, then `06 01`, and the reply builder at `0x86AC` sends the four product ID bytes held at `0x800912` and the versions at `0x800916` | code |
| C3 | Kurzweil exclusive | `0x8276` compares the first byte with the unit's device ID; the next byte, if it equals the first product ID byte at `0x800912` (`64`), leads to the product-message table at `0x83FE`, which lists only `01`; any other byte is looked up in the packet table at `0x829E` (`78`–`7C`, `7E`, `7F`) | code; `64` there inferred from the version reply |
| C4 | Remote panel | after `64 01`, button codes; code `7F` calls `0x86DC`, which sends `F0 07 dev 64 02` and the 32-character copy of the display kept at `0x800944` | code |
| C5 | Packet protocol | a state word is set to `78` when a sync starts and each later message is taken only in the expected state; `7E` (ACK) advances a 7-bit packet number; `7F` (NAK) sends the packet again through `0x8808`; packets are unpacked by `0x8564` into a 128-byte buffer | code |

## How it was found

A reading of the 2.1 image in Ghidra, from the maker table at `0x8230`, checked byte by byte in the image, then
against Kurzweil's developer information. [yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md) reads the GX's
V2.2 and does not cover the MIDI handler. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether 2.1 takes the documented dump request (`64 03`) and channel setup (`64 04`) by another route, or whether a later OS added them |
| Q3 | Whether the Test Supervisor's MIDI loop test can be started over MIDI |
