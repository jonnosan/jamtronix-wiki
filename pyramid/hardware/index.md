# Squarp Pyramid: hardware

## I/O

All rows: documented (Pyramid User Guide and online manual, Z3 and Z2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | notes, controllers, clock, transport |
| IO2 | MIDI OUT A | out, thru | 5-pin DIN | MIDI | out, thru, both or off; TURBO MIDI modes |
| IO3 | MIDI OUT B | out, thru | 5-pin DIN | MIDI, or DIN sync | DIN sync uses the two spare pins |
| IO4 | USB | in, out | mini USB | USB-MIDI and power | **powers the whole unit: runs on USB alone** |
| IO5 | CV in | in | 3.5 mm jack | CV | 0–5 V to notes, CC, FX or clock |
| IO6 | Gate in | in | 3.5 mm jack | gate | |
| IO7 | CV out | out | 3.5 mm jack | CV | V/oct, Hz/V, 1.2, 0.32 or 0.5 V/oct |
| IO8 | Gate out | out | 3.5 mm jack | gate | |
| IO9 | ENV out | out | 3.5 mm jack | CV envelope, clock or metronome | |
| IO10 | Pedal | in | jack (size not stated) | footswitch (one or two switches) | |
| IO11 | SD card | in, out | SD card slot | storage: projects, settings, firmware | |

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

The sequencer is all digital; analogue levels exist at CV, ENV and gate. No board was opened: the processor and serial ports come from the code, and the circuits between it and the analogue jacks are not identified.

```mermaid
flowchart LR
  din(["MIDI IN"]):::ext --> cpu["STM32F4"]:::dig --> outs(["MIDI OUT A, B"]):::ext
  usb(["USB"]):::ext <--> cpu
  sd(["SD card"]):::ext <--> cpu
  panel(["pads, encoders, touchpad, tilt"]):::ext -.-> cpu
  cpu -.-> scr["128 x 64 display, LEDs"]:::dig
  cin(["CV in, gate in, pedal"]):::ext --> icir["input circuits, not identified"]:::conv --> cpu
  cpu --> ocir["output circuits, not identified"]:::conv --> cout(["CV out, gate out, ENV out"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the STM32F4, stock firmware

PyraOS runs under FreeRTOS. The data path below is as the user guide, the chart and the code describe it; master effects and PYRAMiDi remote control are inside these boxes.

```mermaid
flowchart LR
  inp(["MIDI IN, USB, CV in"]):::ext --> trk["64 tracks: record, play"]:::dig
  din(["MIDI IN"]):::ext -->|"THRU"| thr(["MIDI A, MIDI B"]):::ext
  outp(["MIDI A, MIDI B, USB, CV and gate"]):::ext
  panel(["panel"]):::ext -.-> trk
  seq["sequences"]:::dig -.-> trk
  clk["clock: internal or followed"]:::dig -.-> trk
  clk -.-> fx
  trk --> fx["effects, up to 5 a track"]:::dig --> rt["track output and channel"]:::dig --> outp
  sd(["SD card projects"]):::ext <--> trk
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[PyraOS 4.03-M3](https://wiki.jamtronix.com/pyramid/pyraos-4.03-m6/index.md) is our patch: it adds a SysEx monitor and two copies of traffic, and leaves the sequencer as it is.

```mermaid
flowchart LR
  host(["computer: USB or MIDI IN"]):::ext --> mon["SysEx monitor: PEEK, POKE, CALL"]:::dig
  mon --> mem["memory, screen buffer"]:::dig --> rep(["replies: USB or MIDI A"]):::ext
  mon -.->|"CALL"| keys["panel-key dispatcher"]:::dig
  panel(["panel"]):::ext -.-> keys
  keys -.->|"KEY_DUP"| rep
  sdw["SD card writes"]:::dig -->|"SD_DUP"| rep
  keys -.-> seq["stock sequencer"]:::dig --> sdw
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Tracks and sequences | 64 tracks in 4 banks, recorded live or edited by step; projects kept on the SD card | digital, STM32F4 | documented |
| K2 | Effects | a chain of up to 5 per track, from 12 kinds, in real time | digital, STM32F4 | documented |
| K3 | Outputs | each track goes to MIDI A, MIDI B, USB or CV/gate with a channel | digital | documented |
| K4 | MIDI ports | USART6 sends on A; USART3 sends on B and receives | digital | code |
| K5 | CV, gate, ENV | one CV out, one gate out, one ENV out; CV and gate in | converter, circuits not identified | documented; inferred (the circuits) |
| K6 | Sound source | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Processor | STM32F4 series, Arm Cortex-M4, with core-coupled RAM and at least 1 MB of flash (the settings are stored in the last 128 KB of the first 1 MB). The exact part isn't known | code; inferred (flash size) |
| H2 | Operating system | FreeRTOS 8.2.0, with four tasks: LEDs, player, panel, screen | code |
| H3 | Storage | SD card, through the FatFs library | code |
| H4 | Display | 128 × 64 pixels, one bit each | code |
| H5 | Panel | 8 menu pads, 27 large pads, 6 push encoders (menu and 1 to 5), touchpad, tilt sensor | documented; code (the counts, from the self-test) |
| H6 | MIDI | one DIN in, two DIN outs (A, B), a class-compliant USB MIDI device named "Pyramid MIDI USB" (VID `0483`, PID `5730`, bulk endpoints `01` out and `81` in) | documented; code; measured 24 Dec 2026 |
| H7 | Analogue | CV in, gate in, CV out, gate out, ENV out, pedal (one or two switches) | documented |
| H8 | MK1 and MK2 | the MK1's touchpad is flush with the case, the MK2's is recessed | reported |

## Chips

No schematic, and no board was opened, so only what the code addresses is listed.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | USART6 | MIDI A out | `0x40011400` | code |
| C2 | USART3 | MIDI B out and MIDI IN | `0x40004800` | code |
| C3 | USB full speed | the USB MIDI device | `0x50000000` | code; inferred |

The self-test tells the two outputs apart: it sends on C1 while it asks for MIDI IN to be cabled to MIDI A, and on C2 for
MIDI B, and reads both on C2. [code]

The panel scanner hands every control (the 8 menu pads, 27 large pads, 6 push encoders, touchpad and tilt of H5)
to one dispatcher at `0x0802C7E8` as a `(type, code)` pair; the code for each control is tabulated in
[midi-undocumented.md](https://wiki.jamtronix.com/pyramid/midi-undocumented/index.md), "Panel key codes". The display is drawn into the framebuffer at N6. [code]

## Memory map

From the code; the image is linked at `0x08010000`.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| N1 | `0x08000000`–`0x0800FFFF` | boot loader (not in the update file) | inferred |
| N2 | `0x08010000`–`0x0809A8D0` | PyraOS 4.03 | code |
| N3 | `0x0809A8D0`–`0x080DFFFF` | not used by the image | code |
| N4 | `0x080E0000`–`0x080FFFFF` | settings, one 32-bit word each, with the CV calibration among them, then the track defaults | code |
| N5 | `0x10000000` | core-coupled RAM: stack, tracks, the screen buffer | code |
| N6 | `0x1000C7DC` | the screen buffer: 1,024 bytes, by columns, 8 pixels to a byte | code |
| N7 | `0x20000000` | main RAM | code |

## Card faults in stock 4.03

| ID | Fault | What it means | Tag |
|---|---|---|---|
| Z1 | The card driver works out byte addresses in 32 bits (`0x0805CAAC` read, `0x0805CB0E` write) | a sector at 4 GB or beyond is read or written at the start of the card, where the file table is. What counts is where a file lies, not how full the card is; a freshly formatted card starts low | code; emulated |
| Z2 | The wait for the card has no end (`0x0805CACE`, `0x0805CB30`) | a card pulled while it is used hangs the unit until it is switched off | code; emulated |
| Z3 | SAVE looks for errors only when it opens its first file | a write that fails later is not reported | code; emulated |
| Z4 | A failed card read leaves FatFs's one shared buffer marked with the old sector's number | the next write can put the wrong sector's contents on the card: in the emulator, one failed read during a save destroyed a folder's directory | code; emulated |
| Z5 | The driver moves one 512-byte sector a call and ignores the count | matters to patches: never ask FatFs for more than 512 bytes at once | code; emulated |

The boot loader's updater has the 4 GB fault of Z1 too (`0x08002394`), which no change to PyraOS reaches: `PyraOs.bin`
has to lie wholly below 4 GB on the card. [code]

## Sources

Only the 4.03 image and Squarp's documents ([sources.md](https://wiki.jamtronix.com/pyramid/sources/index.md)).
