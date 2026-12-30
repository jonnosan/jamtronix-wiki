# DigiTech TSR-24 and TSR-24S: undocumented MIDI

## Summary

None found. In the 2.30 read the receive routine (0x105D) handles program changes, control changes and SysEx, all
documented; the SysEx procedures themselves run in banked code that was not traced (code). DigiTech's
[S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) already covers far more
than the owner's manual: RAM read and write, key presses, the current parameter's name and value, resets and the
algorithm tables (restated in [midi-documented.md](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#sysex-procedures-s-disc-sysex)). What is left
is what lies at the RAM addresses, and whether the procedure numbers the document skips do anything.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | procedure numbers the document does not list (for example `02`–`05`, `07`–`0F`, `57`, `5A`–`5F`) | not described; nothing reported | not known |
| X2 | `06` and `47` at addresses outside the configuration block's tables | the document leaves which RAM may be read or written to the configuration block; the rest of the 16-bit space and other banks are not described | not known |
| X3 | a Universal Identity Request | not documented; whether the unit answers is not known | not known |

## How it was found

From the owner's manual, DigiTech's S-DISC SysEx document, owners' reports, and a read of the 2.30 firmware in Ghidra (Z180). Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a TSR-24S answers the S-DISC procedures as documented, and what the configuration block holds on 2.00 |
| Q2 | Whether the unit answers a Universal Identity Request |
| Q3 | The questions in X1 and X2; whether a RAM read reaches the EPROMs or only RAM |
