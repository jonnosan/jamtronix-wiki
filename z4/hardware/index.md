# Akai Z4 and Z8: hardware

From the Z4/Z8 User Guide version 1.0 ([Internet Archive](https://archive.org/details/manual_Z8_UG_AKAI_EN)) and the
[Sound On Sound review](https://www.soundonsound.com/reviews/akai-z8). No schematic or service manual was read.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | REC IN L, R | in | two 1/4-inch TRS | mono balanced each | documented |
| IO2 | STEREO OUT L, R | out | two 1/4-inch TRS | mono balanced each, +6 dBm | documented |
| IO3 | Assignable outs 1–8 | out | eight 1/4-inch TRS | mono balanced each | the IB-48P board (documented) |
| IO4 | Headphones | out | 1/4-inch TRS | stereo | 60 mW into 32 ohms (documented) |
| IO5 | DIGITAL I/O IN, OUT | in, out | phono | S/PDIF; the output carries MAIN OUT | an option on the Z4 (IB-4D) (documented) |
| IO6 | WORDCLOCK IN | in | BNC | word clock, with a terminator switch | an option on the Z4 (documented) |
| IO7 | ADAT IN, OUT | in, out | optical | 2 in, 8 out | the IB-4ADT board; not with the IB-48P (documented) |
| IO8 | MIDI IN A, B | in | 5-pin DIN | MIDI, 32 channels | documented |
| IO9 | MIDI OUT/THRU A, B | out | 5-pin DIN | MIDI out or thru | documented |
| IO10 | SCSI | both | 50-pin high-density | SCSI; the sampler's ID is 6 by default | documented |
| IO11 | USB host (front) | both | USB A | USB 1.1: floppy, hard disk, CD-ROM, removable drives, a keyboard | documented |
| IO12 | USB slave (rear) | both | USB B | USB 1.1 to a computer running ak.Sys; it does not power the unit (inferred: mains powered) | documented |
| IO13 | Removable panel (Z8) | both | panel contacts; a cable of about five feet | the detachable front panel | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), the cable) |
| IO14 | AC inlet | in | IEC | 100–240 V AC, 50/60 Hz | documented |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

Digital from converter to converter. The CPU is reported as an Intel StrongARM; the sound chip is named only in marketing as Akai's own.

```mermaid
flowchart LR
  in([REC IN]):::ext --> adc["A/D, 24-bit 96 kHz"]:::conv --> eng["Akai sampling engine, custom"]:::dig
  dig([S/PDIF, ADAT in]):::ext --> src["rate converter"]:::dig --> eng
  cpu["CPU: Intel StrongARM"]:::dig -.-> eng
  ram["16 to 512 MB, DIMMs"]:::dig --> eng
  eng --> fx["EB4JS effects board"]:::dig --> dac["D/A, 24-bit"]:::conv --> out([stereo and assignable outs]):::ext
  eng --> dac
  ctl([panel, MIDI, SCSI, USB, IDE]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sampling engine, stock firmware

The voice as the user guide presents it; the chip's own structure is not known.

```mermaid
flowchart LR
  subgraph V["one voice"]
    direction LR
    z["zones of a keygroup"]:::dig --> f["filter: three 2-pole stages with resonance"]:::dig --> a["amplifier"]:::dig
    l["2 LFOs, can follow MIDI clock"]:::dig -.-> f
    e["3 envelopes: amp, filter, aux"]:::dig -.-> f
    e -.-> a
  end
  a --> fx["4 effects processors"]:::dig
  class V box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Voices | 64; 32 with the system clock at 96 kHz | digital, Akai's engine | documented |
| K2 | Filter | digital multistage: three 2-pole stages with resonance | digital | documented |
| K3 | Envelopes | three, two of them multistage | digital | documented |
| K4 | LFOs | two, several waveforms, can follow MIDI clock | digital | documented |
| K5 | Effects | four multi-effects processors, 24-bit 96 kHz, 40-odd types; standard on the Z8, the EB4JS option on the Z4 | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), the type count) |
| K6 | Rate converters | on the digital inputs and outputs | digital | documented |
| K7 | Converters | 24-bit 96 kHz A/D (64 times oversampled) and D/A | converter | documented |
| K8 | Oscillators | none: sample playback only | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel StrongARM; the exact part not stated | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| P2 | Program memory | flash ROM holding the OS | documented |
| P3 | Memory | 16 MB, up to 512 MB in 168-pin PC100 or PC133 CL2 DIMMs (256 MB a module); split into wave and CPU memory | documented |
| P4 | Sampling | 16 or 24-bit linear; 44.1, 48 and 96 kHz | documented |
| P5 | Display | backlit graphic LCD, 248 × 60 dots | documented |
| P6 | Polyphony, parts | 64 voices (32 at 96 kHz), 128 parts | documented |
| P7 | Storage | SCSI, USB host, internal 3.5-inch IDE bay; reviewed with a 20 GB disk fitted | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| P8 | Options | EB4JS effects (Z4), IB-4D S/PDIF and word clock (Z4), IB-4ADT ADAT, IB-48P eight outputs | documented |
| P9 | Power | 60 W; without options 24 W (Z8), 19 W (Z4) | documented |
| P10 | Size, weight | 2U rack; Z8 6.4 kg, Z4 6.1 kg | documented |
| P11 | Battery | a lithium battery keeps settings | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel StrongARM (part not stated) | CPU | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8)) |
| H2 | Akai sampling engine, custom (part not stated) | voices | — | reported ([Sonicstate](https://www.sonicstate.com/news/2001/10/04/z-follows-s-for-akais-new-samplers/)) |

Akai's launch text, as Sonicstate reports it, calls the engine the "Z-96" LSI with an Intel CPU. The MPC4000, which shares the SysEx and USB
protocol, has a StrongARM SA-1110 by [MAME's notes](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp); the Z4/Z8 part may be the same (inferred, unchecked).

## Memory map

Not known: no schematic, service manual or firmware was read.

## Sources

The Z4/Z8 User Guide's specifications, and the review; details in [sources.md](https://wiki.jamtronix.com/z4/sources/index.md).
