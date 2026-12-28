# Korg M1R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the M1R describes.

## Summary

None found. No M1R firmware was read, and no one is reported to have found messages beyond Korg's list. The M1
emulators that run the keyboard's program ([tfraudet/za0](https://github.com/tfraudet/za0),
[Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1)) would be the place to look, by tracing the
SysEx parser in Rev 19 and then the M1R build.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none | — | — |

## How it was found

From the owner's manual, the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp) and
the emulators' notes. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the parser has functions beyond the documented list (a key press, a display read, a memory read) |
| Q2 | Whether an M1 keyboard and an M1R accept each other's every dump, given model `19` on both |
| Q3 | What the ROM number in the identity reply is on the M1R and the M1R EX |
