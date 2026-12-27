# ESI: hardware

From E-mu's ESI-32 manual ([ManualsLib](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)) and ESI-4000
brochure ([Audiofanzine](https://medias.audiofanzine.com/files/brochure-esi-4000-480200.pdf)), and reviews where a row says so.
No service manual, schematic or emulator driver was found, so the processors are not known.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main and sub outputs, four | out | 1/4" jack | mono unbalanced each, polyphonic; −10 dBm nominal, about 6 V peak to peak at most, 1 kΩ | the second pair can be a mono send and return to an effects unit (reported: [Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| IO2 | Sample inputs, left and right | in | 1/4" jack | mono unbalanced each | |
| IO3 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | |
| IO4 | SCSI | in, out | 50-pin | SCSI, SMDI | an option board on the ESI-32 (reported: [Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)); standard on the ESI-4000 and ESI-2000 |
| IO5 | Digital I/O (option) | in, out | RCA | S/PDIF, 32, 44.1 or 48 kHz | on the ESI-4000 and 2000 part of the Turbo board, which can send AES/EBU format (reported: [Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)) |
| IO6 | Turbo outputs (option) | out | 1/4" jack | two more stereo submixes and a stereo effects output | ESI-4000, ESI-2000 |
| IO7 | Power | in | IEC mains | 100–240 V AC, 50/60 Hz, switches itself; under 30 W | |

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

All voice processing is digital; only the converters' analogue sides and the output stages are analogue (documented). The chips are not identified.

```mermaid
flowchart LR
  panel([panel, 20 × 4 LCD, trigger keys]):::ext -.-> cpu["CPU, not identified; OS in flash"]:::dig
  ext([MIDI, SCSI, floppy or Zip]):::ext -.-> cpu
  cpu -.-> eng["voice and filter chips, not identified"]:::dig
  inp([inputs L, R]):::ext --> adc["16-bit ADC"]:::conv --> ram["sample RAM on SIMMs"]:::dig
  ram --> eng --> dac["18-bit DACs"]:::conv --> outs([4 outputs]):::ext
  eng --> fx["Turbo board: 2 effects processors, S/PDIF"]:::dig --> tout([Turbo outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice engine, stock firmware

What the manual's Dynamic Processing module offers for each voice; which chip does which part is not known.

```mermaid
flowchart LR
  subgraph ENG["voice engine, per voice (chips not identified)"]
    direction LR
    smp["sample playback, ±5 octaves"]:::dig --> vcf["filter: 19 types (4000, 2000)"]:::dig --> vca["amplifier"]:::dig --> out["output channel"]:::dig
    env["envelopes: VCA, VCF, auxiliary"]:::dig -.-> vcf
    env -.-> vca
    lfo["LFO"]:::dig -.-> smp
  end
  ctl([velocity, MIDI controllers]):::ext -.-> ENG
  out --> dac["18-bit DACs"]:::conv
  class ENG box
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
| K1 | Voices | ESI-32: 32 mono or 16 stereo. ESI-4000 and 2000: 64 mono or 32 stereo | digital | documented |
| K2 | Filters | ESI-32: 32 four-pole resonant digital filters. ESI-4000: 64 six-pole filters, 19 types | digital | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)); documented (brochure) |
| K3 | Pitch | ±5 octaves at a constant output rate | digital | documented |
| K4 | Converters | 16-bit in (sigma-delta, 128 times oversampled), 18-bit out | converter | documented; reported ([Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)) |
| K5 | Effects | ESI-32: none, and no option. ESI-4000, 2000: the Turbo board's two 24-bit stereo processors, one for reverb and delay, one for chorus, flanging and the like | digital | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1); [Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)); documented (brochure) |
| K6 | Sample editing | truncation, loops, cut and paste, rate conversion, time compression, pitch change, compressor, parametric EQ, Transform Multiplication, Doppler/pan; the ESI-4000 adds an exciter | digital, on the CPU (inferred) | documented |
| K7 | Oscillators other than samples | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | — |
| P2 | Operating system | in flash memory; boots without a disk | reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| P3 | Sample memory, ESI-32 | 2 MB standard, 32 MB at most, on two 30-pin SIMMs of the same size (2, 8, 16 or 32 MB in all) | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| P4 | Sample memory, ESI-4000 and 2000 | 128 MB at most on 72-pin SIMMs; 4 MB standard in 1998 and 2000 reviews, 16 MB in the 1999 brochure | documented (brochure); reported ([Sound On Sound, Jan 1998](https://www.soundonsound.com/reviews/emu-esi4000); [Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)) |
| P5 | Sample rates | 44.1 and 22.05 kHz, 16-bit, mono or stereo | documented |
| P6 | Banks | up to 256 presets and 999 samples | documented; reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| P7 | Display | 4 lines of 20 characters, backlit | documented (brochure) |
| P8 | Storage | 3.5" floppy, 1.44 MB; Zip drive on the Turbo Zip; ESI-4000 can take an internal hard disk, the 2000 cannot | documented (brochure); reported ([Sound On Sound, May 2000](https://www.soundonsound.com/reviews/emu-systems-esi2000)) |
| P9 | Noise, distortion | THD+N under 0.05%, THD under 0.03%; signal to noise over 100 dB; 20 Hz–20 kHz | documented |
| P10 | Size, weight | 17.125 × 3.5 × 9.75 inches (2U); 10 lb | documented |
| P11 | Models | 6225 ESI-4000, 6226 Turbo, 6227 Turbo Zip; 6215 Turbo option kit | documented (brochure) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified; a 68000-family part, by the vector table at address 0 of the OS program | CPU | — | code ([boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md)) |
| H2 | PLCC-32 flash | operating system | — | reported ([soundprogramming.net](https://soundprogramming.net/samplers/e-mu/e-mu-esi-32/)) |
| H3 | SIMMs | sample RAM | — | documented |
| H4 | not identified | voices, filters | — | — |
| H5 | 18-bit DACs, one for each channel | outputs | — | reported ([Sound On Sound, Nov 1994](https://www.soundonsound.com/reviews/emu-esi32)) |

## Memory map

Not known.

## Sources

E-mu's ESI-32 manual and ESI-4000 brochure; reviews. No service documents were found. Full list in [sources.md](https://wiki.jamtronix.com/esi/sources/index.md).
