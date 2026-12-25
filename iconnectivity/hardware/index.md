# iConnectivity mio4 and iConnectMIDI4+: hardware

From the owner's manuals only. No processor has been identified: no teardown, service document or regulatory
internal photo was found.

## I/O

### mio4

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI DIN 1–4 in | in | 4 × 5-pin DIN | MIDI | pair 1 on the front |
| IO2 | MIDI DIN 1–4 out | out | 4 × 5-pin DIN | MIDI |  |
| IO3 | USB Device jack 1 | in / out | USB-B | USB MIDI to a computer | does not power the unit; no firmware updates |
| IO4 | USB Device jack 2 | in / out | USB-B | USB MIDI, bus power, firmware updates | **powers the whole unit: runs on USB alone** |
| IO5 | USB Host | in / out | USB-A | USB MIDI host, class-compliant only |  |
| IO6 | Network | in / out | Ethernet | network MIDI, 4 sessions |  |
| IO7 | Power supply | in | DC barrel (9 V, 2 mm plug) | power, 9 V 2 A | polarity not stated; optional |

### iConnectMIDI4+

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO8 | MIDI DIN 1–4 in | in | 4 × 5-pin DIN | MIDI | 1 front, 2–4 rear |
| IO9 | MIDI DIN 1–4 out | out | 4 × 5-pin DIN | MIDI |  |
| IO10 | USB Device jack 1 | in / out | USB-B | USB MIDI and audio passThru to a computer or iOS | does not power the unit (12 V adapter only); charges at 2.1 A |
| IO11 | USB Device jack 2 | in / out | USB-B | USB MIDI and audio passThru | does not power the unit (12 V adapter only); charges at 1 A |
| IO12 | USB Device jack 3 | in / out | USB-B | USB MIDI and audio passThru | does not power the unit (12 V adapter only); rear; no charging |
| IO13 | USB Host | in / out | USB-A | USB MIDI host, class-compliant only | up to 500 mA |
| IO14 | Network | in / out | Ethernet | network MIDI, 4 sessions | no audio |
| IO15 | Power supply | in | DC (plug type not stated) | power, 12 V 3 A, centre positive |  |

## Specifications

| ID | Item | mio4 | iConnectMIDI4+ | Tag |
|---|---|---|---|---|
| H1 | DIN MIDI | 4 in/out pairs (pair 1 on the front) | 4 in/out pairs (pair 1 on the front) | documented |
| H2 | USB device jacks (USB-B) | 2; only jack 2 powers the unit and takes firmware | 3; jacks 1 and 2 charge an iOS device (2.1 A, 1 A), jack 3 does not | documented |
| H3 | USB host jack (USB-A) | 1, class-compliant USB MIDI only; up to 8 devices through a powered hub; first come, first served, or reserved by make and model | 1, class-compliant USB MIDI only; up to 8 ports through a powered hub; up to 500 mA | documented |
| H4 | Ethernet | network MIDI, 4 sessions of 16 channels | network MIDI, 4 sessions of 16 channels | documented |
| H5 | Audio | none | iOS ↔ computer audio pass-through over USB (4 in / 2 out on the computer) | documented |
| H6 | Power | USB bus power (jack 2), or an optional 9 V / 2 A adapter | 12 V / 3 A adapter, centre positive | documented |
| H7 | Stored setup | one, in non-volatile memory, loaded at power-up | one, in flash | documented |
| H8 | Indicators | power LED (green, red before the boot loader), MIDI 1–4, USB host, USB device, network | the same set | documented |
| H9 | Processor, memory | not identified | not identified | — |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | not identified | | — |

## Memory map

Not known: no firmware has been decoded and no schematic is published.

## Sources

The two owner's manuals (details in [sources.md](https://wiki.jamtronix.com/iconnectivity/sources/index.md)).
