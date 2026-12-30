# SP-1200: undocumented MIDI

## Summary

None found. E-mu documents every message the 1987 software handles, and no other SysEx is reported for the E-mu units.
The OS is loaded from disk, so a later disk could add messages; E-mu documents none, and none was found.

On the Rossum reissue, 1.04's sound dump is the documented Sample Dump Standard (code; [W1](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md#W1)), and its
Special 29 very probably receives the transfer from a classic unit (X2, inferred); no message that reads the display or presses a key was found (code).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | transfer from a classic unit to the reissue | every reissue comes with a 3.5" disk of modified software for classic SP-1200s; it adds a Set-up Special function that sends all sounds and sequences to the reissue over a MIDI cable | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)); reported ([Gearnews, 4 Nov 2021](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine)) |
| X2 | reissue Special 29, receive legacy bank | 1.04 lists it as 29 RcvLegacyBank; it waits for a transfer, can be cancelled with ENTER, and reports the receipt complete or failed. That this is the receiving end of X1 is inferred from its name; its messages are not traced | code; its link to X1 inferred |

The messages it uses are not described; the 1987 software sends only sounds, by the Sample Dump Standard (documented), so
the sequence transfer must be new (inferred).

## How it was found

From E-mu's service and owner's manuals and Rossum's pages for the reissue, and a read of the reissue's 1.04 image in Ghidra and radare2: its SIO routines, the sound-dump senders and the Special functions' texts. No E-mu firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | What messages the transfer disk adds and Special 29 receives, and whether the reissue documents them |
| Q2 | Whether any E-mu OS version after 1987 added messages |
| Q3 | Whether the reissue's MIDI implementation differs from E-mu's beyond W1–W4; its note and clock handling are not traced |
