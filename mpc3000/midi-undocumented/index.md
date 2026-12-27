# Akai MPC3000: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** No published source reports MIDI behaviour beyond the manual, no remote-panel or screen-dump message, and no SysEx command
set of the MPC3000's own. The firmware was not read here. Two places in the hardware are worth knowing for anyone who does read it
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)):

| ID | Item | What it is | Tag |
|---|---|---|---|
| U1 | The panel link | the panel processor's serial output is wired to two receive channels of the quad UART, beside MIDI IN 1 and 2; keys and pads reach the main CPU as serial bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| U2 | Four MIDI outputs | all four transmit channels of the same UART are MIDI OUT A–D | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

So the panel's messages and MIDI arrive through the same chip, but nothing is known to let MIDI reach the panel channel (inferred).

## Messages

None found.

## How it was found

Nothing was found; the manual, the service manual, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), reviews and owners'
pages were read. No firmware was read and no unit tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | What SysEx, if any, the OS acts on rather than records |
| Q2 | Exactly what the Vailixi 3.50 OS changes in MIDI: its product page lists clock and MTC on all four outputs and better MIDI input ([mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)) |
| Q3 | Whether a test or diagnostic mode exists, as on the [MPC2000](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#boot-sequence) |
