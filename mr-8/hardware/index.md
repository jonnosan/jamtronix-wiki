# Fostex MR-8: hardware

Read from the v1.21 firmware image; no schematic or service manual was used, and the board was not opened. Exact
part numbers need photos of the board.

## I/O

IO1–IO6: sockets and labels measured 22 Dec 2026 on a unit's top panel. IO7–IO10 come from the firmware and published descriptions, and USB card access was used on a unit (24 Dec 2026); the unit's other faces were not examined.

All rows: measured 22 Dec 2026 (IO1–IO6, a unit's top panel); IO7–IO10 code and published descriptions, unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT A, XLR | in | XLR | mic or line, mono balanced | panel says BAL |
| IO2 | INPUT A, UNBAL/GUITAR | in | 1/4" jack | line or guitar, mono unbalanced |  |
| IO3 | INPUT B, XLR | in | XLR | mic or line, mono balanced | panel says BAL |
| IO4 | INPUT B, UNBAL | in | 1/4" jack | line, mono unbalanced |  |
| IO5 | STEREO OUT L, R | out | 2 × 1/4" jack | analogue audio, mono each; balance not stated |  |
| IO6 | PHONES 1, 2 | out | 2 × 1/4" jack | headphones; stereo or mono not stated |  |
| IO7 | MIDI OUT | out | 5-pin DIN | MIDI: clock or MTC sync, transport |  |
| IO8 | USB | in / out | not stated | USB: the card as a disk | whether it can power the unit: not stated |
| IO9 | CompactFlash | — | CompactFlash slot | storage |  |
| IO10 | Power | in | not stated | not stated |  |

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

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

Analogue at the sockets and converters. No board was seen and the audio part of the firmware was not mapped: apart from the processor, memory and card, **this diagram is inferred**.

```mermaid
flowchart LR
  in(["Input A, input B"]):::ext --> pre["preamps"]:::ana --> ad["A/D, not identified"]:::conv --> au["audio processing, chip not known"]:::dig
  au --> da["D/A, not identified"]:::conv --> out(["Stereo out, phones"]):::ext
  panel(["keys, faders"]):::ext -.-> cpu["SuperH CPU"]:::dig -.-> au
  cpu <-.-> mem["flash, SDRAM"]:::dig
  cf(["CompactFlash"]):::ext <--> cpu
  cpu -.-> midi(["MIDI OUT"]):::ext
  usb(["USB"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the audio processing, stock firmware

Which chip does this, the SuperH or one not yet identified, is not known. The blocks are the functions on the unit's panel legends; their order is inferred.

```mermaid
flowchart LR
  in["inputs, mic or amp simulation on A"]:::dig --> tr["8 tracks on the card"]:::dig --> mx["faders, pan"]:::dig --> ms["mastering preset"]:::dig --> o["stereo out or WAV"]:::dig
  mx -->|"send"| fx["one effect: room, plate, hall or delay"]:::dig --> ms
  mx -->|"bounce"| tr
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows here carry sound.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Recording | 8 tracks of 16-bit audio on CompactFlash, 44.1 kHz, or 22.05 kHz in long-record mode | digital | code; reported; measured 24 Dec 2026 (44.1 kHz 16-bit mono take files) |
| BD2 | Input simulation | mic types or guitar amp types on input A | digital, chip not known | measured 22 Dec 2026 (panel legends); inferred (digital) |
| BD3 | Mixer | track faders and pan, effect send per channel | digital, chip not known | measured 22 Dec 2026 (panel legends); inferred (digital) |
| BD4 | Effects | one at a time: room, plate, hall or delay | digital, chip not known | measured 22 Dec 2026 (panel legends); inferred (digital) |
| BD5 | Mastering | three presets: powerful, natural, bright | digital, chip not known | measured 22 Dec 2026 (panel legends); inferred (digital) |
| BD6 | Oscillator, filter, envelope, LFO | none: it records and mixes | — | inferred |
| BD7 | Sync out | MIDI clock or MTC from the SuperH serial port | digital, SuperH | code |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Hitachi SuperH, 32-bit, little-endian | code |
| H2 | SuperH variant | SH-3 or SH-4 class: the on-chip serial and the cached `0x8C……` SDRAM window (area 3, the P1 region) match that generation. The exact part is not known from the image | inferred |
| H3 | Program memory | flash at `0x80000000`, holding 0x84000 bytes (about 528 KB) of program plus the boot stub | code |
| H4 | Working memory | SDRAM in the cached window at `0x8C400000`, where the program is copied and run | code |
| H5 | MIDI | the SuperH on-chip serial controller (SCI); MIDI OUT only | code; inferred |
| H6 | Storage | CompactFlash card, FAT16 | reported |
| H7 | Computer interface | USB: the card mounts as a disk, `FOSTEX MR-8` ([file formats](https://wiki.jamtronix.com/mr-8/file-formats/index.md)) | measured 24 Dec 2026 |

## Chips

Named by role; exact parts await the board.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Hitachi SuperH MCU | the processor; runs the whole instrument | executes from `0x8C400000` after the boot copy | code; inferred |
| C2 | flash memory | holds the firmware image and the boot stub | `0x80000000`–`0x80083FFF` | code |
| C3 | SDRAM | working memory; the program runs here | the cached window at `0x8C400000` | code |
| C4 | CompactFlash socket | removable storage (songs, WAV files) | not identified in the image | reported |
| C5 | USB device controller | card access from a computer | not identified in the image | inferred |

## Memory map

Addresses as the running program uses them. Found by reading the code (the relocation and the serial accesses),
not from a schematic.

| ID | Range / address | Contents | Tag |
|---|---|---|---|
| M1 | `0x80000000`–`0x80083FFF` | flash: the boot stub at the start, then the stored program image | code |
| M2 | `0x8C400000`–`0x8C483FFF` | SDRAM: the running program, copied here at boot. All internal code and data pointers are in this range | code |
| M3 | `0xA4000156` | on-chip serial transmit data register (MIDI bytes are written here) | code; inferred |
| M4 | `0xA4000158` | on-chip serial status register; transmit-ready is bit `0x20` | code; inferred |
| M5 | `0xA00FC000` | a 24-byte region the S-record image also loads (hardware setup); purpose not pinned down | code |

The exception vector base is set to `0x8C400000` at boot (so the vectors live at the start of the relocated image).

## Sources

No schematic or service manual was obtained. Everything here is from the v1.21 image; see
[sources.md](https://wiki.jamtronix.com/mr-8/sources/index.md). The board photographs that would give the exact SuperH part and the flash/SDRAM chips are
an open question ([boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md)).
