# Doepfer Regelwerk: undocumented MIDI

## Summary

None found in the code. V1.70's SysEx receiver compares an incoming message with the documented header, `F0 00 20 20 12
00`, byte by byte and drives only the dump load; command `20` is the only one, and dumps carry no checksum. No unit was
tried, and no one else's reverse engineering of this unit was found (searches of GitHub and the web, 29 Dec 2026).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found: the receiver takes only the documented dump ([F9](https://wiki.jamtronix.com/regelwerk/index.md#F9)) | | code |

## How it was found

Not yet looked for: this folder is documents only. A firmware read would start from Doepfer's own V1.70/V1.71 files
([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)).

## Open questions

| ID | Question |
|---|---|
| Q2 | Is the device channel byte really ignored, and does the unit accept the Schaltwerk's song dumps? |
| Q3 | What does the remote control of special menus over MIDI, which the manual mentions, consist of? The SysEx receiver has no such command; it may be the faders' incoming-event modes |
| Q4 | How the test mode in the code ([B6](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#B6)) is entered, and what it offers |
| Q5 | The full byte layout of the preset (1,034 or 1,035 bytes), chunk and pattern blocks (no checksum is kept: code) |
| Q6 | Does the Regelwerk play the pattern fields it can't edit (controller tracks, run modes) that its PC editor can set? |
