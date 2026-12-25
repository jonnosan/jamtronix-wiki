# Future Retro Zillion: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | DIN | MIDI | clock and notes |
| IO2 | MIDI THRU | thru | DIN | MIDI | |
| IO3 | MIDI OUT | out | DIN | MIDI | notes, optionally clock |
| IO4 | 9 V DC | in | DC barrel (9 V) | power | centre positive, 45 mA; never an AC adaptor |

No USB, CV, gate or audio sockets.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | four soft keys under a 2-line display, + and − keys, a circular touch pad (modes when no soft key is held; fast value changes while one is held), one tempo LED | documented |
| H2 | I/O | DIN MIDI IN, THRU, OUT; no USB, CV, gate or audio | documented |
| H3 | Power | 9 V DC, centre positive, 45 mA; a slide power switch | documented |
| H4 | Processor | a socketed, pre-programmed part at U2 that holds the firmware; type not identified | documented ([Future Retro's chip installation instructions](https://manualmachine.com/futureretro/zillion/1603564-installation-instructions), search excerpt) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | U2, not identified | processor with the firmware | — | documented (its role) |

No teardown, schematic or board photo was found.

## Memory map

Not known: no firmware has been read and no schematic is published.

## Sources

The owner's manual and the chip installation instructions (details in [sources.md](https://wiki.jamtronix.com/zillion/sources/index.md)). No schematic.
