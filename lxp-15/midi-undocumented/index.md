# Lexicon LXP-15 and LXP-15 II: undocumented MIDI

## Summary

None found. Lexicon documents all eight SysEx types (`0`–`7`). In the 2.00 firmware the receive routine (0x3687)
reads the UART at port 0x28 and, after `F0`, accepts only `06` then `06` (checks at 0x3718 and 0x3723), the
documented header (code). How the type nibble is dispatched was not fully traced.

## Messages

None.

## How it was found

From the two owner's manuals, and a read of the 2.00 firmware in Ghidra (Z80).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the units answer a Universal Identity Request |
| Q2 | Whether the event-request codes other than 70 and 71 do anything (for example, a button press or a display read) |
| Q3 | How the check byte is formed |
| Q4 | What the diagnostics' MIDI test sends |
