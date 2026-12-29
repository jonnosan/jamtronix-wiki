# Doepfer Schaltwerk: undocumented MIDI

## Summary

None found. V1.30 was read in Ghidra: its SysEx handler is very probably the routine at `0x857A`, which checks the maker byte `20` (inferred), and its commands are not yet traced; no unit was tried, and no one else's reverse engineering of this unit was found
(searches of GitHub and the web, 29 Dec 2026). The questions below are what Doepfer's documents leave open.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Doepfer's documents, and a read of Doepfer's own V1.30 file ([download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)) in Ghidra by function. Comparing V1.10 with V1.30 byte by byte does not work, as 77% of the bytes differ; V1.30's real-time handlers were found by function ([J5](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#ghidra-quick-start)). The [Regelwerk](https://wiki.jamtronix.com/regelwerk/index.md) files share the dump code's header.

## Open questions

| ID | Question |
|---|---|
| Q1 | The type byte of a song dump, and what the chunk and track numbers that Werkmap edits in Schaltwerk dumps are |
| Q2 | Does the code take any command besides `20` (single dump): a dump request, or a remote control of the effect menu, which the manual mentions among the inputs' uses? |
| Q3 | How the test mode in the code ([B5](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#B5)) is entered, and what it offers |
| Q4 | The byte layout of pattern and song blocks, and whether a checksum is kept |
| Q5 | Does MIDI OUT 2 carry anything but real-time in V1.30, as the 1997 manual planned a network between units on IN 2 and OUT 2? |
