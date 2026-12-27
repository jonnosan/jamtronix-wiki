# Akai X7000 and S700: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. No firmware was read and no unit
tried.

## Summary

No Akai document read here describes these models' SysEx; Akai says only that their sample dump is the S900's
([midi-documented.md](https://wiki.jamtronix.com/x7000/midi-documented/index.md#conventions)). [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) gives a sample dump and an Akai exclusive parameter
message in its [S700/X7000 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md) (reported, below).

## Messages

`cc` is the MIDI channel byte. From [ConvertWithMoss's S700/X7000 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S700_X7000_FORMAT.md), not checked against a unit here:

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 7E 01 slot 00 0C` + period, length, loop start, loop end (3 bytes each, 7 bits, least significant first) + alternating flag | sample dump header, in the style of the MIDI Sample Dump Standard; then 122-byte blocks of 60 12-bit samples with an XOR checksum, each acknowledged with `F0 7E 7F F7` | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U2 | `F0 7E 00 slot 00 F7` | sample dump request; slots 0–5, above 5 the sample being edited | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U3 | `F0 47 cc 04 id slot 00 F7` | request a sample's parameters | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U4 | `F0 47 cc 0A id slot 00` + 155 bytes as pairs + XOR checksum + `F7` | a sample's parameters: the disk's parameter bytes; the `id` byte is uncertain (`41` or `65`) | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

## How it was found

Searched: the S700 manual, reviews in [Sound On Sound (1987)](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493)
and [Sound On Sound (2001)](https://www.soundonsound.com/reviews/akai-s700), [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp),
[polynominal.com](https://www.polynominal.com/akai-s700), the Quick Disk emulator forums, and ConvertWithMoss's format notes, the only one found to describe a SysEx
message for these models.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which of the S900's Akai exclusive messages ([S900 messages](https://wiki.jamtronix.com/s900/midi-documented/index.md#messages)), if any, the S700 answers, and under what model byte |
| Q2 | Whether the reported dump (U1, U2) is the S900's exactly, and the right `id` byte for U3 and U4 |
| Q3 | Whether the S900's peek, poke and call service messages ([U1](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages)) have an ancestor here |
| Q4 | What the X7000's keyboard processor sends the Z80, and whether MIDI local off is a mode of it (MAME has a Local toggle) |
