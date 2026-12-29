# Alesis D4 and DM5: undocumented MIDI

## Summary

None found. The D4's 1.04 image was read, but its SysEx dispatch is not traced yet, so the reserved opcodes are still open; nothing in its text or in the code read so far reads the screen back (code). Alesis's own document is wide for its time: dumps of everything, a display write
(`04`), and NRPNs that move the panel and store. What it leaves open is the reserved opcodes and the DM5's extra banks.

## Messages

None.

## How it was found

From Alesis's service manual and the DM5 reference manual, and a first reading of the D4's 1.04 image in Ghidra (its text and start-up code; [Ghidra quick start](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#ghidra-quick-start)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any reserved opcode (`06`–`1F`, `35`–`3F`) does something in 1.04 or the DM5's 1.01 |
| Q2 | How the DM5 carries its larger sound set: the documented note packet has a 3-bit bank field; the D4's range is given as 0–6 and the DM5's as 0–8 with eight bank names, so how the top value fits is not shown |
| Q3 | Whether a request for a reserved opcode (`46`–`5F`, `75`–`7F`) is answered or ignored |
| Q4 | Whether the DM5's `2F` store also works on a D4 from NRPN alone, as the document implies, without a press |
