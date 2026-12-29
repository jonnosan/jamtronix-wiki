# MOTU 828x: hardware

From an initial off-line read of the v1.03 firmware update file, and — for the parts the firmware carries over
unchanged — the [828mk3](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md) read and its [teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html).
No schematic, service manual or teardown of the 828x itself was found, and no unit was examined. The audio
connectors are MOTU's published figures, reported; the host ports and MIDI are also seen in the firmware.

## I/O

All rows: reported (MOTU's published figures); the host ports and MIDI also code, unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO3 | Thunderbolt | in / out | Thunderbolt | audio and control to a computer | replaces the mk3's FireWire |
| IO4 | USB | in / out | USB 2.0 | audio and control to a computer | whether it can power the unit: not stated |
| IO5 | Mic / guitar inputs | in | 2 × XLR / 1/4" combo | mic or instrument | front |
| IO6 | Analogue line inputs | in | 1/4" TRS | line, balanced | rear |
| IO7 | Analogue line outputs | out | 1/4" TRS | line, balanced | rear |
| IO8 | Main outputs | out | 2 × XLR | analogue | level on the front panel |
| IO9 | Phones | out | jack | stereo headphones | front |
| IO10 | S/PDIF coax | in / out | 2 × RCA | S/PDIF digital audio | |
| IO11 | Optical A, B | in / out | 2 optical sets, TOSLINK | ADAT or S/PDIF | |
| IO12 | Word clock | in / out | BNC | word clock | |
| IO13 | Power | in | not stated | not stated | polarity not stated |

MOTU's figure for the 828x is 28 in / 30 out at 44.1–48 kHz, up to 192 kHz [reported: [CDM](https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/), [SonicState](https://sonicstate.com/news/2014/01/22/new-motu-828x-interface-with-thunderbolt-/)].
The exact analogue channel count and the connector details were not confirmed against a MOTU user guide for this
write-up; see [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) for the line in context.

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

The control program and the chip identities are read from the firmware (the FPGA from its bitstream's IDCODE, the
DSP from its byte-identical image). The audio wiring, the analogue stages and the converters are inferred from the
mk3; the Thunderbolt controller is an external part not named in the image.

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages: mic preamp gain PGA2500, volume CS3308"]:::ana <--> cv["converters, not identified"]:::conv <--> fpga["FPGA, Spartan-6 XC6SLX45T"]:::dig
  d(["S/PDIF, optical, word clock"]):::ext <--> fpga
  fpga <--> dsp["DSP, TMS320C6722"]:::dig
  ram["external RAM, part not identified"]:::dig <--> dsp
  fpga <-. "PCIe" .-> tb["Thunderbolt controller, not identified"]:::dig <--> tbp(["Thunderbolt"]):::ext
  fpga <--> u["USB 2.0 transceiver, not identified"]:::dig <--> usb(["USB"]):::ext
  midi(["MIDI IN, OUT"]):::ext <-.-> fpga
  cpu["ARM7, AT91SAM7S256"]:::dig -. "SPI registers" .-> fpga
  cpu -. "boot and parameters" .-> dsp
  fl["serial flash, AT45-class"]:::dig -.-> cpu
  cpu -. "I2C" .-> an
  pan(["front panel and LCD"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the FPGA and DSP, stock firmware

The DSP program is the mk3 Hybrid's, byte for byte, so the mixer and effects are the same; the order of blocks
inside the DSP and FPGA is inferred from the mk3's panel menus. The FPGA design itself (now Spartan-6) was not
decoded.

```mermaid
flowchart LR
  in["mic, line, S/PDIF, ADAT inputs"]:::dig --> strip["per input: EQ and dynamics"]:::dig --> mix["8 mixes: fader, pan, mute, solo"]:::dig
  pc["computer playback"]:::dig --> route["output assignment"]:::dig
  mix --> route --> out["analogue, digital and phones outputs"]:::dig
  mix <--> rev["reverb"]:::dig
  in --> toPC["streams to the computer"]:::dig
  c["front panel, computer"]:::dig -.-> mix & route
  midiin(["MIDI IN"]):::ext -. "thru when standalone" .-> midiout(["MIDI OUT"]):::ext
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
| BB1 | Sound source | none: it passes and mixes audio | — | inferred |
| BB2 | Mixer | eight mixes; the control processor sends their settings to the DSP as numbered parameters, as on the mk3 | digital, DSP | code (the link); inferred (the arithmetic) |
| BB3 | Effects | EQ, compressor, leveler, limiter, reverb — the mk3's set; the DSP program is the same file | digital, DSP | code (same image); code (menu names) |
| BB4 | Output assignment | chosen on the panel or computer | digital, FPGA | inferred |
| BB5 | Audio transport | Thunderbolt (via the FPGA's hard PCIe block and GTP transceivers) or USB 2.0; one FPGA configuration, not the mk3 Hybrid's two | digital, FPGA | code (one config); inferred (the PCIe route) |
| BB6 | Clock | internal, word clock, S/PDIF, optical | digital | inferred (carried from the mk3) |
| BB7 | MIDI | DIN bytes pass through the FPGA; the ARM only sends | digital, FPGA | code (send); inferred (the path) |
| BB8 | Conversion | parts not identified | converter | inferred |
| BB9 | Input and output stages | digitally set mic gain and analogue volume | analogue | inferred (chip names in the firmware) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Control processor | Atmel AT91SAM7S256 (ARM7TDMI); application linked at `0x4000`, SRAM at `0x200000`, peripherals at `0xFFFA0000` — the mk3's map | code (the map); reported (the part, from the mk3 teardown) |
| H2 | DSP | TI TMS320C6722 floating-point DSP; its program is byte-identical to the 828mk3 Hybrid's | code (same image); reported (the part, mk3 teardown) |
| H3 | FPGA | Xilinx Spartan-6 XC6SLX45T (IDCODE `0x04024093`); audio interfaces, MIDI, the register file for the ARM, and the Thunderbolt PCIe endpoint | code (IDCODE); inferred (roles) |
| H4 | MIDI | one IN, one OUT (DIN); transmit-only from the control processor | code; inferred (direction) |
| H5 | Host connection | Thunderbolt and USB 2.0; no FireWire | code; inferred |
| H6 | Audio channels | 28 in / 30 out (MOTU), up to 192 kHz | reported ([CDM](https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/)) |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Xilinx Spartan-6 XC6SLX45T | FPGA: audio interfaces, MIDI, the ARM's register file, and (inferred) the Thunderbolt PCIe endpoint via the "T" part's hard PCIe block and GTP transceivers | code (IDCODE `0x04024093` read from the bitstream); inferred (roles) |
| C2 | TI TMS320C6722 | floating-point DSP (mixer, effects), booted by the ARM with a TI boot script | code (DSP image byte-identical to the mk3 Hybrid → same part); reported (the part, mk3 teardown) |
| C3 | Atmel AT91SAM7S256 | ARM7 microcontroller: panel, presets, boot of FPGA and DSP | code (same link map and peripheral base as the mk3); reported (the part, mk3 teardown) |
| C4 | serial flash, AT45-series DataFlash (density not confirmed) | holds the FPGA and DSP images and settings; addressed by page in the update file | code (the page addressing); inferred (the exact density; the page positions run higher than the mk3's) |
| C5 | Thunderbolt controller (external, not in the firmware image) | the Thunderbolt port | inferred (from the "ThunderBolt" strings and the Spartan-6's PCIe block); not identified |
| C6 | TI PGA2500, Cirrus CS3308 | mic preamp with digital gain; 8-channel analogue volume | code ("PGA2500 prefs" string); inferred (CS3308, carried from the mk3) |

No FireWire PHY is implied by the image: there is a single FPGA configuration and the transport strings are USB and
Thunderbolt, with no FireWire transport manager in the ARM code (a leftover identity string aside) [code; inferred].

## Memory map

Internal areas, from the v1.03 firmware. The ARM map is the mk3's; the DSP addresses are the mk3's because the DSP
image is the same file.

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | ARM flash, below `0x4000` | boot loader (not in the update file) | code; inferred (loader) |
| M2 | ARM flash from `0x4000` | application (245,756-byte image) | code |
| M3 | ARM `0x200000` | SRAM | code |
| M4 | ARM `0xFFFA0000` | peripheral base | code |
| M5 | DSP `0x10000000` | internal RAM | code (carried from the mk3) |
| M6 | DSP `0x80000000`–`0x80128820` | external RAM (SDRAM); AIS boot entry at the top | code; inferred (type) |
| M7 | serial flash, page `0x5F1` | FPGA bitstream | code |
| M8 | serial flash, page `0x0BE1` | DSP program, compressed | code |

The ARM's FPGA register file over SPI carries the MIDI registers at the same numbers as the mk3: `0x74` the
transmit byte (written), `0x75`/`0x76` activity and status (read), `0x77`. The full Spartan-6 register decode was
not traced [code (the numbers); inferred (the roles, from the mk3)].

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md).
