# TT-606: boot and firmware

**Not studied beyond the manual.** No firmware image was read.

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | OS | RezOSDrum (v1.0 on the unit examined) | documented; measured 22–23 Nov 2026 |
| F2 | Distribution | updates travel as SysEx (the manual's MIDI chart) | documented |
| F3 | Update file | named `*.tt606fw` in the maker's program; the format inside is not read | code (Cyclone Studio 2.0) |

## Boot sequence

Not studied.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | Route | SysEx over MIDI | documented |
| U2 | Protection | the restore path is guarded by TAP held (see [midi-undocumented.md](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md)). For an update the maker's program asks for TAP held while the unit is switched on, checks for it, then sends a message its code calls a reboot request; never tried | measured 22 Nov 2026 (restore); code (Cyclone Studio 2.0) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The update file's format and the CPU |
