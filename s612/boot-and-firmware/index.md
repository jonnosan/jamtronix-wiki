# Akai S612: boot and firmware

## Firmware images

One 8 KB EPROM (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). No image
was read for this page.

| ID | Version | Size | What is reported of it | Tag |
|---|---|---|---|---|
| V1 | 1.0 | 8 KB | the earlier of the two known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V2 | 1.1 | 8 KB | the later; both keep cassette support | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

What changed between them, and when, was not found. The production unit's panel differs from the prototype's (KEY
TRANSPOSE and MANUAL SPLICE moved from the back to the front) (reported:
[Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: MIDI omni on, poly mode; the MIDI CH digit shows 0 | documented |
| B2 | memory is empty; a sample is recorded or loaded | documented |
| B3 | until a key is played, sampling uses C4's rate (16 kHz, 2 s) | documented |

No key held at power-on is documented or reported. The MD280 must be connected before power-on; plugging it in with
the power on can lose the sample (documented).

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the EPROM; there is no loader | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | What 1.1 changed |
| Q2 | Whether a key held at power-on starts a test |
