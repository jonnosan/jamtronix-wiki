# MOTU 828mk3: hardware

From a published teardown and the Linux driver. No schematic or service manual was found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI |  |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI |  |
| IO3 | Word clock | in | BNC | word clock | a word clock output is not stated |
| IO4 | S/PDIF coax | in | not stated | S/PDIF digital audio | output not stated |
| IO5 | AES/EBU | in | XLR | AES/EBU digital audio | output not stated |
| IO6 | Optical A, B | in / out | 2 optical ports (type not stated) | optical digital audio, ADAT or not |  |
| IO7 | FireWire | in / out | FireWire (type not stated) | audio, MIDI and control to a computer |  |
| IO8 | USB | in / out | not stated | USB 2.0 to a computer | whether it can power the unit: not stated; Hybrid only |
| IO9 | Analogue audio | — | not stated | not stated | not covered by the sources used |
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

The digital chips are from a published [teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html). How they are connected, and everything about the analogue side and converters, is inferred.

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages"]:::ana <--> cv["converters, not identified"]:::conv <--> fpga["FPGA, Spartan-3E"]:::dig
  d(["S/PDIF, AES/EBU, optical, word clock"]):::ext <--> fpga
  fpga <--> dsp["DSP, TMS320C6722"]:::dig
  fpga <--> phy["FireWire PHY, TSB41AB2"]:::dig <--> fw(["FireWire"]):::ext
  fpga <--> u["USB 2.0 interface, not identified"]:::dig <--> usb(["USB, Hybrid only"]):::ext
  cpu["ARM7, AT91SAM7S256"]:::dig -.-> fpga & dsp
  fl["serial flash, 2 MB"]:::dig -.-> cpu
  pan(["front panel"]):::ext -.-> cpu
  midi(["MIDI IN, OUT"]):::ext <-.-> fpga
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The program has not been read, so it is one box. The [Linux control tools](https://github.com/alsa-project/snd-firewire-ctl-services) describe a mixer with effects, controlled by the computer.

```mermaid
flowchart LR
  in["inputs and computer playback"]:::dig --> dsp["mixer and effects, program not read"]:::dig --> out["outputs and computer"]:::dig
  c["panel, computer"]:::dig -.-> dsp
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
| BB2 | Mixer and effects | set from the computer over a command protocol | digital, DSP | reported ([snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services)) |
| BB3 | Audio transport | FireWire, or USB 2.0 on the Hybrid | digital | reported (kernel source and teardown) |
| BB4 | Clock | internal, word clock, S/PDIF, AES/EBU or optical | digital | reported (kernel source) |
| BB5 | Envelopes, LFOs, oscillators | none known | — | inferred |
| BB6 | Conversion | parts not identified | converter | inferred |
| BB7 | Input and output stages | not traced | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Versions | FireWire only (model ID `0x000015`) and Hybrid, FireWire or USB 2.0 (model ID `0x000035`); vendor OUI `0x0001F2` | reported (kernel source) |
| H2 | MIDI | one IN, one OUT (DIN) | documented (user guide) |
| H3 | Clock sources the driver knows | internal, word clock (BNC), S/PDIF (coax), AES/EBU (XLR), the two optical ports, and one more source the driver names SPH | reported (kernel source) |
| H4 | Audio channels in the stream | to the computer 18, 18, 14 data chunks at the three rate bands; from the computer 14, 14, 10 (the Hybrid pads the last to 14) | reported (kernel source) |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Xilinx Spartan-3E XC3S500E | FPGA | reported ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) |
| C2 | TI TMS320C6722 | floating-point DSP (mixer, effects) | reported (teardown) |
| C3 | Atmel AT91SAM7S256 | ARM7 microcontroller, 256 KB flash | reported (teardown) |
| C4 | Atmel AT45DB161 | 2 MB serial flash; most of the firmware is held here | reported (teardown) |
| C5 | TI TSB41AB2 | FireWire PHY | reported (teardown) |
| C6 | a USB header on the board | enumerates as a USB 1.1 device; purpose unknown | reported (teardown) |

## Memory map

The internal memory map is not known. The device's FireWire register space, as far as the Linux driver uses it:

| ID | Offset | Contents | Tag |
|---|---|---|---|
| A1 | `0x0B14` | clock status: bits 8–15 the rate index, bits 0–7 the source | reported (kernel source) |
| A2 | `0x0C94` | optical ports: input and output enable for ports A and B, and ADAT or not | reported (kernel source) |

[snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) documents many more
registers and the command-DSP messages; they are not repeated here.

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md).
