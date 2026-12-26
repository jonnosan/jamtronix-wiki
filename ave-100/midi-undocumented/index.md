# AVE-100: undocumented MIDI

## Summary

In the stock firmware there is no MIDI, and **no hidden control channel**: in normal running the only link to a computer is USB audio.
The firmware's USB device code accepts the standard and audio-class requests and nothing else. Mooer's own guitar
pedals on the same platform add a HID control interface (described by
[maarthome/mooer-ge100pro](https://github.com/maarthome/mooer-ge100pro)); the AVE-100's firmware has none.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | USB audio, host to unit | 44.1 kHz, 24-bit, stereo, into a speaker terminal; mixed into the outputs (see [hardware.md](https://wiki.jamtronix.com/ave-100/hardware/index.md)) | code |
| U2 | USB audio, unit to host | 44.1 kHz, 24-bit, stereo, from a microphone terminal: processed voice plus AUX | code |
| U3 | USB audio-class feature units | mute and volume, each way | code |
| U4 | Vendor requests | none: the USB device callback (0x12528) has no vendor-request case | code |

## Added by custom firmware

[AVE-100 MIDI++](https://github.com/jonnosan/ave100-midiplusplus) is not Audota's: holding **D + A** at power-on makes the USB
socket a USB-MIDI device (0483:A100) instead of a sound card. Its README has the CC chart and SysEx. Its SysEx starts
`F0 7D 41 56`; it includes **memory read, write and call commands**, so treat that port as full access to the unit.

## How it was found

The USB descriptors were read from the initialised data in the image (device "Mooer" / "AVE-100", VID 0x0483,
PID 0x0001), and the USB device callback and audio path from the code. The update mode is a different USB device,
run by the boot loader: see [boot-and-firmware.md](https://wiki.jamtronix.com/ave-100/boot-and-firmware/index.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | What the identity of a unit is on Windows and Linux beyond the VID and PID (on a Mac: high speed, three audio interfaces, no HID; measured 24 Dec 2026) |
