# Yamaha QX5FD: undocumented MIDI

## Summary

None found. The program ROM was read: its receiver checks Yamaha's ID `43` and handles the documented dump; it has no
message that reads the display or presses a key. No one else has published undocumented messages for the QX5FD. One lead: the
manual counts SysEx with sub-status `1n` among the unit's own messages, but describes only `0n` (bulk) and `2n`
(dump request).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 43 1n …` with a matching device number | not described; the manual says such messages are neither recorded nor echoed, so the program takes them for itself. On Yamaha gear `1n` is usually parameter change | documented (taken as its own); the function not known |

## How it was found

From a read of the V1.00 mask ROM (its SysEx receiver checks Yamaha's `43` and dispatches on the format byte: code), Yamaha's QX5FD owner's manual ([polynominal](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 62 and 64), the QX5 owner's manual and the reviews listed in [sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md). MAME has no driver for it ([MAME's Yamaha folder](https://github.com/mamedev/mame/tree/master/src/mame/yamaha), 28 Dec 2026), and no firmware read was found.

## Open questions

| ID | Question |
|---|---|
| Q1 | What `F0 43 1n` does: a parameter change for setup items, or nothing |
| Q2 | What the unit sends in reply to a Universal Identity Request (`F0 7E 7F 06 01 F7`); it predates the request, so probably nothing |
| Q3 | Whether a dump request with a format byte other than `0A` gets any answer: the receiver also compares the format byte with `13`, `15` and `18` (code), meaning not yet known |
| Q4 | How the checksum is computed, and whether a bad one rejects the block |
| Q5 | Whether the QX5FD build keeps the sibling QX3's fuller self-test menu (memory, display, serial chip, floppy, MIDI) and its MIDI monitor |
