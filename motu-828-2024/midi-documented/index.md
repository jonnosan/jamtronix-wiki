# MOTU 828 (2024, USB-C): documented MIDI implementation

MOTU documents the jacks, not a MIDI control protocol. No unit was examined.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | MOTU 828 (2024) product page and press coverage | that the unit carries MIDI IN and OUT on DIN, with a Thru function |

Details and links in [sources.md](https://wiki.jamtronix.com/motu-828-2024/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI ports | one MIDI IN and one MIDI OUT on DIN, with a Thru function | documented |
| C2 | Control surface | the documented way to control the unit is MOTU's host software and its Wi-Fi/web app, not MIDI; the firmware also carries a host SysEx "property" control surface (see [midi-undocumented.md](https://wiki.jamtronix.com/motu-828-2024/midi-undocumented/index.md)) | documented (the app); code (the SysEx surface) |

## Messages

MOTU does not document the unit as responding to MIDI control itself. The firmware's MIDI path was not traced, and a
host SysEx "property" get/set surface is present but not fully decoded (see [midi-undocumented.md](https://wiki.jamtronix.com/motu-828-2024/midi-undocumented/index.md)).

## Where the unit differs from the documents

Nothing examined on a unit for this write-up.
