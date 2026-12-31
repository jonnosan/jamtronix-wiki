# Boss GT-Pro: undocumented MIDI

## Summary

Nothing in MIDI yet: 1.01 was read for its layout, not its SysEx handler. Boss's address map is unusually complete;
what is left is the reserved bytes inside it, what a write to a preset patch address does, and whether anything
answers outside the published blocks. The USB side has a program-update path Boss never used ([U6](#U6)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | DT1 to `0A`–`0B` (preset patches) | the map lists them; whether the presets are writable or the data is dropped not known | not known |
| U2 | DT1 to `08`–`09` outside Bulk Load | individual data is taken at any time; whether it changes the stored user patch at once not stated | not known |
| U3 | the bytes marked reserved (for example `01 10 00 01`) | not described | documented (as reserved) |
| U4 | RQ1 outside the published blocks (`06`, `07`, `0E` and up) | not listed | not known |
| U5 | a display read or a key press | not documented; no remote panel is known | not known |
| U6 | a USB program update | the USB chip's part of the image has "USB Prg. Update", "Now Writing..." and "Update Error !"; how it is started and what it takes was not traced | code |
| U7 | two USB identities | product `008A` and a vendor-class product `0089`, very probably the documented choice of special or standard driver ([F3](https://wiki.jamtronix.com/gt-pro/index.md#F3)) | code; inferred (which is which) |

## How it was found

From Boss's [MIDI implementation](https://static.roland.com/assets/media/pdf/GT-PRO_MI.pdf) and
[owner's manual](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf). Firmware 1.01 was read for its texts and USB descriptors ([sources.md](https://wiki.jamtronix.com/gt-pro/sources/index.md#firmware-builds-read)); nothing was
sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The questions in U1–U5 |
| Q3 | What the USB program update (U6) takes, and whether it can be started without a published file |
