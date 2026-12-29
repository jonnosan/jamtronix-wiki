# ISLA KordBot: hardware

## I/O

All rows: documented (KordBot+ user manual, D1: Connections and SD Card), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | USB | in, out | USB (type not stated) | power, USB-MIDI, SD card as mass storage | **powers the whole unit: runs on USB alone**; no power switch |
| IO2 | MIDI In | in | 5-pin DIN | MIDI | |
| IO3 | MIDI Out | out | 5-pin DIN | MIDI | |
| IO4 | Footswitch | in | jack (size not stated) | footswitch | sends a CC |
| IO5 | Expression | in | jack (size not stated) | expression pedal | not working in KordBot+ firmware |
| IO6 | SD card | in, out | SD card slot | storage and firmware updates | the boot loader looks on the card for an update (code: [K5](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#K5)) |
| IO7 | 9-12V DC | in | DC barrel | power | centre positive and 9 V per [the maker's forum](https://forum.islaelectronics.com/t/kordbot-dc-power-centre-neg-or-pos/3694) (reported); voltage range as printed on the case. Owners report that [too high a voltage kills IC7](https://forum.islaelectronics.com/t/ic7-type-kordbot-broken/3635), a part not identified |

Bluetooth (BLE) MIDI is wireless, with no socket. No audio sockets.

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

Digital throughout, apart from the pedal inputs and the key velocity sensing. No schematic: the processor, memory and screen are known from the code, a unit and photos; how keys, lights, pedals and Bluetooth are wired is inferred.

```mermaid
flowchart LR
  din(["DIN MIDI in"]):::ext --> cpu["STM32F405"]:::dig --> dout(["DIN MIDI out"]):::ext
  usb(["USB"]):::ext <--> cpu
  ble["Bluetooth part, not identified"]:::dig <--> cpu
  keys(["keys, pads, encoders, strip"]):::ext -.-> cpu
  ped(["footswitch, expression"]):::ext -.-> cpu
  cpu -.-> led["lights"]:::dig
  cpu -.-> lcd["320 x 240 colour screen"]:::dig
  cpu <--> ram["static RAM, 512 KB"]:::dig
  cpu <--> sd(["SD card"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the STM32F405, stock firmware

The data path as the maker's manual describes it.

```mermaid
flowchart LR
  keys(["keys, mod keys, mem pads"]):::ext -.-> play["play modes: scales, chords, pads"]:::dig
  xin(["MIDI in: DIN, USB, BLE"]):::ext --> play
  play --> arp["arpeggiator, strum"]:::dig --> out["channel and port switches"]:::dig
  seq["sequencer: patterns, 6 tracks, song"]:::dig --> out
  clk["clock: internal, DIN or USB"]:::dig -.-> arp & seq
  knob(["encoders, strip, pedals"]):::ext -.-> cc["CC, bend, program"]:::dig --> out
  xin -->|"THRU"| ports(["DIN, USB, BLE out"]):::ext
  out --> ports
  sd(["SD card"]):::ext <--> seq
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[disk0rd](https://jtx-disk0rd.jamtronix.com) adds a SysEx path to the maker's firmware for a browser panel; the musical path is the stock one (measured 25 Dec 2026).

```mermaid
flowchart LR
  host(["browser panel over SysEx"]):::ext <--> add["disk0rd addition"]:::dig
  add --> scr(["screen picture, to the panel"]):::ext
  add -.-> keys["keys and knobs"]:::dig -.-> stock["maker's program"]:::dig
  add <--> sd(["files on the SD card"]):::ext
  stock --> scr
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Play modes | Diatonic, Key+Mod and Poly Keyboard turn keys into notes and chords | digital, STM32F405 | documented |
| K2 | Arpeggiator | plays a pattern of the held notes | digital | documented |
| K3 | Sequencer | 6 tracks of patterns with note and controller lanes, and a song list | digital | documented |
| K4 | Routing | MIDI in, out and clock out switched per port; thru copies input to the other ports | digital | documented |
| K5 | Screen | ILI9341-style display on the processor's external memory bus | digital | code; inferred (the bus) |
| K6 | Sound source | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | 24 velocity-sensitive keys, 32 mod keys (4 × 8), 12 mem pads, 8 push encoders, F1–F4, SHIFT, ALT, Tick, X, < and >, a touch strip | documented |
| H2 | Display | an LCD with 32 display themes and a brightness setting | documented |
| H3 | I/O | USB (power, MIDI, SD mass storage; no power switch), 9-12V DC input, DIN MIDI in and out, Bluetooth MIDI, SD card, footswitch jack, expression jack (unused in KordBot+) | documented |
| H4 | CPU | **STM32F405ZGT6**: Cortex-M4, 1 MB flash | reported (read off [an owner's board photo](https://eu5.dh-cdn.net/uploads/db8181/original/3X/c/5/c5b6dd3a6f0cf10c7f5d2a395a69c164966b060b.jpeg)); measured 25 Dec 2026 (its DFU name lists that chip's 1 MB sector map) |
| H5 | Lights | the 32 mod keys, F1 to F4, SHIFT, ALT, Tick and X, and the 12 pads each have one, on or off | code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F405ZGT6 | everything | flash at `0x08000000`, RAM at `0x20000000`, 64 KB of core-coupled RAM at `0x10000000` | as H4; code (the addresses) |
| C2 | static RAM, 512 KB | patterns, MIDI Tools' buffers; not cleared at a restart | `0x64000000` | reported (seen on [an owner's photo](https://eu5.dh-cdn.net/uploads/db8181/original/3X/f/3/f32e6fbef134346cf8c96dacfd1442fc8a865d0d.jpeg)); code; measured 25 Dec 2026 |
| C3 | a colour display, 320 × 240, with ILI9341-style commands (`2A`, `2B`, `2C`, and `2E` to read it back) | the screen | commands at `0x60000000`, data at `0x60010000` | code; measured 25 Dec 2026 (read back) |

No schematic was found; the Bluetooth part is not identified. The case is held by four screws under the feet and a front
clip that is [hot-glued](https://forum.islaelectronics.com/t/opening-kordbot/6428) (reported).

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x08000000`–`0x08007FFF` | the maker's boot loader (32 KB) | code |
| A2 | `0x08008000` up | the application, with its vector table at the start; the file of 5 Oct 2026 ends 24.9 KB before the end of the flash, and what is behind it is empty | code; measured 25 Dec 2026 |
| A3 | `0x20000000`–`0x2001FFFF` | RAM (128 KB) | code |
| A4 | `0x10000000`–`0x1000FFFF` | core-coupled RAM: the graphics library's memory | code; measured 25 Dec 2026 |
| A5 | `0x64000000`–`0x6407FFFF` | the static RAM | code |
| A6 | `0x0800AF3C`, `0x0800AEE8`, `0x080170EC` | functions that tap a key, hold or release one, and turn a knob | code; measured 25 Dec 2026 |
| A7 | `0x2000FC28` (two words), `0x2000FF68` | which lights are on: keys and buttons; pads | code |
| A8 | `0x2000FD60` | LVGL's global state | code; measured 25 Dec 2026 |

## Software inside

| ID | Part | Tag |
|---|---|---|
| L1 | The screens are drawn with [LVGL](https://github.com/lvgl/lvgl), version 9; its source file names and assert texts are in the image, which helps a reader a great deal | code |
| L2 | The card is read with FatFs. Its "create only if new" flag has no effect in this build: asked to create a file that exists, it gives no error | code; measured 25 Dec 2026 (in an emulator running the image) |

## Sources

The maker's manual, the firmware of 5 Oct 2026, one unit, and owners' photos (details in [sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md)). No schematic.
