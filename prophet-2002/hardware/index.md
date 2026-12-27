# Sequential Prophet 2002: hardware

No service manual or schematic was read for this page, and none of the public sources found names the CPU. What follows is from reviews,
owners' sites and [p2000floppy](https://sourceforge.net/projects/p2000floppy/), which was written from the manuals, the firmware and real disks.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out | out | jack (not stated; inferred) | mono unbalanced each (not stated; inferred) | |
| IO2 | Eight single outputs, one per voice | out | jack (not stated; inferred) | mono each (not stated; inferred) | on Plus units, as a factory expander |
| IO3 | Sample input, with an impedance switch | in | jack (not stated; inferred) | mic or line, mono | |
| IO4 | Footswitches, two | in | jack (not stated; inferred) | switches | |
| IO5 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | THRU can be set to work as a second OUT |
| IO6 | Disk drive | in, out | built in | 3.5-inch double density, own format | now often a USB floppy emulator |
| IO7 | Mains | in | not stated | AC | internal supply, so no DC polarity applies |

All rows: reported ([polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)). The Prophet 2000 also has a 61-note velocity keyboard
(reported: [Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000)).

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

Digital up to each voice's converter, analogue after: every one of the eight voices has its own filter and amplifier chip.

```mermaid
flowchart LR
  in([sample input]):::ext --> adc["12-bit A/D"]:::conv --> ram["sample RAM, 256 K or 512 K words"]:::dig
  cpu["CPU (part not found)"]:::dig -.-> ram
  ctl([panel, keys, MIDI, disk]):::ext -.-> cpu
  ram --> dac["8 × 12-bit D/A"]:::conv --> vcf["8 × CEM3379: filter, amplifier"]:::ana --> mix["mixer"]:::ana --> out([stereo out]):::ext
  vcf --> sgl([single outs]):::ext
  env["8 × analogue ADSR ×2"]:::ana -.-> vcf
  cpu -.-> env
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The converters and the envelope circuit are drawn from the specifications (12-bit, analogue envelopes per voice), not from a schematic (inferred).

### Logical: inside the CPU, stock firmware

The program's structure is not published. The CPU makes no sound: it plays samples from RAM at one of three fixed clocks and sets the analogue
voices (inferred from the specifications).

```mermaid
flowchart LR
  subgraph CPU["CPU program (not studied)"]
    direction LR
    m["MIDI, keys, arpeggiator"]:::dig -.-> v["voice allocation, sounds, maps, presets"]:::dig
  end
  v -.-> p["sample playback, 8 voices"]:::dig --> a["analogue voice"]:::ana --> o([outputs]):::ext
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Sequential's later versions (up to 4.3B) and the code on floppies change features, not the sound path.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Samples | 12-bit linear words in RAM, read at 15.625, 31.25 or 41.67 kHz (8 MHz ÷ 512, 256, 192); a sample stays in one half of memory | digital | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K2 | Transposition | 43 semitones about the sampled pitch, a range that depends on the rate | digital | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K3 | Loops | a sustain loop and a release loop per sound, forwards, backwards or both ways; playback reversible; loop points step between zero crossings | digital | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| K4 | Filter | four-pole resonant low-pass, one per voice, with key tracking and an envelope | analogue, CEM3379 | reported ([polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002), [Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |
| K5 | Amplifier | in the same chip | analogue, CEM3379 | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |
| K6 | Envelopes | ADSR for amplitude and filter per voice, with a second release rate and velocity amounts | analogue | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K7 | LFO | one per preset, to pitch, filter or level | digital (inferred) | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| K8 | Effects | none | — | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not found in public sources | — |
| P2 | Program memory | EPROMs (see [boot-and-firmware.md](https://wiki.jamtronix.com/prophet-2002/boot-and-firmware/index.md)) | reported ([Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| P3 | Sample memory | 256 K words on early Prophet 2000s, 512 K words on the 2002 and expanded 2000s, 1 M words with a later expansion | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f), [Matrixsynth listing](https://www.matrixsynth.com/2021/10/sequential-circuits-prophet-2002-plus-w.html)) |
| P4 | Voices | 8 | reported ([Wikipedia](https://en.wikipedia.org/wiki/Sequential_Circuits_Prophet_2000)) |
| P5 | Memories | 16 sounds, 16 maps, 12 presets, half of each tied to each half of sample memory | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |
| P6 | Display | three-digit LED | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sequentials-prophet-2000-samplers)) |
| P7 | Master clock | 8 MHz | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | CEM3379, eight | voice filter and amplifier | — | reported ([Synth DB](https://www.sequencer.de/syns/sequentialcircuits/Prophet2000_Prophet2002.html), [polynominal.com](https://polynominal.com/sequential-circuits-prophet-2002)) |
| H2 | CPU, disk controller, converters | not identified in public sources | — | — |

## Memory map

Not known: no source describes the program's address space. Sample memory, as the program and the disks see it, is in
[file-formats.md](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md#sample-memory).

## Sources

Reviews and owners' pages, and the [p2000floppy](https://sourceforge.net/projects/p2000floppy/) definitions. Details in [sources.md](https://wiki.jamtronix.com/prophet-2002/sources/index.md).
