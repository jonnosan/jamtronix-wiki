# Ensoniq ASR-10 and EPS-16 Plus: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. No firmware was read and no unit was tried. What owners report about the documented messages (the virtual button press, floppy reads during SysEx) is under [where the unit differs](https://wiki.jamtronix.com/asr-10/midi-documented/index.md#where-the-unit-differs-from-the-documents). The ASR-X, a later and different machine, has its own reverse-engineering project, [the ASR-X hack page](http://www.gweep.net/~shifty/music/asrxhack/) cited by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp); it is not covered here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

## How it was found

Searched the [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html), the SysEx tools ([summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus), [alextalan/EPS16plusSmasher](https://github.com/alextalan/EPS16plusSmasher), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)), the emulators ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator), [peroberg/OpenASR](https://github.com/peroberg/OpenASR)) and MAME.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the jump to the Edit screen on a virtual button press can be avoided (a particular page, an OS version before 3.53) |
| Q2 | Whether the hidden register and instruction monitors on the diagnostic pages ([boot-and-firmware.md](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#boot-sequence)) can be reached or driven over SysEx |
| Q3 | Whether the ASR-10 answers a Universal Identity Request |
