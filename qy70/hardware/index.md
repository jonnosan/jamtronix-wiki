# Yamaha QY70: hardware

No full schematic was held, only the service manual's drawing of the main ROM socket ([X2](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#X2)). The CPU and memory map are read from the Ver 1.10 main-CPU ROM; the chip list and the
bus/port roles are corroborated by a [reported service-manual parts list](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) and by [MAME's port map](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (both built from
the service manual). Chip markings and board positions were read from photos of one opened unit [measured 24 Dec 2026]; nothing on
it was traced or probed.

## I/O

All rows: documented (QY70 owner's manual: rear panel and connections), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LINE OUT/PHONES | out | stereo mini jack | analogue audio, stereo; balanced or not: not stated | the only audio output |
| IO2 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO3 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO4 | TO HOST | in, out | 8-pin mini-DIN | serial MIDI to a computer | HOST SELECT switch sets the mode |
| IO5 | DC IN | in | DC barrel, voltage not stated | power | centre positive; owner's manual: Yamaha PA-3B; disconnects the batteries (a unit runs on a 12 V DC, centre-positive supply, measured 17 Dec 2026) |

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

All digital up to the DAC; no audio input. Chips from the service-manual parts list and one opened unit; the links between them were not traced on the board.

```mermaid
flowchart LR
  io(["keys, MIDI IN, TO HOST"]):::ext -.-> main["main CPU, H8/3002"]:::dig
  rom["ROM 2 MB, SRAM"]:::dig -.-> main
  main -.-> lcd["LCD controller, display"]:::dig
  main -.->|"MIDI messages"| sub["sub CPU, H8/3002, own ROM"]:::dig -.-> swp["SWP00 tone generator"]:::dig
  wave["wave ROM, 32 Mbit"]:::dig --> swp
  swp <--> dram["effects DRAM"]:::dig
  swp --> dac["18-bit DAC"]:::conv --> op["output stage"]:::ana --> out(["Line out, phones"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The main CPU also sends MIDI out (not drawn).

### Logical: inside the SWP00, stock firmware

One note and the three effects, as the XG parameters in Yamaha's manuals describe them. The sub CPU's program, which drives the chip, has not been read.

```mermaid
flowchart LR
  w["wave from ROM, pitch"]:::dig --> f["low-pass filter"]:::dig --> a["amp, pan"]:::dig --> dry["mix"]:::dig --> o["to the DAC"]:::dig
  a -->|"sends"| rv["reverb"]:::dig --> dry
  a --> cho["chorus"]:::dig --> dry
  a --> v["variation: system send or insertion"]:::dig --> dry
  m["EGs, vibrato LFO"]:::dig -.-> w & f & a
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

As an insertion effect the variation block sits in one part's path, not on a send. Sends between the effects are not drawn.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Sound source | PCM samples (AWM2) from the wave ROM, 32 notes | digital, SWP00 | reported; documented |
| BD2 | Filter | low-pass with cutoff and resonance per part | digital, SWP00 | documented (XG parameters); inferred (the chip's block) |
| BD3 | Envelopes and LFO | envelope and vibrato settings per part | digital, SWP00 and sub CPU | documented (XG parameters); inferred (which chip) |
| BD4 | Amplifier and pan | level, pan and three effect sends per part | digital, SWP00 | documented |
| BD5 | Effects | reverb, chorus and a variation effect | digital, SWP00 with its DRAM | documented; reported |
| BD6 | Sequencer | notes and controllers passed to the sub CPU as MIDI messages | digital, main and sub CPU | code |
| BD7 | Conversion | 18-bit DAC | converter | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Hitachi **HD6413002FP16 = H8/3002** (H8/300H core, 24-bit advanced mode), **10.0 MHz**; drives the panel, LCD, MIDI and sequencer; runs Hitachi's **HI8-3H** real-time kernel (the image carries the string `HI8-3H V2.1 (c) Hitachi, Ltd. 1995.`) | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code (clock agrees with the serial divisor and the on-chip I/O layout; kernel string read) |
| H2 | Sub CPU | a second **HD6413002FP16 (H8/3002) at 12.0 MHz**, with its own 8 Mbit ROM and SRAM; it drives the tone generator and is spoken to by the main CPU over a handshaking port. Its firmware is a separate ROM, not studied here | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| H3 | Tone generator | Yamaha **SWP00** (`TC203C060AF-001`, 33.8688 MHz) — the same AWM2 + effects engine family as the MU50 — with an 18-bit NEC DAC | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| H4 | Polyphony / parts | 32-note polyphony; 16-part XG multi-timbral; 519 normal voices and 20 drum kits (from the voice tables in ROM and the XG set) | documented; code (voice/kit name tables in ROM) |
| H5 | Memory | 2 MB main mask ROM, in a socket; 8 Mbit sub-CPU ROM; 32 Mbit wave ROM; one 128 KB and three 32 KB SRAMs; 1 Mbit effects DRAM; H8/3002 on-chip RAM/I-O (see the map) | code; measured 24 Dec 2026 (the chips and the socket); reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) (ROM and DRAM sizes) |
| H6 | Power / backup | runs on six AA cells or a Yamaha adaptor (PA-3B in the owner's manual, PA-3C in the service manual); a **CR2032** backup cell holds user memory (the firmware warns when it is low). The cell sits in a holder on the main board, so changing it needs no soldering | documented (PA-3B); reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code (the warning string); measured 24 Dec 2026 (the cell and its holder) |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | HD6413002FP16 (H8/3002), 10 MHz | main CPU (this ROM): panel, LCD, MIDI, sequencer | on-chip I/O at `0xFFF000`–`0xFFFFFF` | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)); code |
| C2 | HD6413002FP16 (H8/3002), 12 MHz | sub CPU: tone-generator controller | reached through the sub-CPU port at `0x400000` | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C3 | Yamaha SWP00 (`TC203C060AF-001`), 33.8688 MHz; by this part number the **SWP00M**, a 3.3 V version of the SWP00 in the CS1x and MU50 (`TC170C120SF-003`) | AWM2 tone generator + effects, driven by the sub CPU | — | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); the version: [dtech.lv, Yamaha chips](https://www.dtech.lv/techarticles_yamaha_chips.html)) |
| C4 | main mask ROM `XT34410` (`341MV030`), 2 MB / 16 Mbit | main-CPU program + XG voice/drum-kit name tables + sequencer/arranger data | `0x000000`–`0x1FFFFF` | code |
| C5 | sub-CPU ROM `XT650A0`, 8 Mbit | sub-CPU firmware (not available to read) | sub-CPU bus | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C6 | wave ROM `XT346A00`, 32 Mbit | the SWP00's PCM samples — **not** in the 2 MB main image | SWP00 bus | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C7 | SRAM `HM628128`, 128 KB | user songs / patterns / phrases | `0x200000`–`0x21FFFF` | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| C8 | SRAM `M5M5256`, 32 KB | work area and saved settings (battery-backed) | `0x600000`–`0x607FFF` | code |
| C9 | Toshiba **T6963C** graphic LCD controller | the display | `0x440000` / `0x440001` | code (access pattern); reported (part from [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) / [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |

## Main board

The board is marked `YAMAHA XS970`. Markings are as read on one unit with 1997 date codes; another build may carry other makers' parts.

| ID | Position | Marking | What it is | Tag |
|---|---|---|---|---|
| B1 | 42-pin DIP, **in a socket** | Macronix, `XT34410` | main program ROM (C4). It lifts out without soldering | measured 24 Dec 2026 |
| B2 | IC13 | `HD6413002FP16` | main CPU (C1); the crystal beside it, X2, is marked `D100` (10 MHz) | measured 24 Dec 2026; inferred (which CPU, from the crystal) |
| B3 | IC21 | `HD6413002FP16` | sub CPU (C2); the crystal beside it, X3, is marked `D120` (12 MHz) | measured 24 Dec 2026; inferred (which CPU, from the crystal) |
| B4 | IC20, 44-pin surface mount | `XT650A0`, `M538022E-09` | sub-CPU ROM (C5), soldered | measured 24 Dec 2026 |
| B5 | IC22 | `XS724A0`, `203C060F001` | tone generator (C3); the crystal beside it, X4, is marked `D338` (33.8 MHz) | measured 24 Dec 2026 |
| B6 | IC24, 44-pin surface mount | `XT346A0-339` | wave ROM (C6), soldered | measured 24 Dec 2026 |
| B7 | IC23 | Sharp `LH64256BK-70` | effects DRAM; the service manual's list has `LH64256CK-70` (reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/))) | measured 24 Dec 2026 |
| B8 | IC10 | Toshiba, partly hidden by wiring | LCD controller (C9) | measured 24 Dec 2026; inferred (that it is the T6963C) |
| B9 | IC7, underside | Hitachi `HM628128BLFP-7SL` | the 128 KB user-memory SRAM (C7) | measured 24 Dec 2026 |
| B10 | IC6, IC11 and IC19, underside | Mitsubishi `M5M5256DFP-70LL`, all three | 32 KB SRAMs. By position: IC6 the main CPU's (C8), IC19 the sub CPU's, IC11 the LCD controller's display memory. The service manual's list, as published, has only the first two | measured 24 Dec 2026; inferred (which is whose) |
| B11 | IC2, underside | reads as `MC34051`, faint | a line driver and receiver by the TO HOST socket, so probably that port's | measured 24 Dec 2026; inferred (its job) |
| B12 | IC4, IC9, IC14, IC15, IC16, IC17 | `HC14`, `HC139`, `32` (prefix not clear), `HC74`, `HC74`, `HC245` | logic; IC4 is at the MIDI and TO HOST end, its job not traced | measured 24 Dec 2026 |
| B13 | IC26, IC30 | JRC `4556A`; IC30 (8 pins) not legible | audio op-amp (IC26) | measured 24 Dec 2026; inferred (IC30's job is not known) |
| B14 | links under the board | 8 wires (1 yellow, 7 blue) from CN2; a white flat ribbon | behind a metal shield plate: the wires go to what is probably the LCD module, the ribbon to the panel board (blue stripe up at that end) | measured 24 Dec 2026; inferred (where the wires go) |

## Memory map

The main CPU's map, found by reading the Ver 1.10 program and cross-checked against [MAME's port map](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (which was
written from the service manual).

| ID | Range or address | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x1FFFFF` | the 2 MB main mask ROM (`XT34410`). Program roughly `0x000100`–`0x0D6000`; above that the XG voice/drum-kit name tables and the sequencer/arranger data. (PCM lives in the wave ROM, not here) | code |
| A2 | `0x200000`–`0x21FFFF` | external SRAM, 128 KB: user songs / patterns / phrases. Cleared and re-initialised at boot when the RAM magic is absent | code; reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| A3 | `0x400000` | **sub-CPU port**: the main CPU polls port B (`0xFFFFD6`) for the sub-CPU's ready (SBSY) line, then writes a command/data byte here — the path to the sub CPU, and so to the SWP00 | code (access); role reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) / [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| A4 | `0x440000` / `0x440001` | **T6963C graphic LCD**: a byte is written to `0x440000` after waiting for `0x440001` bits 0–1 = `11` (the T6963C STA0/STA1 ready flags) | code (access); part reported |
| A5 | `0x480000` | **front-panel key-matrix read latch** (8 rows). Columns are strobed active-low on port A (DDR `0xFFFFD1`, data `0xFFFFD3`); the rows read back here | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| A6 | `0x600000`–`0x607FFF` | external SRAM, 32 KB (battery-backed): work area and saved settings. Holds the init magic `0x51593758` = ASCII **"QY7X"** at `0x604404`; a valid magic means user memory survived power-off. The test-entry flag (see the undocumented MIDI notes) sits here at `0x600ee1` | code |
| A7 | `0xFFF000`–`0xFFFFFF` | H8/3002 on-chip RAM and I/O: ports, two serial channels (SCI0/SCI1), timers, A/D, DMA, interrupt controller | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |

The A/D converter is used for inputs, not audio: channel 0 reads the main-battery voltage, channel 2 reads the
**HOST SELECT** switch position, and channel 4 reads the backup-battery voltage [reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) / [service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/))].

MIDI OUT and one MIDI IN path are on the main CPU's serial channel SCI0; the other MIDI IN path and the TO HOST
port are on SCI1. DIN MIDI is 31250 baud (SCI0's rate divisor is fixed at that); SCI1's divisor is one of two
values — 31250 or roughly 38400 — chosen by the HOST SELECT position [code; port routing reported].

## The link between the two CPUs

Read from the main CPU's code; the start-up and test-mode traffic was also seen by running the ROM in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp), which has no sub CPU.
**None of this has been watched on a unit.**

| ID | Point | Detail | Tag |
|---|---|---|---|
| K1 | Direction | the main CPU writes bytes to `0x400000`, waiting before each for port B bit 5 (busy) to go low. Nothing in its code reads that port. Whether the hardware could answer there is not known | code |
| K2 | The way back | two status lines on port B, bits 6 and 7, read only after the first three messages in K4 | code |
| K3 | Language | MIDI messages: notes, controllers, program changes and XG SysEx (`F0 43 10 4C …`). Channel messages carry one extra last byte, mostly `00` or `02`, which tells parts 1 to 16 from the parts above them where incoming MIDI is passed on | code |
| K4 | Test messages | `B0 75 00 00` version; `B0 75 01 00` pass or fail, sent in test 01 after the main CPU's own RAM test; `B0 75 02 00` pass or fail, test 10 (WAVE ROM); `B0 76 7F 00` and `B0 76 00 00`, `B0 77 7F 00` and `B0 77 00 00`: on and off for tests 11 and 12, the 1 kHz tones. Both status lines low means pass | code; inferred (that `75 01` is the sub CPU's RAM check, and which tests use `76` and `77`) |
| K5 | Sub-CPU version | the main CPU prints `1.`, the status lines' value (0 to 3), then `0`. So test mode can show 1.00, 1.10, 1.20 or 1.30 | code |
| K6 | Model `4B` | one SysEx message at start-up, `F0 43 10 4B 01`, 83 data bytes, `F7`, built from the saved settings in work RAM. This model number is not in the List Book | code |
| K7 | SysEx from outside | four kinds are passed on: XG (`4C`), GM System On, master volume and master tuning. Anything else stops at the main CPU | code |
| K8 | Reading the other ROMs | no message asks the sub CPU for memory contents, so the main CPU offers no known way to read the sub-CPU ROM or the wave ROM. The sub CPU may know messages the main CPU never sends | code; inferred |

## Sources

No schematic held. The Main board table is from photos of one unit. The chip list is reported from [Paul Drongowski's service-manual write-up](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/); the port roles are
cross-checked against [MAME's QY70 driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp). Details in [sources.md](https://wiki.jamtronix.com/qy70/sources/index.md).
