# iConnectivity mio4 and iConnectMIDI4+: undocumented MIDI

**No firmware has been read**, so nothing here comes from the code running on the unit. What is here comes from the
maker's own update files and its open-source config app.

## Summary

- **The update command** `0x3FF` (Write) carries the firmware in the boot loader; the command reference does not
  list it (code, the maker's update files).
- **Test mode** (operating mode 3) is named in the reference and in the app's source, but nothing says what it does
  or how to enter it (documented). The documented reset IDs are 1 (application) and 2 (boot loader) only; the app
  passes its boot-mode values (application 1, boot loader 2, test 3) as the reset ID, so a Reset with ID 3 is the
  obvious thing to try (inferred; untried).
- Against the usual targets: **test mode**: named, not described; **screen read**: none (no screen; the MIDI monitor,
  `0x70`, reports port activity); **button press**: none known; not needed, since every setting is reachable by
  documented commands.

## Messages

### The update data command

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Header | `F0 00 01 73 7E`, product ID (`00 0A` mio4, `00 06` iConnectMIDI4+), serial `00 00 00 00 00` (the wildcard), transaction ID `00 00` | code (the maker's update files) |
| U2 | Command word | `47 7F` = `0x23FF`: the Write flag (bit 13) and command ID **`0x3FF`** | code (the maker's update files) |
| U3 | Data length | mostly 70 bytes; a few messages of 6, 8, 10 and one of 14 | code (the maker's update files) |
| U4 | Checksum | as for every documented command; it checks in every message of both files | code (the maker's update files) |
| U5 | Pacing | the app sends one message, waits for an ACK with error code 0, then sends the next | documented (maker's source) |
| U6 | Payload | not decoded (see [boot-and-firmware.md](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md)) | — |

## How it was found

By parsing the two v2.2.1 update files (every SysEx message's header, command, length and checksum) and reading the
update dialog in [iConnectivity/iConfig](https://github.com/iConnectivity/iConfig)
(`iConfig/FirmwareRelated/FirmwareUpgradeDialog.cpp`, and `GeneSysLib/Device/BootMode.h` for the mode values).
Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | What test mode does, and whether a Reset with ID 3 (or a SetDevice-style write) enters it; whether the command list (`0x03`) in test mode differs |
| Q2 | The update payload's encoding (packing, compression, scrambling) and the processor it is for |
| Q3 | Does the boot loader answer GetDevice and the command list, and does it accept anything besides `0x3FF`? |
| Q4 | Commands a device lists in its command list that the reference does not define |
