# Boss GT-Pro: undocumented MIDI

## Summary

None found: no firmware was read. Boss's address map is unusually complete; what is left is the reserved bytes inside
it, what a write to a preset patch address does, and whether anything answers outside the published blocks.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | DT1 to `0A`–`0B` (preset patches) | the map lists them; whether the presets are writable or the data is dropped not known | not known |
| U2 | DT1 to `08`–`09` outside Bulk Load | individual data is taken at any time; whether it changes the stored user patch at once not stated | not known |
| U3 | the bytes marked reserved (for example `01 10 00 01`) | not described | documented (as reserved) |
| U4 | RQ1 outside the published blocks (`06`, `07`, `0E` and up) | not listed | not known |
| U5 | a display read or a key press | not documented; no remote panel is known | not known |

## How it was found

From Boss's [MIDI implementation](https://static.roland.com/assets/media/pdf/GT-PRO_MI.pdf) and
[owner's manual](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf). No firmware was read and nothing was sent to
a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The questions in U1–U5 |
| Q2 | Whether a test mode exists at power-on, as on many Roland and Boss units |
| Q3 | Whether the USB side has a vendor update protocol, unused because no update was issued |
