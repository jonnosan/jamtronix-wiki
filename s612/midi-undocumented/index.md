# Akai S612: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. No firmware was read and no unit
tried.

## Summary

The SysEx the manual says the stock unit receives and sends is not in any Akai document read here;
[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) gives its sound-dump messages in its [S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md) (reported, below). A
third-party board, the [Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info)
by Dan Wilson of Hideaway Studio, adds control of the sample start, end, filter cut-off and vibrato by five MIDI
controllers (reported: [Gearspace thread](https://gearspace.com/threads/prototype-akai-s612-midi-front-panel-animator.1079521/),
[Soundgas](https://soundgas.com/products/akai-s612-midi-front-panel-animator)); about twelve were made. It works on
the panel's analogue controls, which the program reads through a converter ([hardware.md](https://wiki.jamtronix.com/s612/hardware/index.md#chips)), so it
needs no change to the firmware (inferred).

## Messages

`cc` is the MIDI channel byte. From [ConvertWithMoss's S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md), not checked against a unit here:

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 47 cc 41 20 21 F7` | request the first block of the wave memory | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U2 | `F0 47 cc 42 20 21 F7` | request the next block; data blocks end in `21`, and `45` marks the end | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U3 | `F0 47 cc 41 20 41 F7` | request the 32 parameter bytes | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U4 | `F0 47 cc 40 20 21 block F7`, then `F0 47 cc 44 20 21 data F7` | write a block; the first is acknowledged with `4D` | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U5 | data coding | parameter bytes as pairs (low 7 bits, then the top bit); wave words as two 7-bit bytes holding the 12-bit sample in the top bits | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

The Front Panel Animator's controller numbers were not found in a public source.

## How it was found

Searched: the owner's manual, ConvertWithMoss's format notes, reviews of 1985 and 1986 on [muzines](https://www.muzines.co.uk/articles/akai-s612-update/9209),
[MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), dealers' and owners' pages on
the Front Panel Animator.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the S612 has SysEx beyond the sound dump (U1–U4), and whether the reported messages are exactly right on a unit |
| Q2 | Whether its sample dump is the S900's pre-standard form ([S900](https://wiki.jamtronix.com/s900/midi-documented/index.md#sample-dump-system-exclusive-common)) |
| Q3 | The Front Panel Animator's controller numbers and channel |
