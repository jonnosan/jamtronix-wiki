# MOTU 828es: documented MIDI implementation

MOTU documents the jacks, not a MIDI control protocol. No unit was examined.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | MOTU 828es product page and specifications | that the unit carries MIDI IN and OUT on DIN |
| R2 | MOTU's AVB Web API and OSC API documents | the device's documented control surface (not MIDI) |

Details and links in [sources.md](https://wiki.jamtronix.com/motu-828es/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI ports | one MIDI IN and one MIDI OUT on DIN | documented |
| C2 | Control surface | the documented way to control the unit is its own **web app and OSC/Web API**, served by `MOTUAVBController`, not MIDI; the AVB platform can also tunnel MIDI to a host over the network or USB | documented; code (the daemon) |

## Messages

MOTU does not document the unit as responding to MIDI control itself; its parameter control is the Web/OSC API. The
firmware's MIDI path was not traced (see [midi-undocumented.md](https://wiki.jamtronix.com/motu-828es/midi-undocumented/index.md)).

## Where the unit differs from the documents

Nothing examined on a unit for this write-up.
