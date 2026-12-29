# Fostex MR-8mkII / MR-8HD: hardware

Read from the v1.05 firmware image; no schematic or board was examined. Exact part numbers need the board.

## I/O

All rows: code (the v1.05 firmware image), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI OUT | out | not stated | MIDI: clock or MTC sync, transport | from the firmware |
| IO2 | USB (device) | in / out | not stated | USB device mode | whether it can power the unit: not stated; from the firmware |
| IO3 | USB (host) | in / out | not stated | USB host mode; use not traced | whether it is a separate socket is not stated |
| IO4 | CompactFlash (MR-8mkII) | — | CompactFlash slot | storage | the MR-8HD has an internal hard disk |
| IO5 | Analogue inputs and outputs | — | not stated | not stated | not covered by the firmware read |
| IO6 | Power | in | not stated | not stated |  |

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

Analogue at the sockets and converters. No unit or board was seen and the firmware read did not cover the audio: **the whole sound path is inferred**, from the image's screen text and its shared codebase with the [MR-8](https://wiki.jamtronix.com/mr-8/hardware/index.md#block-diagrams).

```mermaid
flowchart LR
  in(["analogue inputs"]):::ext --> pre["preamps"]:::ana --> ad["A/D, not identified"]:::conv --> au["audio processing, chip not known"]:::dig
  au --> da["D/A, not identified"]:::conv --> out(["analogue outputs"]):::ext
  cpu["ARM processor"]:::dig -.-> au
  cpu <-.-> mem["flash, 32 MB DRAM"]:::dig
  disk["CompactFlash or ATA disk"]:::dig <--> cpu
  cpu -.-> midi(["MIDI OUT"]):::ext
  usb(["USB host, device"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the audio processing, stock firmware

Program and chip for the audio are not known, so it is one box:

```mermaid
flowchart LR
  a["record, mix, bounce, master: not traced"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows in the physical diagram show where sound is assumed to go.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Recording | tracks to CompactFlash (mkII) or hard disk (HD) | digital | code; inferred |
| BD2 | Mixer, bounce, mastering | taken to follow the original MR-8 | digital, chip not known | inferred |
| BD3 | Effects | not traced in this image | not known | inferred |
| BD4 | Oscillator, filter, envelope, LFO | none expected: it records and mixes | — | inferred |
| BD5 | Rhythm guide | a metronome or rhythm guide page is in the screen text | digital, chip not known | code |
| BD6 | Sync out | MIDI clock or MTC from a serial port | digital, ARM | code; inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | ARM, 32-bit, little-endian; an application-class core with an MMU and caches (the reset code sets up CP15 — translation-table base, domain, control register) | code; inferred (ARM9-class) |
| H2 | Code | boots and runs **execute-in-place from flash at `0x60000000`** | code |
| H3 | RAM | at `0x00000000`, 32 MB, cached (from the MMU page table) | code |
| H4 | MIDI | a serial port (UART); sync-master out, as on the original MR-8 | code; inferred |
| H5 | Storage | CompactFlash (mkII) or an **ATA hard disk** (HD): the image has `ATA BUS`, `Disk Format`, `Advanced Format`, `Drive Not Found`, `Not Mounted` | code |
| H6 | USB | **Host and Device** modes (`--- USB HOST ---`, `USB Device Mode`) | code |

## Chips

Named by role; exact parts await the board.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | ARM SoC (application-class, with MMU) | the processor | runs from `0x60000000` | code; inferred |
| C2 | flash | firmware image, XIP | `0x60000000` | code |
| C3 | DRAM | working memory | `0x00000000` (32 MB) | code |
| C4 | peripherals (UART, timers, disk/USB controllers, watchdog) | I/O | `0x80000000`+ | code |
| C5 | CompactFlash / ATA hard disk | storage | via the ATA/disk driver | code |

## Memory map

From the MMU first-level page table (physical `0x60004000`), 4096 × 1 MB sections — a **flat identity map**
(virtual = physical) that sets only cache/buffer attributes.

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | `0x00000000` (32 MB) | DRAM: the running code and data, cached | code |
| M2 | `0x60000000` | flash: the firmware image (XIP) | code |
| M3 | `0x80000000`+ | peripherals, uncached (a watchdog/unlock register `0x80940000` is written `0xaa55` at reset) | code |

## Sources

No schematic or service manual was obtained; everything here is from the v1.05 image. The exact ARM SoC and the
flash/DRAM/disk chips are an open question — see [sources.md](https://wiki.jamtronix.com/mr-8mk2/sources/index.md).
