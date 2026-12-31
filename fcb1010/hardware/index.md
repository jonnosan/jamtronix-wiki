# Behringer FCB1010: hardware

No unit was opened for this write-up and no schematic was found. The board facts below come from the code of
[jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib), a from-scratch firmware whose author ran it on a real
FCB1010, and from Behringer's manual.

## I/O

All rows: documented (Behringer's FCB1010 user manual, D1: rear panel and specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | can be merged into OUT |
| IO2 | MIDI OUT/THRU | out | 5-pin DIN | MIDI | soft thru: what arrives at MIDI IN is merged with the unit's own data and sent here |
| IO3 | SWITCH 1 | out | 1/4" jack | relay contact (footswitch output) | |
| IO4 | SWITCH 2 | out | 1/4" jack | relay contact (footswitch output) | |
| IO5 | Mains | in | IEC mains inlet | power | 10 W |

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

The processor and latches are digital; the pedals are optical sensors read by an ADC, and the two switch outputs are relay contacts. The chips are those the from-scratch firmware drives (reported).

```mermaid
flowchart LR
  min(["MIDI IN"]):::ext --> cpu["8051-family MCU"]:::dig --> mout(["MIDI OUT"]):::ext
  prom["socketed PROM: program"]:::dig --> cpu
  cpu <--> ee["24C16 EEPROM: presets"]:::dig
  keys(["12 footswitches"]):::ext -.-> cpu
  ped(["2 optical pedals"]):::ext --> adc["ADC0832"]:::conv --> cpu
  cpu -.-> lat["latches"]:::dig
  lat -.-> disp["3 digits, LEDs"]:::dig
  lat -.-> keys
  lat -.-> rel["2 relays"]:::ana --> sw(["SWITCH 1, 2"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 8051-family MCU, stock firmware

No stock image has been read: these are the functions the manual describes, and the way they are joined is inferred.

```mermaid
flowchart LR
  fs(["footswitches, UP, DOWN"]):::ext -.-> pre["bank and preset"]:::dig
  mem["100 presets, global channels"]:::dig --> pre
  pre --> msg["program changes, controllers, note, tap tempo"]:::dig --> tx["MIDI transmit"]:::dig
  pre -.-> rel(["relays"]):::ext
  ped(["pedals A, B"]):::ext --> cal["calibration, range"]:::dig --> tx
  min(["MIDI IN"]):::ext --> mrg["MERGE"]:::dig --> tx
  min --> dump["SysEx dump in and out"]:::dig <--> mem
  dump --> tx
  tx --> mout(["MIDI OUT"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Several replacement firmwares exist ([boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md), B4–B5). None has been read, so they are not drawn. UnO answers each received dump with an acknowledge and needs no panel action to receive one, and UnO2 takes remote switch presses over MIDI (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Presets | 10 banks of 10; each sends its own set of messages and sets the two relays | digital, MCU and EEPROM | documented |
| K2 | Pedals | an infrared sensor reads a graded strip; each sends a controller between two set values | converter, digital | documented; reported (the optics) |
| K3 | Merge | MIDI IN is copied into OUT when MERGE is on | digital, MCU | documented |
| K4 | Panel | a 6 x 2 key matrix and multiplexed display, both through latches | digital | reported |
| K5 | Switch outputs | relay contacts | analogue | documented |
| K6 | MIDI clock, sequencer | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controls | 10 numbered footswitches with LEDs, UP and DOWN, two expression pedals | documented |
| P2 | Display | 3-digit LED display, plus status LEDs (DIRECT SELECT, MIDI FUNCTION, CONFIG, SWITCH 1/2, SELECT, NUMBER, VALUE 1, VALUE 2, MIDI CHAN) | documented |
| P3 | MIDI | 5-pin DIN IN and OUT; no THRU, but IN can be merged into OUT | documented |
| P4 | Switching outputs | two 1/4" jacks (SWITCH 1, SWITCH 2), relay contacts | documented |
| P5 | Power | internal supply, IEC mains inlet, 10 W | documented |
| P6 | Size, weight | about 60 × 221 × 687 mm, 4.34 kg | documented |
| P7 | Expression pedals | optical: a strip graded from dark to clear, read by an infrared LED and sensor, not a potentiometer | reported ([el34world](https://el34world.com/Misc/Music/FCB_1.htm)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-family MCU | main processor; MIDI on its own UART | — | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H2 | Winbond W78C032 | the stock MCU | — | inferred (its datasheet is in [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); the author replaced the stock MCU with an AT89C51RD2 for development) |
| H3 | PROM (EPROM-type, one-time programmable) | program memory, socketed | MCU code space | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); [fcb1010.eu](https://www.fcb1010.eu/uno.html)) |
| H4 | 24C16 | 2 KB I²C EEPROM: presets and settings | bit-banged on P3.5 (SDA), P3.4 (SCL) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H5 | ADC0832 | 2-channel 8-bit ADC for the two pedals | CS P1.0, data P1.1/P1.2, clock P3.4 (shared with the EEPROM's clock) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H6 | latches | display, LEDs, key columns, relays | external data `0x1FF8`–`0x1FFF` (see the memory map) | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| H7 | two relays | SWITCH 1 and 2 | latch at `0x1FFD`, bits 0 and 1 | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |

## Memory map

From [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)'s `hardware.h` and timer code (reported). Its
writes to a latch are bracketed by writes to the dummy-mux address.

| ID | Address (external data) | Contents | Tag |
|---|---|---|---|
| A1 | `0x1FF8` | display/LED common (column) latch | reported |
| A2 | `0x1FF9` | segment latch: the bits of the selected column; six columns cover the three digits and the LEDs | reported |
| A3 | `0x1FFA` | dummy mux (written before and after each latch write) | reported |
| A4 | `0x1FFD` | relays (bits 0–1) and the key-matrix column select (bits 2–7, one bit per column); the keys of the selected column are read on P1.6 and P1.5, so 6 columns × 2 rows = the 12 switches | reported |
| A5 | `0x1FFE` | resets the common and segment latches | reported |
| A6 | `0x1FFF` | resets the relay/key-column latch | reported |

The UART runs from timer 1 with the 8051's double-speed bit set (reported).

Stock 2.4.1B addresses the panel differently: it writes its latches at external data `0x0000` and `0x0001` and
never uses `0x1FF8`–`0x1FFF` (code), so the board very probably decodes only a few address lines (inferred).

| ID | Address | Contents (stock 2.4.1B) | Tag |
|---|---|---|---|
| A7 | program `0x0000`–`0x313E` | the program; the rest of the 32 KB is empty | code |
| A8 | program `0x0023` | serial (MIDI) interrupt, to `0x0CD2`; timer 0 at `0x03A1`, timer 2 at `0x0649` | code |
| A9 | external data `0x0000`, `0x0001` | the panel latches (display, LEDs, key columns, relays) | code |
| A10 | external data `0x8000`–`0x87FF` | the 2 KB memory image, the dump's address `0x000` at `0x8000`; the function channels at `0x87E0` | code |

## Sources

Behringer's user manual and [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); details in
[sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md).
