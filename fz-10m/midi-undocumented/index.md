# Casio FZ-10M: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. The FZ-10M's ROM version B was read off line; no unit was tried. Its SysEx receiver frames `F0` … `F7` and matches Casio's ID `44` (code), which fits the documented transfer protocol; the bytes after the ID were not decoded, so whether the program answers anything beyond the documented set is still open (Q1). The data-transfer SysEx that owners' tools use, remote mode included, is in Casio's own programmer's reference ([midi-documented.md](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md)), so it is not undocumented, though the owner's manual leaves it out.

Remote control: REMOTE MODE is a menu item in the program (code). What it does is documented: a computer, over MIDI or the 25-pin port, starts a save, load, merge or verify ([X1](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md#X1)). It is the FZ's one remote-control surface; no document describes key presses or a screen read through it, and its dispatch in the code was not traced (Q4).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

## How it was found

Read the FZ-10M's ROM version B in Ghidra, as far as the boot code, the MIDI serial set-up, the SysEx receiver and the screen text ([boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#ghidra-quick-start)). Searched [Rainer Buchty's FZ pages](http://www.buchty.net/casio/), MAME's driver ([fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)), the tools that read MIDI dumps ([stdjon/fzutility](https://github.com/stdjon/fzutility), [Deftaudio/Casio-FZ-1](https://github.com/Deftaudio/Casio-FZ-1)) and owners' forums.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the program answers any SysEx beyond the transfer set (a parameter change or a panel message) |
| Q2 | What the `02 00` after the Casio ID means, and whether the FZ-20M uses other bytes |
| Q3 | Whether the effect command byte is `78` or `7B` (the only copy found is a poor scan); reading the receiver at `0xFEB54` further could settle it |
| Q4 | What REMOTE MODE accepts beyond the documented remote command, and on which port first: its dispatch was not traced |
