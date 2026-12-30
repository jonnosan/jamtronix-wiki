# Linn LM-1: undocumented MIDI

## Summary

**There is no MIDI on a stock LM-1**, so nothing to find on the wire (documented). Owners add it with a modification
(reported: [polynominal.com](https://www.polynominal.com/roger-linn-lm1/)). The modern rebuild, [joebritt/luma1](https://github.com/joebritt/luma1), runs the original program and adds MIDI by steering the Z80 bus from a second processor.

The v3.1 program agrees (code): it has no `IN` or `OUT` instruction, and none of its I/O bytes at `0xD800`–`0xD80F` is a
serial port ([memory map](https://wiki.jamtronix.com/lm-1/hardware/index.md#memory-map)). So there is no
remote panel: nothing outside the unit can read its displays or press its keys, short of taking over the Z80 bus as the
Luma-1 does. The one service function is the documented [memory test](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#K1); no other hidden key
combination has been found in the code, though the key scan has not been read through.

## Messages

None.

## How it was found

From the schematics: no serial part and no socket for one (documented). From the v3.1 disassembly: no port I/O and no serial code (code).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether v3.1 has key combinations the manuals don't mention: the key scan, around `0x8725` (reported: [joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.ino), which patches the footswitch test there), is not yet read through |
| Q2 | What changed between 1.1, 2.1 and 3.1 beyond following the new boards |
