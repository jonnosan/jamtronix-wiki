# Korg DSM-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

No undocumented message was decoded. The Version 13 code has a MIDI data monitor and, in its factory TEST menu, a MIDI loop-back test and an HSI test. In the handlers mapped there is no screen read and no key press over MIDI: the panel is read from a latch that the code seen doesn't let MIDI write. Not every SysEx function byte was traced, so a hidden handler is not ruled out. How the code handles the documented messages is in [midi-documented.md](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md#where-the-unit-differs-from-the-documents). No unit was tried, and no published report of undocumented DSM-1 messages was found.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none decoded | — | — |

## Related to MIDI

| ID | Item | What it does | Tag |
|---|---|---|---|
| N1 | MIDI data monitor | the main program shows `MIDI DATA RECEIVED (` and `MIDI DATA ERROR (`; its receive parser looks for `F0` at IC44 `0x187D` and `0x1911`. It is not among the mode functions mapped from the manual ([menu-map.md](https://wiki.jamtronix.com/dsm-1/menu-map/index.md)), and how it is reached was not traced | code |
| N2 | TEST menu MIDI test | asks for MIDI OUT to be connected to IN, then loops a byte through the serial port | code |
| N3 | TEST menu HSI test | asks for the HSI to be connected; what it sends was not traced | code |
| N4 | Screen read, key press | none found: no display dump and no key-code input over MIDI in the handlers mapped; the documented Remote Edit mode is parameter control, not a remote panel | code (bounded) |

## How it was found

The three Version 13 EPROM images were read off line in Ghidra 12.2 (its `z180` language) and radare2 ([sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)): the parser and transmit code, the parameter tables and the strings' cross-references. Before that, searched owners' forums, the floppy-emulator threads ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)), [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html), the [R-Massive DSS-1 and DSM-1 archive](https://zine.r-massive.com/?p=6555) and MAME, which has a driver for the DSS-1 ([korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) but none for the DSM-1.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the HSI socket carries: the manual names it as a second way into remote edit mode but gives no protocol, and the TEST menu's HSI test was not traced |
| Q2 | Whether the Mode Data message's unused mode numbers (1–A) do anything when received |
| Q3 | Whether a function byte the read did not trace holds a key press or display read, as on some later Korg units |
| Q4 | Which documented functions the header checks at IC45 `0x5E0A`, `0x5E27` and `0x6B29` serve, and the full gate and reply matrix |
