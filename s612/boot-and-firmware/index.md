# Akai S612: boot and firmware

## Firmware images

One 8 KB EPROM (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). Both
versions were read off line; the two images share the SysEx parser (byte compare and spot disassembly).

| ID | Version | Size | Notes | Tag |
|---|---|---|---|---|
| V1 | 1.0 | 8 KB | the earlier of the two known; same parser as 1.1 | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V2 | 1.1 | 8 KB | the later; both keep cassette support | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

What changed between them, and when, was not found. The production unit's panel differs from the prototype's (KEY
TRANSPOSE and MANUAL SPLICE moved from the back to the front) (reported:
[Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: MIDI omni on, poly mode; the MIDI CH digit shows 0 | documented |
| B2 | memory is empty; a sample is recorded or loaded | documented |
| B3 | until a key is played, sampling uses C4's rate (16 kHz, 2 s) | documented |

No key held at power-on is documented or reported, and the image carries no RAM-test or test strings, so there is
no sign of a hidden test mode (code: strings). The MD280 must be connected before power-on; plugging it in with
the power on can lose the sample (documented).

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the EPROM; there is no loader | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); inferred |

## Ghidra quick start

For your own session on your own copy of 1.0 ([F1](https://wiki.jamtronix.com/s612/sources/index.md)); we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s612/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 1.0: 8,192 bytes, SHA-256 `898ad03361de0bb4d85627326c922b14563e97c9c2b74bc1c36d2c6f9497d594` ([F1](https://wiki.jamtronix.com/s612/sources/index.md)); 1.1 ([F2](https://wiki.jamtronix.com/s612/sources/index.md)) has the same command set | code |
| J2 | Language | `z80:LE:16:default`, Ghidra's own, raw binary, base 0 | code |
| J3 | Memory blocks | ROM `0x0000`–`0x1FFF`; the sample memory through its window from `0x8000` ([memory map](https://wiki.jamtronix.com/s612/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset at `0x0000`; replies go out through the `RST 20` routine at `0x0020` | code |
| J5 | Where to start | the SysEx dispatch `0x0D86` (letters `@ A B D E`, [K1](https://wiki.jamtronix.com/s612/midi-undocumented/index.md#K1)); `@` writes sample memory from `0x8200` ([K3](https://wiki.jamtronix.com/s612/midi-undocumented/index.md#K3)) | code |
| J6 | Traps | a small program with only Akai's own pre-sample-dump-standard commands; the disk unit's protocol is not mapped; there is no test mode and no display beyond the LED digits | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What 1.1 changed |
