# MOTU 828mk3: documented MIDI implementation

MOTU documents the jacks, not a protocol. No unit was examined, so nothing here is marked as differing from a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | MOTU, *828mk3 User Guide* ([a third-party copy](https://www.manualslib.com/manual/454634/Motu-828mk3.html)); not read in full for this write-up | that the unit has MIDI IN and OUT |
| R2 | The Linux driver [`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) (not a maker's document) | how MIDI travels over FireWire |

Details and links in [sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | MIDI ports | one MIDI IN and one MIDI OUT on DIN | documented (R1) |
| C2 | Transport | MIDI bytes ride inside the isochronous audio stream, in the third quadlet of a data block, in both directions; there is no separate MIDI channel on the bus | reported (R2: the 828mk3 spec flags in [`motu-protocol-v3.c`](https://github.com/torvalds/linux/blob/master/sound/firewire/motu/motu-protocol-v3.c)) |
| C3 | Rate | the driver paces output at about 3,093 bytes per second, a little under MIDI's nominal 3,125 | reported (R2, `amdtp-motu.c`) |
| C4 | Consequence | MIDI to and from a FireWire computer flows only while the audio stream runs (standalone, the unit has its own MIDI thru) | inferred (from C2); code (thru) |

## Messages

The unit passes MIDI between its jacks and the computer; it is not documented as responding to any MIDI message
itself (no SysEx, program change or controller map was found).

## Where the unit differs from the documents

Nothing examined on a unit for this write-up.
