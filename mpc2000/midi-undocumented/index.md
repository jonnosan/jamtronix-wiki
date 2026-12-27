# Akai MPC2000 and MPC2000XL: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** No published source reports MIDI behaviour beyond the manuals, a remote-panel message or a screen dump. The firmware was
not read here. The panel processor sends its key and pad events to the V53's own serial input, while MIDI IN and OUT are on a separate
MB89371A (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp); the MAME-based [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)
also feeds panel events as serial messages), so nothing arriving on MIDI is wired to look like a key press (inferred).

## Messages

None found.

## How it was found

Nothing was found; the XL manual, the MPC2000 service manual, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp),
the emulators' notes and reviews were read. No firmware was read and no unit tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any SysEx besides Sample Dump is acted on |
| Q2 | Whether the [mod pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack)'s changes touch MIDI handling |
| Q3 | Whether the sampler answers a Universal Identity Request |
