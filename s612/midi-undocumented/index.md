# Akai S612: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. Read off line from the 8 KB
Z80 EPROM images; no unit was tried.

## Summary

The SysEx the manual lists but never details was read from the parser in the image (versions 1.0 and 1.1; 1.0
matches 1.1 by byte compare and spot disassembly). The S612 is Akai's earlier, pre-SDS design: its only SysEx is
an Akai-proprietary sample-dump set, headed `F0 47 dev <letter>` with command letters `@ A B D E` and reply tags
`M N D`, reached by a dispatch at `0x0D86` (code). Reception is gated by the MIDI basic-channel match alone —
there is no mode, handshake or edit-lock gate (code). There is **no Universal Sample Dump Standard**, and none of
the arbitrary-memory poke / execute / peek that the later S900 and S950 carry (code). The command letters match
[git-moss/ConvertWithMoss's S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md),
which give the exact sub-bytes of the sound-dump messages (reported, below).

A third-party board, the [Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info)
by Dan Wilson of Hideaway Studio, adds control of the sample start, end, filter cut-off and vibrato by five MIDI
controllers (reported: [Gearspace thread](https://gearspace.com/threads/prototype-akai-s612-midi-front-panel-animator.1079521/),
[Soundgas](https://soundgas.com/products/akai-s612-midi-front-panel-animator)); about twelve were made. It works on
the panel's analogue controls, which the program reads through a converter ([hardware.md](https://wiki.jamtronix.com/s612/hardware/index.md#chips)), so it
needs no change to the firmware (inferred).

## Messages

### Command surface (read from the image)

| ID | Fact | Tag |
|---|---|---|
| K1 | The only SysEx is Akai's own, headed `F0 47 dev <letter>`; command letters `@ A B D E`, reply tags `M N D`; the parser dispatches on the letter at `0x0D86` | code |
| K2 | `A` and `B` make the unit send sample data out; `D` and `E` are short messages | code |
| K3 | `@` **overwrites the sample RAM** — the block is taken in through the `0x8000` window on the sample DRAM ([hardware.md](https://wiki.jamtronix.com/s612/hardware/index.md#memory-map)) and written from `0x8200` | code |
| K4 | Reception is gated by the MIDI basic-channel match only; no mode, handshake or edit-lock gate | code |
| K5 | No Universal Sample Dump Standard, and no memory poke / execute / peek (those are the later [S900](https://wiki.jamtronix.com/s900/midi-undocumented/index.md) and S950) | code |

The letters and the `M` acknowledgement match [ConvertWithMoss's notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md); letter `E` and reply tags `N` and `D` are read as present, with their exact roles not fully traced.

### Message bytes (reported)

`cc` is the MIDI channel byte. The exact sub-bytes are from [ConvertWithMoss's S612 notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md); the read confirms the letters and the acknowledgement:

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 47 cc 41 20 21 F7` | request the first block of the wave memory | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U2 | `F0 47 cc 42 20 21 F7` | request the next block; data blocks end in `21`, and `45` marks the end | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U3 | `F0 47 cc 41 20 41 F7` | request the 32 parameter bytes | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U4 | `F0 47 cc 40 20 21 block F7`, then `F0 47 cc 44 20 21 data F7` | write a block; the first is acknowledged with `4D` | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |
| U5 | data coding | parameter bytes as pairs (low 7 bits, then the top bit); wave words as two 7-bit bytes holding the 12-bit sample in the top bits | reported ([git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss)) |

The Front Panel Animator's controller numbers were not found in a public source.

## How it was found

A headless disassembler run over the 8 KB image found the SysEx dispatch at `0x0D86`, the command letters and the
sample-RAM write; a byte compare showed 1.0 and 1.1 share the parser. Cross-read against the owner's manual,
[ConvertWithMoss's format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_S612_FORMAT.md),
reviews of 1985 and 1986 on [muzines](https://www.muzines.co.uk/articles/akai-s612-update/9209),
[MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), and dealers' and owners'
pages on the Front Panel Animator.

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact on-unit behaviour of the `@ A B D E` messages (no unit tried) |
| Q2 | Letter `E` and the reply tags `N` and `D`: their exact roles, read as present but not fully traced |
| Q3 | The Front Panel Animator's controller numbers and channel |
