# Akai S5000 and S6000: hardware

No schematic or service manual was read. The facts below are from reviews and other people's projects, and from an
off-line read of the OS v2.14 image (tagged code).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out | out | XLR on the S6000; S5000 not stated | mono balanced each (S6000) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO2 | Stereo record in | in | XLR on the S6000; S5000 not stated | mono balanced each (S6000); mic or line | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO3 | Individual outs | out | jack | mono unbalanced each, usable in pairs | 16 on the S6000; 8 on the S5000, 16 with the IBS508P board (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO4 | Digital in, out | in, out | balanced jacks or optical | S/PDIF or AES/EBU | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO5 | Word clock in | in | BNC | word clock | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO6 | ADAT | in, out | two optical | 16 outputs, one stereo input | the IB1616A board (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO7 | MIDI IN, OUT, THRU, two sets | in, out | 5-pin DIN | MIDI | 32 channels (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO8 | SCSI, two | both | 50-pin half-pitch | SCSI | a termination switch on the rear (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO9 | Floppy | both | 3.5-inch drive | data | also the OS update route (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO10 | USB | both | USB device port on the IB-S56USB board | the ak.Sys protocol | not stated whether it can power the unit; it is mains powered (inferred) (reported: [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| IO11 | S6000 panel | both | multi-way cable | the detachable front panel | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| IO12 | Mains | in | IEC inlet (inferred) | AC | voltage not stated |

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

Everything between the converters is digital. The chips are not identified in any source found, so the boxes are functions, not parts; the main processor's
instruction set is known from the OS code.

```mermaid
flowchart LR
  in([record in]):::ext --> adc["A/D, 18-bit"]:::conv --> eng["voice engine, 64 or 128 voices"]:::dig
  dig([digital in]):::ext --> eng
  cpu["main processor, 32-bit x86, part not known"]:::dig -.-> eng
  ram["sample RAM, 8 to 256 MB SIMMs"]:::dig --> eng
  eng --> fx["EB20 effects board"]:::dig --> dac["D/A, 20-bit"]:::conv --> out([stereo and individual outs]):::ext
  eng --> dac
  panel([panel, MIDI, SCSI, floppy, USB board]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice engine, stock firmware

The engine's chip and program are not known; this is the voice as the panel presents it.

```mermaid
flowchart LR
  subgraph V["one voice, chip not known"]
    direction LR
    z["up to 4 zones a keygroup"]:::dig --> f["filter, 26 types"]:::dig --> a["amplifier"]:::dig
    l["2 LFOs"]:::dig -.-> f
    e["3 envelopes: amp, filter, aux"]:::dig -.-> f
    e -.-> a
  end
  a --> fx["effects: 2 multi-effects, 2 reverbs"]:::dig
  class V box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The two third-party operating systems ([MADLABZ OS 2.15](https://github.com/nkrypth/madlabz-os-ak56) and
[S56K Expanded Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) say they leave the sound engine unchanged (reported), so the diagram above stands for them too.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 64 on the S5000, 128 with the VOX64 board; 128 on the S6000 | digital, chip not known | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| K2 | Keygroups and zones | up to 4 zones a keygroup in a program | digital | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| K3 | Filter | 26 resonant types | digital | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| K4 | LFOs | two, nine waveforms | digital | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| K5 | Envelopes | amp, filter and aux | digital | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| K6 | Effects | EB20 board: four effect channels, two multi-effects with reverb and two reverbs; standard on the S6000, an option on the S5000 | digital | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/effects.md)) |
| K7 | Converters | A/D 18-bit, 64 times oversampled; D/A 20-bit, 128 times | converter | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| K8 | Oscillators | none: sample playback only | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | a 32-bit x86 (i386 class) running in protected mode; the part is not identified. The OS is 32-bit x86 code throughout: frame prologues `push ebp; mov ebp, esp` (`55 89 E5`) about 1,584 times, `ret` about 6,407, `call` with a 32-bit offset about 19,804 (1,675 of 2,000 sampled targets inside the code), while ARM, MIPS, PowerPC, 68k and SuperH score at noise. That prologue is common to many C compilers; the toolchain was Watcom, as the MADLABZ rebuild reports | code; inferred (protected mode, from the interrupt table); reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), the compiler) |
| P2 | Program memory | flash ROM holding the OS; the OS image is 1,048,576 bytes | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| P3 | Sample RAM | 8 MB, up to 256 MB in four SIMM slots | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s5000)) |
| P4 | Sample rates | 44.1 and 48 kHz | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| P5 | Display | 320 × 240 dots, 1 bit a pixel | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s5000)) |
| P6 | Polyphony, parts | 64 or 128 voices; 32 MIDI channels; multis of up to 128 parts | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| P7 | Options | VOX64 voices, EB20 effects, IBS508P outputs, IB1616A ADAT, IB-S56USB USB (OS 2.0 on) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)); documented (USB board, [OS 2.0 announcement](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | main processor: 32-bit x86, protected mode ([P1](#P1)); a PC-architecture design, with DOS disk handling in the OS | — | code; inferred (protected mode, from the interrupt table) |
| H2 | not identified | voice engine | — | inferred |

## Memory map

Not known: no schematic or service manual was read, and the addresses of RAM and the chips were not mapped. Addresses
are file offsets in the image. The string section loads at virtual = file − `0x97998`; the code section's delta, where the
opcode value table sits, and the run-time load base are not established ([L7](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#L7)). The layout of the
OS image is in [boot-and-firmware.md](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#the-os-v214-image).

## Interrupts

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Table | a 386 interrupt descriptor table at `0x400` in the OS image, about 129 entries or more | code; inferred (the decode of the descriptors) |
| N2 | Entries | 8 bytes each: code selector `0x0048` and the low half of the handler offset, then a high half of 0 and type `0x8E` (present, privilege level 0, 32-bit interrupt gate) | code; inferred (the decode of the descriptors) |
| N3 | Handlers | offsets step by about `0x25`: one short stub a vector, each pushing its number and jumping to common code | code; inferred |
| N4 | Mode | so the OS runs in 32-bit protected mode under code selector `0x48`, not in real-mode DOS. Addresses are file offsets in the image; the code base is not 0 and the string section loads at virtual = file − `0x97998`, but the code section's delta and the run-time load base are not established ([L7](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#L7)) | code; inferred |

## Sources

No schematic or service manual. Reviews, projects and the OS image read are listed in [sources.md](https://wiki.jamtronix.com/s5000/sources/index.md).
