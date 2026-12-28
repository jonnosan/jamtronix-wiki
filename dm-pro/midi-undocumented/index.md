# Alesis DM Pro: undocumented MIDI

## Summary

None found; no firmware was read. The documented set is unusually wide (parameter editing, card erase, write and read),
so the gaps are small: opcodes `04`, `05`, `0D`, `16` and `17` are marked unused, and the specification gives note chase
as `18` in its section and `19` in its opcode summary (documented as a conflict), so one of those two is unassigned too.

## Messages

None.

## How it was found

From Alesis's SysEx specification only.

## Open questions

| ID | Question |
|---|---|
| Q1 | What, if anything, opcodes `04`, `05`, `0D`, `16` and `17` do |
| Q2 | Whether the trigger processor's program can be reached over MIDI |
| Q3 | Whether a sector request (`13`) on a ROM QCard reads it back, making it a card reader |
| Q4 | Which opcode, `18` or `19`, the unit takes as note chase, and what the other does |
