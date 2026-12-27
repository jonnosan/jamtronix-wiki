# MOTU 828mk3: hardware

From MOTU's user guide, a published teardown, the Linux driver and a reading of the Hybrid's v1.01 firmware. No
schematic or service manual was found.

## I/O

The FireWire 828mk3's connectors, from MOTU's user guide (a third-party copy: [user guide, rear panel](https://www.manualslib.com/manual/454634/Motu-828mk3.html?page=10),
[front panel](https://www.manualslib.com/manual/454634/Motu-828mk3.html?page=12)); the Hybrid adds USB. MOTU's
announced list for the Hybrid, as [CDM](https://cdm.link/28-ins-30-outs-loads-of-features-as-motus-828-meets-firewire-and-usb2/)
reports it, agrees on the analogue and digital audio [documented; reported].

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO3 | Word clock in, out | in / out | BNC | word clock | |
| IO4 | S/PDIF coax | in / out | 2 × RCA | S/PDIF digital audio | |
| IO6 | Optical A, B | in / out | 2 optical sets, TOSLINK | ADAT or S/PDIF | |
| IO7 | FireWire | in / out | 2 × FireWire | audio, MIDI and control to a computer | |
| IO8 | USB | in / out | not stated | USB 2.0 to a computer | whether it can power the unit: not stated; Hybrid only |
| IO9 | Analogue inputs 1–8 | in | 8 × 1/4" TRS | line, balanced, +4 dBu | rear |
| IO11 | Analogue outputs 1–8 | out | 8 × 1/4" TRS | line, balanced, +4 dBu | rear |
| IO12 | Main outputs | out | 2 × XLR | analogue | level on the front panel |
| IO13 | Mic / guitar inputs | in | 2 × XLR / 1/4" combo | mic or instrument | front |
| IO14 | Mic / guitar sends | out | 2 × 1/4" TRS | analogue | rear |
| IO15 | SMPTE | in / out | 1/4" TRS | analogue time code | |
| IO16 | Phones | out | 2 jacks | stereo headphones | front, each with a level knob |
| IO17 | Foot switch | in | 1/4" | punch in/out pedal | |
| IO10 | Power | in | not stated | not stated | |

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

Chips are from a published [teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html); the
control links are read from the firmware. The audio wiring, analogue stages and converters are inferred.

```mermaid
flowchart LR
  a(["analogue inputs and outputs"]):::ext <--> an["analogue stages: mic preamp gain PGA2500, volume CS3308"]:::ana <--> cv["converters, not identified"]:::conv <--> fpga["FPGA, XC3S500E"]:::dig
  d(["S/PDIF, optical, word clock"]):::ext <--> fpga
  fpga <--> dsp["DSP, TMS320C6722"]:::dig
  ram["external RAM, part not identified"]:::dig <--> dsp
  fpga <--> phy["FireWire PHY, TSB41AB2"]:::dig <--> fw(["FireWire"]):::ext
  fpga <--> u["USB 2.0 transceiver, not identified"]:::dig <--> usb(["USB"]):::ext
  midi(["MIDI IN, OUT"]):::ext <-.-> fpga
  cpu["ARM7, AT91SAM7S256"]:::dig -. "SPI registers" .-> fpga
  cpu -. "boot and parameters" .-> dsp
  fl["serial flash, AT45DB161"]:::dig -.-> cpu
  cpu -. "I2C" .-> an
  pan(["front panel and LCD"]):::ext <-.-> cpu
  hdr(["internal USB header"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the FPGA and DSP, stock firmware

The control program has been read, and the two FPGA bitstreams have since been decoded off line with an open-source
Spartan-3E bit database (what that showed about MIDI is in [undocumented MIDI](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md)); the DSP program
has not, so the order of blocks inside it is inferred from the panel menus.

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
| BB2 | Mixer | eight mixes; the control processor sends their settings to the DSP as numbered parameters | digital, DSP | code (the link); inferred (the arithmetic) |
| BB3 | Effects | EQ with high and low pass, compressor, leveler, limiter, reverb | digital, DSP | code (menu names) |
| BB4 | Output assignment | chosen on the panel or computer | digital, FPGA | inferred |
| BB5 | Audio transport | FireWire or USB 2.0; the FPGA is loaded with a different design for each | digital, FPGA | code |
| BB6 | Clock | internal, FireWire, word clock, S/PDIF, ADAT or TosLink | digital | code (menu names) |
| BB7 | MIDI | DIN bytes pass through the FPGA | digital, FPGA | code |
| BB8 | Conversion | parts not identified | converter | inferred |
| BB9 | Input and output stages | digitally set mic gain and analogue volume | analogue | inferred (chip names in the firmware) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Versions | FireWire only (model ID `0x000015`) and Hybrid, FireWire or USB 2.0 (model ID `0x000035`); vendor OUI `0x0001F2` | reported (kernel source) |
| H2 | MIDI | one IN, one OUT (DIN) | documented (user guide) |
| H3 | Clock sources | internal, word clock (BNC), S/PDIF (coax), the two optical ports, and one the Linux driver names SPH. The driver's table, shared with other MOTU models, also has AES/EBU (XLR); the 828mk3 guide lists no AES/EBU connector and the firmware names none | reported (kernel source); documented (rear panel); code; inferred |
| H4 | Audio channels in the stream | to the computer 18, 18, 14 data chunks at the three rate bands; from the computer 14, 14, 10 (the Hybrid pads the last to 14) | reported (kernel source) |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Xilinx Spartan-3E XC3S500E | FPGA: audio interfaces, MIDI, registers for the control processor; one configuration for FireWire, one for USB | reported (teardown); code (the bitstream's ID); inferred (roles) |
| C2 | TI TMS320C6722 | floating-point DSP (mixer, effects), booted by the ARM with a TI boot script | reported (teardown); code (the boot) |
| C3 | Atmel AT91SAM7S256 | ARM7 microcontroller: panel, presets, boot of FPGA and DSP; 256 KB flash, the first 16 KB a boot loader | reported (teardown); code |
| C4 | Atmel AT45DB161 | 2 MB serial flash: FPGA and DSP images, saved settings | reported (teardown); code (page use) |
| C5 | TI TSB41AB2 | FireWire PHY | reported (teardown) |
| C6 | a USB header on the board | the ARM's own USB port: a HID device `07FD:0003` | reported (teardown); code |
| C7 | external RAM, not identified | DSP program and data (over 1 MB used) | inferred (load addresses) |
| C8 | Cirrus CS3308 | 8-channel analogue volume | code (driver name) |
| C9 | TI PGA2500 | mic preamp with digital gain | inferred (a menu title in the firmware) |

## Memory map

Internal areas, from the v1.01 firmware:

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | ARM flash, below `0x4000` | boot loader (not in the update file) | code; inferred (loader) |
| M2 | ARM flash from `0x4000` | application | code |
| M3 | ARM `0x200000` | RAM | code |
| M4 | DSP `0x10000000` | internal RAM | code |
| M5 | DSP `0x80000000`–`0x80128820` | external RAM (SDRAM) | code; inferred (type) |
| M6 | serial flash, pages `0x227` and `0x44D` | FPGA bitstreams for FireWire and USB (528-byte pages) | code |
| M7 | serial flash, page `0x673` | DSP program, compressed | code |

The device's FireWire register space, as far as the Linux driver uses it:

| ID | Offset | Contents | Tag |
|---|---|---|---|
| A1 | `0x0B14` | clock status: bits 8–15 the rate index, bits 0–7 the source | reported (kernel source) |
| A2 | `0x0C94` | optical ports: input and output enable for ports A and B, and ADAT or not | reported (kernel source) |

[snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) documents many more
registers and the command-DSP messages; they are not repeated here.

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md).
