# Doepfer Schaltwerk: undocumented MIDI

## Summary

None found. The binaries were read only for their start and strings, not for the SysEx receiver; no unit was tried, and no one else's reverse engineering of this unit was found
(searches of GitHub and the web, 29 Dec 2026). The questions below are what Doepfer's documents leave open.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

Not yet looked for: this folder is documents only. A firmware read would start from Doepfer's own V1.10 to V1.31
files ([download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)); comparing V1.10 with V1.30 isolates
the DIN-sync change, and the [Regelwerk](https://wiki.jamtronix.com/regelwerk/index.md) files share the dump code's header.

## Open questions

| ID | Question |
|---|---|
| Q1 | The type byte of a song dump, and what the chunk and track numbers that Werkmap edits in Schaltwerk dumps are |
| Q2 | Does the code take any command besides `20` (single dump): a dump request, or a remote control of the effect menu, which the manual mentions among the inputs' uses? |
| Q3 | How the test mode in the code ([B5](https://wiki.jamtronix.com/schaltwerk/boot-and-firmware/index.md#B5)) is entered, and what it offers |
| Q4 | The byte layout of pattern and song blocks, and whether a checksum is kept |
| Q5 | Does MIDI OUT 2 carry anything but real-time in V1.30, as the 1997 manual planned a network between units on IN 2 and OUT 2? |
