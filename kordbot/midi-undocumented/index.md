# ISLA KordBot: undocumented MIDI

**No firmware has been read for this device yet**, so nothing here comes from the code. This page says what a
firmware read should look for.

## Summary

- The maker documents no SysEx and no MIDI implementation chart (documented: absence).
- Against the usual targets: **test mode**: Setup > Hardware has a Hardware Test and a Pad Test (documented; what
  they show is not described); **screen read** and **button press** over MIDI: none known. **Not yet looked** in
  the code for any of them.
- The firmware image is public and plain (see [boot-and-firmware.md](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md)), so a read is possible
  without touching a unit.

## Messages

None found yet.

## How it was found

Not yet studied. The facts elsewhere in this folder come from the manual, the maker's updater script and an owner
report.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware accept any SysEx (an identity reply, a settings dump, a remote panel)? |
| Q2 | Does a received Start, Continue or Song Position Pointer do anything? |
| Q3 | What do Hardware Test and Pad Test do, and can either be reached over MIDI? |
| Q4 | Does the USB mass-storage mode or the BLE side carry anything beyond MIDI and files? |
