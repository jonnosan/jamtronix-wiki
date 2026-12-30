# Korg M1R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the M1R describes.

## Summary

Nothing beyond Korg's documented set was found in the M1R 1.06 code. Its receive dispatch handles the documented function codes and no others (no key press, display read, memory read or other back door), and no message returns the display or feeds the panel keys (code). Nobody else is reported to have found messages beyond Korg's list. The M1
emulators that run the keyboard's program ([tfraudet/za0](https://github.com/tfraudet/za0),
[Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1)) would be the place to look, by tracing the
SysEx parser in Rev 19 and then the M1R build.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none | — | — |

## How it was found

From the owner's manual, the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp),
the emulators' notes, and a reading of the 1.06 image in Ghidra: the receive buffer (each byte stored as a 16-bit word, the function code at byte offset 8), the dispatch at `E000:D3B3`, `D533` and `D44C` (`12` MODE REQUEST is the short case) and the write path's check for `11` at `E000:D55F` and `D70E`; the transmit header `F0 42 3n 19` built at `E000:060E` with `n` from RAM `0x9854`. The Universal identity reply is as the manual documents it; it was not traced in the code.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any handler reached through the documented codes does more than the manual says (each dump and write handler not decoded one by one) |
| Q2 | Whether an M1 keyboard and an M1R accept each other's every dump, given model `19` on both |
| Q3 | What the ROM number in the identity reply is on the M1R and the M1R EX |
