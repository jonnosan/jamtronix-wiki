# iConnectivity mio4 and iConnectMIDI4+: hardware

From the owner's manuals only. No processor has been identified: no teardown, service document or regulatory
internal photo was found.

## I/O

### mio4

All rows: documented (the mio4 owner's manual), unless a row says otherwise.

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

All rows: documented (the iConnectMIDI4+ owner's manual), unless a row says otherwise.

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

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry data (MIDI, files, CV and gate levels), dotted arrows control.

### Physical: chips and sockets

Everything between the sockets is digital. No processor or other chip has been identified, so the inside is one box; the diagram shows both units.

```mermaid
flowchart LR
  din(["DIN MIDI in 1-4"]):::ext --> soc["processor and port circuits, not identified"]:::dig --> dout(["DIN MIDI out 1-4"]):::ext
  dev(["USB device jacks: 2 or 3"]):::ext <--> soc
  host(["USB host jack"]):::ext <--> soc
  eth(["Ethernet"]):::ext <--> soc
  btn(["power button"]):::ext -.-> soc
  soc -.-> led(["LEDs"]):::ext
  soc <--> nv["non-volatile memory: one setup"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the processor, stock firmware

The router as the manuals and the command reference describe it. The order of filter, remap and route is inferred.

```mermaid
flowchart LR
  inp(["input ports: DIN, USB, host, network"]):::ext --> fi["input filter"]:::dig --> ri["input remap"]:::dig
  ri --> rt["route and merge"]:::dig --> fo["output filter"]:::dig --> ro["output remap"]:::dig --> outp(["output ports"]):::ext
  cfg["SysEx configuration commands"]:::dig -.-> fi & ri & rt & fo & ro
  inp --> cfg
  nv["stored setup"]:::dig -.-> cfg
  au(["4+ only: USB audio, computer and iOS"]):::ext <--> pt["audio passThru"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Routing | each input port has a bitmap of output ports; merge and fan-out | digital, chip not identified | documented |
| K2 | Filters and remaps | per port, in or out: message types, controllers, channels | digital | documented |
| K3 | Clock | passed like any message; neither unit is documented to make it | digital | documented |
| K4 | Audio passThru | iConnectMIDI4+ only: digital audio between a computer and an iOS device | digital | documented |
| K5 | Stored setup | one, loaded at power-up | digital | documented |
| K6 | Sound source, sequencer | none | — | documented |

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
