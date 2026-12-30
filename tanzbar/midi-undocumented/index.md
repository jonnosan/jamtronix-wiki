# MFB Tanzbär (mk1): undocumented MIDI

## Summary

None found. No firmware has been read: no update file is public and the CPU is not identified. The one SysEx
message MFB documents, the bank dump, has no published layout, and nobody is reported to have decoded the mk1's.
MFB's later machines carry the maker ID `00 21 0B` in their SysEx, by two independent decodes
([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing), Tanzmaus;
[linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app), Tanzbär 2); the mk1's dump probably does
too (inferred, unchecked).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | The bank dump (Shift + Dump) | 114,848 bytes for 16 patterns; the header, model bytes, packing and checksum are not published | documented (size); layout not found |
| U2 | Maker ID of the dump | `00 21 0B` on the Tanzmaus and the Tanzbär 2 ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing), [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app)); on the mk1 not checked | reported; mk1 inferred |
| U3 | A request for a dump | none documented; the dump is started from the panel only | documented (absence) |

## How it was found

From the user manual and the reports linked on each row. No firmware was read and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The bank dump's framing: one message or many, its header bytes after `F0`, and how 16 patterns become 114,848 bytes (7,178 each, if the patterns are equal: inferred) |
| Q2 | Whether the dump is 7-to-8-bit packed and bit-mirrored like the [Tanzmaus](https://wiki.jamtronix.com/tanzmaus/file-formats/index.md)'s |
| Q3 | Whether a truncated or foreign SysEx can damage the current bank (the manual only says the step lights flash red on an error) |
| Q4 | Whether the unit answers a Universal Identity Request (`F0 7E 7F 06 01 F7`) |
