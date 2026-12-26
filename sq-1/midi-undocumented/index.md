# Korg SQ-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found, and none looked for in code:** the firmware sits in the microcontroller's own flash and has not been read
([boot-and-firmware.md](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md)). What is known about where something could hide:

| ID | Point | Tag |
|---|---|---|
| X1 | The only way in is USB: there is no DIN MIDI IN. The manual names USB as the operating-system update path, so the firmware has *some* receive path for an update that the MIDI implementation doesn't list (a Korg updater's protocol, or a separate USB mode) | documented (USB updates the OS); inferred (an unlisted path exists) |
| X2 | The documented SysEx is identification only (Identity and Search Device). The nearest published Korg updater, the MS-20M Kit's, expects the unit to be started in an update mode by a power-on combination first ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md)); no such combination is documented or reported for the SQ-1 | documented; reported; inferred (the SQ-1 would work the same way) |
| X3 | No one has published an undocumented message for the SQ-1 that we could find | inferred (searched 22 Dec 2026) |

## Messages

None.

## How it was found

Korg's documents were read, and other people's work searched: GitHub, the [altstrument](https://github.com/philmillman/altstrument)
firmware directory, forums and [Auxren's teardown](https://www.auxren.com/2015/08/inside-korg-sq1.html).
One unit was asked only the two documented identification queries, and no firmware has been read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do later units report a version other than 1.03 (W1 in [midi-documented.md](https://wiki.jamtronix.com/sq-1/midi-documented/index.md))? |
| Q2 | Is there a power-on combination that starts an update mode (the manual names USB as the update path)? |
| Q3 | Once the firmware is read: does the SysEx handler accept anything beyond the two documented requests? |
