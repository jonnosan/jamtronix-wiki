# Elektron Octatrack: hardware

The chip and memory facts are other people's, from an MKII, chiefly [mxldyn/octamax](https://github.com/mxldyn/octamax); we have not opened a unit or read an image, and none of them is our finding.

## I/O

All rows: documented (the MKI (DPS-1) manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN OUT L/R | out | 2 × 1/4" TRS | mono balanced (impedance balanced), each | +10 dBu |
| IO2 | CUE OUT L/R | out | 2 × 1/4" TRS | mono balanced (impedance balanced), each | +10 dBu |
| IO3 | INPUT A/B | in | 2 × 1/4" jack | mono unbalanced, each | +8 dBu max, 9 kΩ |
| IO4 | INPUT C/D | in | 2 × 1/4" jack | mono unbalanced, each | as IO3 |
| IO5 | Headphones | out | 1/4" TRS | stereo (unbalanced/balanced not stated) | +15 dBu |
| IO6 | MIDI IN | in | DIN | MIDI | |
| IO7 | MIDI OUT | out | DIN | MIDI | |
| IO8 | MIDI THRU | thru | DIN | MIDI | |
| IO9 | USB | in, out | USB (type not stated) | USB 2.0 connection to a computer | does not power the unit (the documents list other power sources only) |
| IO10 | Compact Flash | in, out | CF card slot | storage | |
| IO11 | 6V DC | in | DC barrel (6 V), 5.5 × 2.5 mm | power | centre positive |

From the MKI (DPS-1) manual; the MKII is not covered.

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

Analogue only at the sockets and converters; machines, effects and mixing are digital. The two processors are reported by others from an MKII; the converters and the wiring between chips are **inferred**.

```mermaid
flowchart LR
  in(["Inputs A/B, C/D"]):::ext --> ad["A/D, 24-bit"]:::conv --> dsp["DSP56xxx"]:::dig
  dsp --> da["D/A, 24-bit"]:::conv --> out(["Main, cue, phones"]):::ext
  cpu["ColdFire CPU"]:::dig <-->|"shared RAM"| dsp
  io(["panel, crossfader, MIDI, USB"]):::ext -.-> cpu
  cf(["Compact Flash"]):::ext <--> cpu
  cpu <--> ram["sample RAM"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the audio engine, stock firmware

One of the eight audio tracks, as Elektron's manual describes it. How the work is split between the ColdFire and the DSP is reported by [mxldyn/octamax](https://github.com/mxldyn/octamax): the ColdFire runs the sequencer and builds a parameter frame for each block, the DSP does the signal work ([BD7](#BD7)).

```mermaid
flowchart LR
  m["machine: Flex, Static, Thru, Neighbor or Pickup"]:::dig --> a["amp: envelope, VOL"]:::dig --> f1["effect 1"]:::dig --> f2["effect 2"]:::dig --> l["track level"]:::dig
  l --> main["main mix, or through master track 8"]:::dig
  l -->|"cued"| cue["cue mix"]:::dig
  lfo["3 LFOs"]:::dig -.-> m & a & f1 & f2
  sc["scenes, crossfader"]:::dig -.-> m & a & f1 & f2
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The track recorders take the inputs or the outputs into recorder buffers that a Flex machine plays (not drawn).

### Logical: modified firmware

Many mods patch a stock OS 1.40C ([boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md)); we have read none. Those below add to the chain above, as their authors describe them. Not all can be combined, and model limits differ.

```mermaid
flowchart LR
  m["added machines: FM, slicing, multi-sample"]:::dig --> fx["added track and bus effects"]:::dig --> mst["added main-out stage"]:::dig --> o(["Main out"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

[AERIA OS](https://github.com/femifleming/aeria-os) is a separate OS written from scratch, and its sound path is not known to us (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Sound source | samples in RAM (Flex) or streamed from the card (Static), the inputs (Thru), the track before (Neighbor), a looper (Pickup) | digital | documented |
| BD2 | Envelope and amplifier | amp page on each track, before the effects | digital | documented |
| BD3 | LFO | three per track | digital | documented |
| BD4 | Effects | two slots per track: filters, EQs, modulation, compressor, lo-fi; the second also delay and reverbs | digital | documented |
| BD5 | Filter | a multimode filter is one of the effects | digital | documented |
| BD6 | Mixing | track level after the effects; track 8 can be a master track | digital | documented |
| BD7 | Chip split | ColdFire: kernel, sequencer, voice commands and a parameter frame per block in a ping-pong buffer in shared RAM; DSP: playback, time-stretch, filters, effects | digital | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| BD8 | Added blocks | FM machine, bus effects, master stage and others | digital, chip not traced | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Freescale ColdFire, 32-bit, big-endian, about 266 MHz, likely an MCF5445x: the firmware drives the on-chip ATA controller that family has | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax), which marks the part as an inference; [markandrus/octemu](https://github.com/markandrus/octemu) emulates an MCF54455, [sambanks/octabam](https://github.com/sambanks/octabam)'s emulator an MCF54454, and [70b185/Aggregat](https://github.com/70b185/Aggregat/blob/master/hardware/devices/octatrack.md) reads MCF54454VR266 or MCF5445AVR266 from board photos, at 264 MHz) |
| H2 | Audio DSP | Freescale DSP56xxx (56300 family): the ColdFire loads its program in 24-bit words; [sambanks/octabam CHIP.md](https://github.com/sambanks/octabam/blob/main/docs/firmware/CHIP.md) names it one dual-core DSP56721 | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax), [sambanks/octabam CHIP.md](https://github.com/sambanks/octabam/blob/main/docs/firmware/CHIP.md)) |
| H3 | Converters | 44.1 kHz, 24-bit | documented |
| H4 | Audio I/O | main and cue outs (balanced 1/4"), headphones, inputs A/B and C/D | documented |
| H5 | Sample RAM | 85.5 MB per project for Flex samples and recorder buffers | documented |
| H6 | Storage | Compact Flash (UDMA, FAT16/32, up to 64 GB); battery-backed RAM for patterns and parts | documented |
| H7 | Display | 128 × 64 pixels | reported ([nordseele/octadraw](https://github.com/nordseele/octadraw)) |
| H8 | Storage bus | Compact Flash through the ColdFire's on-chip ATA controller, by PIO | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | ColdFire | main CPU; on-chip peripherals (MBAR) at `0xFC000000`: ATA host `0xFC0451xx`, interrupt controller `0xFC04C010`, PIT `0xFC080000`; FlexBus chip-selects for the ATA, the DSP and RAM | `0xFC000000` | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| P2 | DSP56xxx | audio DSP; registers at `0x20000000` (control `00`, command and status `04`, ready `08`, 24-bit data `14`, `18`, `1c`); parameter frames in shared RAM at `0x80000000` | `0x20000000`, `0x80000000` | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| R1 | `0x40000000` | SDRAM, code: the main OS loads at `0x40000400` (1,112,560 bytes in 1.40C) | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R2 | `0x80000000` | fast shared RAM: voice state, kernel task blocks, the DSP's ping-pong parameter frames (`0x800000e0`) | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R3 | `0x20000000` | DSP registers ([P2](#P2)) | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R4 | `0xFC000000` | ColdFire MBAR ([P1](#P1)) | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R5 | `0x46000000` | SDRAM, data and application objects | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R6 | `0x90000000` | ATA task-file registers (Compact Flash), on FlexBus | reported ([mxldyn/octamax ARCHITECTURE.md](https://github.com/mxldyn/octamax/blob/main/ARCHITECTURE.md)) |
| R7 | `0x100b0000` | small globals (current track `0x100b14cc`) in a separate small RAM | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax)) |

All from an MKII; the MKI board is not confirmed to match. Free memory ("caves") used by mods is mapped in
[nordseele/octalab](https://github.com/nordseele/octalab) (reported).

## Sources

No schematic or service manual is public that we found ([sources.md](https://wiki.jamtronix.com/octatrack/sources/index.md)).
