# Roland Juno-60: undocumented MIDI

Everything the firmware accepts or sends that no maker's document describes. Neither 8049 program has been read, so
nothing here comes from the code yet.

## Summary

None found: this folder is documents only. The Juno-60 has no MIDI; its DCB port is documented in full for the key
code it handles ([midi-documented.md](https://wiki.jamtronix.com/juno-60/midi-documented/index.md#key-code)). What is not documented is listed as questions
below, for the firmware read to answer.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none known | no DCB identifier beyond `FD` and `FE`, and no MIDI, is described anywhere for the stock unit | documented (service notes: the other identifiers are undefined) |

## How it was found

Not yet: the assigner's image (`-238`) is carried by [MAME's juno6 set](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp)
and has not been read here; no image of the panel CPU (`-028`) or of the `-380` assigner is known
([boot-and-firmware.md](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#V1)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the assigner act on any DCB identifier other than `FE`, for instance one the JP-8 or OP-8 used? |
| Q2 | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp) says in a comment that the same assigner program handles MIDI on the Juno-60, and models an 8251; the service notes describe that 8251 as the DCB, not MIDI, at the same 31,250 bit/s. Does the code know any MIDI status bytes? |
| Q3 | What changed between the `-238` and `-380` assigners, beyond the reset circuit? |
| Q4 | Does the panel CPU ever send anything to the assigner beyond the transpose bits, such as patch numbers that a DCB patch code could have carried? |
