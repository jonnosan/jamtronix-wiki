# MOTU 828x: documented MIDI implementation

MOTU documents the jacks, not a protocol. No unit was examined, so nothing here is marked as differing from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | MOTU's 828x product and press coverage (e.g. [CDM](https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/)) | that the unit carries MIDI IN and OUT |

Details and links in [sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI ports | one MIDI IN and one MIDI OUT on DIN | documented; code (the firmware drives a MIDI transmit path) |
| C2 | Transport | MIDI bytes travel to and from the host inside the audio stream (Thunderbolt or USB), as on the mk3; the firmware's own MIDI path is the FPGA's send-byte register | inferred (the host transport); code (the register) |

## Messages

The unit passes MIDI between its jacks and the computer; it is not documented as responding to any MIDI message
itself (no SysEx, program change or controller map was found), and the control processor does not read received
MIDI (see [midi-undocumented.md](https://wiki.jamtronix.com/motu-828x/midi-undocumented/index.md)).

## Where the unit differs from the documents

Nothing examined on a unit for this write-up.
