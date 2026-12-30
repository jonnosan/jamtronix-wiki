# Yamaha TG77: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the TG77 describes.

## Summary

Nothing beyond Yamaha's documented set was found in the 1.02 code (code): the receive parser at `0x17396` and the received-dump messages match the documented bulk dumps and requests, parameter change and program change, gated by Device Number and Bulk Protect. SysEx frames are built byte by byte in code, so the byte layout was not re-read from a template. A hidden debug menu offers "xmit screen", "xmit kas out" and "xmit seq out" ([K2](https://wiki.jamtronix.com/tg77/boot-and-firmware/index.md#K2)); where they send is open (Q4), so they are not listed as MIDI messages here. No message that presses keys was found.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none | — | — |

## How it was found

From Yamaha's MIDI data format and the editors that implement it ([nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77),
[chriswareham/sy77](https://github.com/chriswareham/sy77)), and a read of the 1.02 image in Ghidra: the parser at `0x17396`, the MIDI
setup text and the received-dump and error message tables (`0x33F58`, `0x33A0F`).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the parameter-change groups have members beyond those Yamaha lists, e.g. panel or display |
| Q2 | Whether the TG77 answers a Universal Identity Request |
| Q3 | Whether the service test mode reports anything over MIDI |
| Q4 | Where the debug menu's "xmit screen" sends the screen: MIDI Out or another port, and in what form |
