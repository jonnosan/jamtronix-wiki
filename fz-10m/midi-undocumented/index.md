# Casio FZ-10M: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. No firmware was read and no unit was tried. The data-transfer SysEx that owners' tools use is in Casio's own programmer's reference ([midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md)), so it is not undocumented, though the owner's manual leaves it out.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

## How it was found

Searched [Rainer Buchty's FZ pages](http://www.buchty.net/casio/), MAME's driver ([fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)), the tools that read MIDI dumps ([stdjon/fzutility](https://github.com/stdjon/fzutility), [Deftaudio/Casio-FZ-1](https://github.com/Deftaudio/Casio-FZ-1)) and owners' forums.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the program answers any SysEx beyond the transfer set (a parameter change or a panel message) |
| Q2 | What the `02 00` after the Casio ID means, and whether the FZ-20M uses other bytes |
| Q3 | Whether the effect command byte is `78` or `7B` (the only copy found is a poor scan) |
