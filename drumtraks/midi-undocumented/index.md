# Drumtraks: undocumented MIDI

## Summary

None found. Sequential documented the Drumtraks' MIDI byte by byte, including its SysEx; no one is reported to have
found more, and no firmware was read for this page. What is left are disagreements inside Sequential's own manual.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Song Position Pointer, Continue, System Reset | listed on the manual's specification page as MIDI functions; absent from the implementation of 17 December 1983, which lists every message it recognises. Whether any version honours them is not known | documented (both pages of the [operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)) |
| U2 | Omni Off, Omni On | the sheet prints their status as `Fn`, not `Bn`; a unit may accept only one of the two | documented (the sheet); which one works not known |
| U3 | `F0 01 06 …` from anything | a dump request needs no channel or device number, so any device that sends `F0 01 00 F7` fetches the memory, and any `F0 01 06` message replaces it | documented; the risk inferred |
| U4 | OS 0.4 and 0.5 | 0.4 said to bring omni and poly over 16 channels, pad-out MIDI and MIDI velocity, and 0.5 said to be the last; all of these are in the December 1983 manual | unverified: a seller of copied EPROMs claims it; no Sequential document found |

## How it was found

By comparing the specification page with the implementation sheet of Sequential's operation manual. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a later EPROM added Song Position, Continue or System Reset |
| Q2 | Which software version the December 1983 implementation describes, and how the unit shows its version |
| Q3 | Whether a dump of a different length is rejected, or written in part |
