# Ensoniq ASR-10 and EPS-16 Plus: hardware

## I/O

ASR-10 (keyboard and rack) unless marked.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main outputs L, R | out | 1/4-inch jacks | mono each; balancing not stated | |
| IO2 | Audio inputs | in | 1/4-inch jacks | mono each; mic/line switch on the keyboard | input level pot on the back |
| IO3 | Headphones | out | jack | stereo | |
| IO4 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | |
| IO5 | Foot switch, CV pedal | in | jacks | dual switch (SW-5/10), control voltage pedal (CVP-1) | keyboard; rack has a patch select jack |
| IO6 | Floppy drive | in, out | built in | 3.5-inch DD and HD | |
| IO7 | SCSI (SP-3 option; standard on the ASR-88) | in, out | not stated | SCSI | WD33C93A controller |
| IO8 | Six more outputs (OEX-6sr option) | out | jacks | mono | the EPS-16 Plus's OEX-6 board |
| IO9 | Digital I/O (DI-10 option) | in, out | not stated | S/PDIF | |
| IO10 | Mains | in | not stated | AC | |

Sources: the service manual's test procedure and option list (documented); [Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10) for the options (reported); [peroberg/OpenASR](https://github.com/peroberg/OpenASR) for the SCSI controller (reported).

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

Digital from the A/D converter to the D/A converters: the sound chip plays samples from SIMM memory and the effects chip processes its output buses.

```mermaid
flowchart LR
  in([audio in]):::ext --> adc["A/D, 64× oversampling"]:::conv --> otto["ES5506 OTTO, 31 voices"]:::dig
  simm["sample RAM, 30-pin SIMMs, 2–16 MB"]:::dig --> otto
  otto --> esp["ES5510 ESP effects"]:::dig --> dac["D/A"]:::conv --> out([main outs, phones]):::ext
  otto --> oex([OEX-6sr outs]):::ext
  cpu["MC68302, 16 MHz"]:::dig -.-> otto & esp
  duart["2681 DUART: MIDI, panel"]:::dig -.-> cpu
  fdc["µPD72069 floppy, WD33C93A SCSI"]:::dig -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Chips from [MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp) and [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator) (reported). The EPS-16 Plus has the same plan with a 68000, the ES5505 OTIS sound chip, the ES5510, a WD1772 floppy controller and a 68450 DMA chip (reported: [MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)).

### Logical: inside the MC68302, stock firmware

```mermaid
flowchart LR
  subgraph CPU["68302 program: boot ROM, then the OS from disk"]
    direction LR
    b["boot ROM: self-test, load OS"]:::dig -.-> os["OS: instruments, sequencer, disk, SysEx"]:::dig
  end
  d([floppy or SCSI]):::ext -.-> b
  os -.-> o["OTTO voices"]:::dig
  os -.-> e["ESP microcode upload"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The ESP is halted while the OS uploads its microcode and runs during audio (reported: [peroberg/OpenASR](https://github.com/peroberg/OpenASR)). A failed ESP download shows as a system error or dry outputs (documented: service manual).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit, 29.76 kHz or 44.1 kHz; sigma-delta, 64× oversampling | converter | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10), [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/asr-10)) |
| K2 | Voices | ES5506: 31 voices; the OS changes the chip's clock for exact 44.1 kHz and fewer voices | digital | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10), [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| K3 | Filters | two in series a voice, in the sound chip | digital | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10)) |
| K4 | Envelopes, LFO | three envelopes (pitch, filter, amplitude), one LFO | digital | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10)) |
| K5 | Effects | ES5510 running effect programs loaded by the OS; 50 in ROM, others from disk | digital | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| K6 | Audio tracks | recorded to RAM or a SCSI disk (OS 2.00 and later) | digital | documented (service manual) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola MC68302 (68000 core with peripherals), 16 MHz | documented (service manual names the 68302); reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| P2 | Boot ROM | two EPROMs, lower U19 and upper U22, 128 KB each in MAME's set | documented (positions); reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| P3 | Sample RAM | 2 MB to 16 MB in 30-pin non-parity SIMMs (1M×8 or 4M×8, 80 ns or faster); a jumper sets the size; the newer board takes 2-chip and 8-chip 4 MB SIMMs, the older only 8-chip | documented (service manual) |
| P4 | Voices | 31 | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10)) |
| P5 | Sequencer | 16 tracks, 96 per quarter note | reported ([Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_ASR-10)) |
| P6 | Display | 22-character vacuum fluorescent | reported ([peroberg/OpenASR](https://github.com/peroberg/OpenASR)) |
| P7 | EPS-16 Plus | 68000, ES5505 OTIS and ES5510; 20 voices; 16-bit at seven rates from 11.2 to 44.6 kHz; 1 MB, 2 MB with ME-16 Plus; FB-1 and FB-2 flash boards | reported ([MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Ensoniq_EPS-16_Plus)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola MC68302 | CPU | boot ROM on chip select 0 | documented; reported ([peroberg/OpenASR](https://github.com/peroberg/OpenASR)) |
| H2 | Ensoniq ES5506 (OTTO) | sample playback | — | documented (service manual names OTTO, U29); reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| H3 | Ensoniq ES5510 (ESP) | effects DSP | — | documented (service manual names ESP); reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| H4 | NEC µPD72069 | floppy controller | chip select 3 | documented (error codes name it); reported ([peroberg/OpenASR](https://github.com/peroberg/OpenASR)) |
| H5 | Signetics 2681 DUART | MIDI and the panel link | chip select 2 | reported ([peroberg/OpenASR](https://github.com/peroberg/OpenASR), [dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| H6 | WD33C93A | SCSI (SP-3) | chip select 4 | reported ([peroberg/OpenASR](https://github.com/peroberg/OpenASR)) |
| H7 | AD1879 | A/D converter | — | reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x03FFFF` | boot ROM | reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |
| A2 | `0xFB0000`–`0xFCFFFF` | OS RAM | reported ([MAME esqasr.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp)) |

MAME's map is a skeleton; [peroberg/OpenASR](https://github.com/peroberg/OpenASR) models the 68302's chip selects in more detail.

## Sources

The ASR service manual ([deepsonic.ch copy](https://www.deepsonic.ch/deep/docs_manuals/ensoniq_asr_service_manual.pdf)); MAME; the two emulator projects. Details in [sources.md](https://wiki.jamtronix.com/asr-10/sources/index.md).
