# Linn LM-1: undocumented MIDI

## Summary

**There is no MIDI on a stock LM-1**, so nothing to find on the wire (documented). Owners add it with a modification
(reported: [polynominal.com](https://www.polynominal.com/roger-linn-lm1/)). The modern rebuild, [joebritt/luma1](https://github.com/joebritt/luma1), runs the original program and adds MIDI by steering the Z80 bus from a second processor.

The program has not been disassembled, so hidden panel functions other than the
[memory test](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#boot-sequence) are not known.

## Messages

None.

## How it was found

From the schematics: no serial part and no socket for one.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether v3.1 has key combinations the manuals don't mention |
| Q2 | What changed between 1.1, 2.1 and 3.1 beyond following the new boards |
