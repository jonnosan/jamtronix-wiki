# Yamaha RX5: undocumented MIDI

## Summary

Read off line in V1.12 (both EPROMs); nothing was tried on a unit. Two things the documents leave out:

- **The bulk dump's bytes.** Yamaha documents the dump and the request as functions (MIDI jobs #09 and #10,
  [midi-documented.md](https://wiki.jamtronix.com/rx5/midi-documented/index.md)) but prints no bytes. The receive parser takes Yamaha's ID, the device
  byte, format `7E`, a byte count and the 10-character signature `LM  8512  ` before the data, the checksum and `F7`.
- **A factory test driven over MIDI** ("DM Sheet Test Program V1.0"). It starts only when hardware attached at the
  factory puts two 16-bit values in the I/O page at power-on; then each MIDI byte received picks one of 38 table
  entries. It can't be entered over MIDI alone.

The screen's text sits in RAM, but no stock message reads it out, and no message presses a key.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 43 dd 7E bh bl` `4C 4D 20 20 38 35 31 32 20 20` (`LM  8512  `) data… checksum `F7` | the bulk dump as the receive parser takes it: `43` (IC21 `0xEA84`); the device byte `dd`, which with bit 7 set must equal the stored device setting (`0xEA8C`); format `7E` (`0xEA7D`); two count bytes; the signature, compared byte by byte with the copy at `0xD273` (a mismatch shows "wrong signature!"); then the data, with the length and checksum checked | code |
| U2 | bulk dump, out (Transmit Bulk, job #10) | sent from the routine at IC21 `0xD233`; the transmit framing was not followed byte by byte, and is presumably U1's | code (the routine); inferred (the framing) |
| U3 | DM Sheet factory test | with the K3 values present at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#K3)), IC77 shows the banner and loops: it waits for a MIDI byte, treats any value of 38 or more as 0, and calls the handler at that index of the table at IC77 `0xA507` (38 entries, 24 different handlers); it loops while a handler returns with the zero flag clear | code |
| U4 | dump request | the bytes job #09 sends were not followed | not traced |

The device setting, the order of the count and the signature, and the checksum's rule are in the code but were not
all followed; the dump's layout (which bytes are patterns, songs, voices and MIDI settings) is not decoded.

## How it was found

From the owner's manual, a search of owners' tools and forums, and an off-line disassembly of both program EPROMs
(radare2, 6809 mode; [sources.md](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)). The owners' tools found
([gligli/rx5usb](https://github.com/gligli/rx5usb), [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom),
[MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg)) work on the wave cartridge or on the RAM chips
directly, not over MIDI. MIDI bytes are buffered by IC77's interrupt handler and parsed in IC21's main loop, so the
SysEx grammar is in IC21. Nothing was sent to a unit.

Remote panel: the LCD text is held in RAM at `0x3384`–`0x33A3` and the key scan in RAM at `0x33C5`–`0x33D4`
([memory map](https://wiki.jamtronix.com/rx5/hardware/index.md#memory-map)), so a modified program could send the one and take the other over MIDI; the
stock program has no message for either (code, as far as the parser was followed).

## Open questions

| ID | Question |
|---|---|
| Q1 | The bytes of the dump request, and the layout of the dump's data; recording job #10's output would show the whole dump |
| Q2 | Whether the RX5 answers a request while not in job #10, and whether it can send part of its memory |
| Q3 | IC21 `0xEB6D` sets bit 7 of the key-scan byte at `0x33CC` (the bit the yes/no prompts test) when a flag in the device setting is set: whether this is how a request starts job #10 |
| Q4 | What each of the DM Sheet test's 24 handlers does, and what it sends back |
| Q5 | Whether the RX5 answers anything to an unknown SysEx |
