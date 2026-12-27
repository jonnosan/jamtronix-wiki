# SP-1200: undocumented MIDI

## Summary

None found. E-mu documents every message the 1987 software handles, and no other SysEx is reported for the E-mu units.
The OS is loaded from disk, so a later disk could add messages; E-mu documents none, and none was found.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | transfer from a classic unit to the reissue | every reissue comes with a 3.5" disk of modified software for classic SP-1200s; it adds a Set-up Special function that sends all sounds and sequences to the reissue over a MIDI cable | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)); reported ([Gearnews, 4 Nov 2021](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine)) |

The messages it uses are not described; the 1987 software sends only sounds, by the Sample Dump Standard (documented), so
the sequence transfer must be new (inferred).

## How it was found

From E-mu's service and owner's manuals and Rossum's pages for the reissue. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | What messages the transfer disk adds, and whether the reissue documents them |
| Q2 | Whether any E-mu OS version after 1987 added messages |
| Q3 | Whether the reissue's MIDI implementation differs from E-mu's |
