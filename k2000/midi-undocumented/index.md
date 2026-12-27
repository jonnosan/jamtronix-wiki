# Kurzweil K2000R, K2500R and K2600R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. No firmware was read and no unit was tried. The remote panel and screen read are documented by Kurzweil ([midi-documented.md](https://wiki.jamtronix.com/k2000/midi-documented/index.md#remote-panel-and-screen)); what others have measured while using them is below. The Pong game's notes on channel 16 are described by Kurzweil's support FAQ, though not by the manual ([midi-documented.md](https://wiki.jamtronix.com/k2000/midi-documented/index.md#channel-and-real-time-messages), [menu-map.md](https://wiki.jamtronix.com/k2000/menu-map/index.md#states)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

### Practical notes from others

| ID | Note | Tag |
|---|---|---|
| N1 | ALLTEXT answers in about 132 ms (321 bytes) and GETGRAPHICS in about 963 ms (2,561 bytes) on a K2000R; there is no partial-screen request, so a remote reads the text first and the graphics only when the text changed | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N2 | the GETGRAPHICS layer omits the text characters; a full picture is the text drawn over the graphics | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N3 | a gap of at least 120 ms between SysEx messages keeps a K2000R responsive | reported ([lentferj/k2kremote](https://github.com/lentferj/k2kremote)) |
| N4 | the whole protocol, screen read included, works on the K2000, K2500 and K2600 from one Python client | reported ([psobot/k2000](https://github.com/psobot/k2000)) |
| N5 | the effects unit's SysEx travels on the scanner's serial line inside the K2000, not on MIDI | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |

## How it was found

Read the remote and library projects ([psobot/k2000](https://github.com/psobot/k2000), [lentferj/k2kremote](https://github.com/lentferj/k2kremote)), the emulator's design notes ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)), MAME's driver and Kurzweil's support pages.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the K2 answers a Universal Identity Request, and with what |
| Q2 | Whether message types between `11h` and `14h`, or above `19h`, do anything |
| Q3 | Whether the boot loader listens to MIDI at all |
