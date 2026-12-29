# MidiSizer MidiGAL: hardware

## I/O

All rows: documented (the designer's MidiGAL pages), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | not stated | MIDI, also firmware updates | |
| IO2 | MIDI OUT | out | not stated | MIDI | |
| IO3 | Power | in | DC barrel (9 V), 2.1 mm | power | centre positive |

The maker's text does not state the MIDI connector type. No USB.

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

Solid arrows carry data (MIDI here, there is no sound), dotted arrows control.

### Physical: chips and sockets

All digital: it moves MIDI and makes no sound. From the designer's pages and published schematic.

```mermaid
flowchart LR
  i(["MIDI IN"]):::ext --> op["opto-isolator, 6N137"]:::dig --> cpu["CPU, ATmega328P, 20 MHz"]:::dig --> o(["MIDI OUT"]):::ext
  ctl(["encoder, switch"]):::ext -.-> cpu
  cpu -.-> lcd["8x2 LCD"]:::dig
  cpu -.-> led["activity LEDs"]:::dig
  cpu <-.-> ee["external EEPROM, optional"]:::dig
  isp(["ISP header, optional"]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the ATmega328P, stock firmware

The MIDIpal firmware runs one app at a time.

```mermaid
flowchart LR
  i["MIDI in"]:::dig --> app["running app: filter, splitter, merger, arpeggiator, sequencer, others"]:::dig --> o["MIDI out"]:::dig
  clk["internal or MIDI clock"]:::dig -.-> app
  ui["encoder and LCD"]:::dig -.-> app
  set["settings in EEPROM"]:::dig -.-> app
  sx["SysEx: settings, app select"]:::dig -.-> set
  boot["boot loader: update over MIDI IN"]:::dig -.-> app
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

MidiSizer publishes its own firmwares (MidiArp, MidiSeq, MidiDisp and others), one installed at a time, and there are forks of the MIDIpal source. The physical diagram stays the same. MidiSizer's apps are closed and were not read.

```mermaid
flowchart LR
  i["MIDI in"]:::dig --> fw["one MidiSizer app or MIDIpal fork"]:::dig --> o["MIDI out"]:::dig
  ui["encoder, switch, LCD"]:::dig -.-> fw
  boot["MidiSizer or MIDIpal boot loader"]:::dig -.-> fw
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | none: it has no audio | none | documented |
| BB2 | MIDI path | every message goes through the CPU, which the app may filter, change, delay or add to | digital, CPU | documented |
| BB3 | Clock | the app's own tempo or incoming MIDI clock | digital, CPU | documented |
| BB4 | Storage | settings in the CPU's EEPROM; an external one is optional | digital | documented |
| BB5 | Firmware loading | a boot loader takes SysEx on MIDI IN with the encoder held at power-on | digital, CPU | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Microchip (Atmel) ATmega328P, 20 MHz crystal; a 16 MHz crystal is reported not to work with the published fuse values | documented; reported (16 MHz) |
| H2 | Fuses | low `FF`, high `D4`, extended `FD` | documented |
| H3 | Display and controls | 8×2 character LCD, clickable encoder, one push switch (the MIDIpal has an 8×1 LCD and no switch) | documented |
| H4 | MIDI | one IN (6N137 optocoupler), one OUT; red and green activity LEDs as on the MIDIpal | documented |
| H5 | Storage | the CPU's internal EEPROM, plus an optional external I²C EEPROM (a 24LC128 was used) | documented |
| H6 | Expansion | 4 I/O ports (the MIDIpal has 8) | documented |
| H7 | Programming header | optional 3×2 ISP header for an AVR programmer | documented |
| H8 | Power | 9 V DC, centre positive, 2.1 mm (the MIDIpal allows 5–9 V or a 9 V battery) | documented |
| H9 | USB | none | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ATmega328P | CPU, flash, RAM, EEPROM | — | documented |
| P2 | 24LC128 (optional) | external EEPROM, I²C | not stated | documented |
| P3 | 6N137 | MIDI IN opto | — | documented |

## Memory map

The ATmega328P's own map (32 KB flash including the boot-loader section, 2 KB RAM, 1 KB EEPROM) applies; how
MidiSizer divides the flash between its boot loader and the application is not published (inferred: the
datasheet; not read from an image).

## Sources

The designer's [MidiGAL page](https://midisizer.com/midigal/) and [build page](https://midisizer.com/midigal/building-midigal/),
and the published [schematic](https://midisizer.com/wp-content/uploads/2015/03/midigal_sch.pdf) (details in
[sources.md](https://wiki.jamtronix.com/midigal/sources/index.md)). Gerbers are not published.
