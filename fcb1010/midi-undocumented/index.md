# Behringer FCB1010: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**Not yet studied: no firmware image has been read**, stock or replacement. Behringer's documents already cover
the dump format in detail ([midi-documented.md](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md)); what the stock firmware might do beyond them
is unknown.

## Messages

None found yet.

## How it was found

Nothing was looked for in code. The program sits in a socketed one-time PROM (an EPROM-type part,
[boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md)), so the stock image could be read with an ordinary programmer from a
unit that still has its Behringer chip (inferred).

## Open questions

What to look for once an image is in hand:

| ID | Question |
|---|---|
| Q1 | Is there a dump request, or any other received SysEx besides a dump? The documents name none |
| Q2 | Does the received-SysEx parser check the device ID `0C` and the channel byte, and does it accept a part dump? |
| Q3 | Can the self-test (1+3 at power-on) be entered, or report, over MIDI? It already uses MIDI OUT→IN in its loop test |
| Q4 | Remote panel: can a received message press a switch or set the display? The stock chart says nothing but SysEx is received; the replacement firmware UnO2 does offer remote switch presses ([fcb1010.eu](https://www.fcb1010.eu/uno.html)), so the hardware allows it |
| Q5 | Which Behringer firmware versions exist (the manual mentions 1.4 as a threshold), and how they differ |
| Q6 | What is stored beyond the documented presets and channels in the 2 KB image (global settings, calibration values) |
