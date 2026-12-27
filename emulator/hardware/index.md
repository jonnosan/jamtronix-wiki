# Emulator (Emulator I): hardware

No schematic or service manual was found. Everything here is from articles, mostly the retrospective in
[Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Upper, Lower outputs | out | 1/4" jack and XLR for each | analogue audio; mono, balanced or not not stated | one for each keyboard half (reported: [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO2 | Mix output | out | not stated | analogue audio, the two halves together | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO3 | Sample input | in | 1/4" jack, also on XLR | analogue audio, mono; gain 0, 20 or 40 dB plus a level knob | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO4 | Vibrato pedal, release switch, access switch | in | not stated | pedal and switches | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO5 | RS-232 | in, out | 25-pin D | serial | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO6 | Floppy drive | in, out | built in | 5.25-inch floppy | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO7 | Mains | in | not stated | AC, 110 or 240 V by a switch; external fuse | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| IO8 | MIDI | — | — | none as built; added by later upgrades | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |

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

Digital from the converter in to the voice cards' converters; analogue after them. The converters' parts are not stated in any source read.

```mermaid
flowchart LR
  keys([keyboard, sliders, pedals]):::ext -.-> cpu["Z80"]:::dig
  fd([5.25-inch floppy]):::ext -.-> cpu
  i([sample input]):::ext --> gain["gain, level"]:::ana --> adc["converter in"]:::conv --> ram["128 KB RAM"]:::dig
  cpu -.-> ram
  ram --> v1["voice card: 4 voices"]:::dig & v2["voice card: 4 voices"]:::dig
  v1 & v2 --> dac["converters out"]:::conv --> vcf["low-pass filter"]:::ana --> out([upper, lower, mix]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

How the voice cards fetch from memory, and where the converters sit, is drawn from the general description only (inferred).

### Logical: inside the Z80, stock firmware

The program is not known. One box says so.

```mermaid
flowchart LR
  p["Z80 program: not read"]:::dig -.-> v["voice cards"]:::dig
  k([panel and pedals]):::ext -.-> p
  d([floppy]):::ext -.-> p
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sample memory | 128 KB in 64 chips of 16 Kbit; about 120 KB for samples, the rest for the program | digital | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| K2 | Sample format | 8 bits, companded (stored compressed, expanded at playback) | digital | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)); documented in E-mu's [Emax service manual](https://archive.org/details/e-mu_systems_emax_service_manual_searchable), which names the Emulator 1 as a companding design |
| K3 | Voices | two cards of four; five voices to the lower half and three to the upper unless dynamic allocation lets either half take all eight | digital | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| K4 | Filter | a low-pass filter whose cutoff falls with lower notes, to hide noise; cutoff on a slider. One source names it as a JL Cooper retrofit rather than standard | analogue | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784); [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator)) |
| K5 | Envelope | none on the first units; a 1982 update made notes stop on key release | analogue or digital, not stated | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| K6 | Release | short or natural, chosen by a footswitch | not stated | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| K7 | LFO | vibrato only, with a rate knob | not stated | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| K8 | Oscillators, effects | none | — | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Zilog Z80; clock not stated | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P2 | Program memory | about 8 KB of the RAM; where the program comes from is not stated (inferred: the disk, as on the later models) | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)); inferred |
| P3 | RAM | 128 KB | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| P4 | Sound engine | sample playback, 8 voices (4 on the four-voice model), no sound chip | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P5 | Sample rate | 30 kHz, with E-mu holding the bandwidth near 10 kHz | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P6 | Sample rate, second source | 27 kHz | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator)) |
| P7 | Sample time | about 2 s for each keyboard half, 4 s in all | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P8 | Keyboard | four octaves (49 keys), in two fixed halves | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784); [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator)) |
| P9 | Sequencer | 900 notes, two channels; on most units, not the first ones | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P10 | Display | none: loop points are set by ear | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| P11 | Built | about 25 of the first version, then over 400 of the 1982 revision; another source says about 500 in all | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| P12 | Price at launch | about $10,000, cut to about $8,000 a year later; in the UK £4,750 (eight voices), £3,650 (four), £2,450 (two) | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator); [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Zilog Z80 | CPU | — | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| H2 | 64 × 16 Kbit RAM | sample and program memory | — | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |
| H3 | Voice cards, two | four voices each; parts not stated | — | reported ([Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784)) |

## Memory map

Not known: no schematic, service manual or emulator source was found to give one.

## Sources

No schematic or service manual. [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/first-born/784) and the others in [sources.md](https://wiki.jamtronix.com/emulator/sources/index.md).
