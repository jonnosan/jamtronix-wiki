# AVE-100: undocumented MIDI

## Summary

There is no MIDI, and **no hidden control channel**: in normal running the only link to a computer is USB audio.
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

## How it was found

The USB descriptors were read from the initialised data in the image (device "Mooer" / "AVE-100", VID 0x0483,
PID 0x0001), and the USB device callback and audio path from the code. The update mode is a different USB device,
run by the boot loader: see [boot-and-firmware.md](https://wiki.jamtronix.com/ave-100/boot-and-firmware/index.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | How the unit enumerates on a real computer, in normal running and in update mode |
