# Roland R-8, R-8M and R-8 MkII: undocumented MIDI

## Summary

None found. No program has been read for this page, and no one is reported to have published undocumented
messages for these models. Roland's implementations are unusually full (address maps down to single parameters), so
most of what a librarian needs is documented in [midi-documented.md](https://wiki.jamtronix.com/r-8/midi-documented/index.md). The gaps are what the
documents leave unsaid.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 41 dev 28 11 …` (R-8), `F0 41 dev 5E 11 …` (MkII) | the RQ1 format is printed, but answering one is not among the cases in which the R-8 and MkII say they send; whether they answer is untried | documented (format); behaviour unknown |
| U2 | R-8 performance-parameter and ROM-card areas | `00 03 00 00` is marked as ignored on receive; `00 02 00 00` holds card data read by LOAD ROM. What a write to the card area does is not stated | documented |
| U3 | Identity request `F0 7E 7F 06 01 F7` | not in the implementations; the models predate it, so no answer is expected | inferred |

## How it was found

From Roland's owner's manuals and the R-8 MkII service notes ([ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html)),
with the hardware from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp). No firmware
was read and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether an R-8 or R-8 MkII answers RQ1, and with what |
| Q2 | Whether the test mode, or anything else, can be reached by SysEx |
| Q3 | What changed between R-8 program versions besides the fixes reported for 2.02 |
