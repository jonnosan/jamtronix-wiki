# Linn 9000: hardware

## I/O

All rows: documented (the owner's and service manual, and the schematics), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left, Right | out | jack | mono unbalanced each | the stereo mix |
| IO2 | One output per drum | out | jack | mono unbalanced, 220 Ω | before the mixer |
| IO3 | Click | out | jack | mono unbalanced | |
| IO4 | Ext 1, Ext 2 | in | jack | mono line | into the mixer |
| IO5 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | |
| IO6 | Trigger out 1–2 | out | jack | pulse, about 8 ms | |
| IO7 | Footswitch 1–2, hi-hat pedal | in | jack | switches; a variable pedal | |
| IO8 | Sync in, out; cassette in, line and mic out | in, out | jack | audio tones | |
| IO9 | Trigger inputs, 6 or 12 | in | jack | pulse, level measured | option |
| IO10 | A/D input | in | jack | mono line | sampling option |
| IO11 | Disk drive | in, out | built in | 3.5-inch floppy | option |
| IO12 | Mains | in | IEC | 115 V AC | |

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

One of these voice circuits exists for each sound or pair of sounds. The processor sets pitch and level, and the hi-hat's decay, as voltages.

```mermaid
flowchart LR
  pads([pads, sliders, MIDI]):::ext -.-> cpu["8088, 5 MHz"]:::dig
  cpu -.-> cvd["DACs, 40 sample-and-holds: pitch, level, decay"]:::conv
  clk["voice clock"]:::ana -.-> rom
  cvd -.-> clk & dac
  rom["counter, sample EPROMs"]:::dig --> sw["switch"]:::dig --> dac["AM6070 each"]:::conv --> op["op-amp low-pass"]:::ana --> flt["toms, congas: CEM3320"]:::ana --> mix
  ram["sound RAM"]:::dig --> dma["DMA, 4 clocks"]:::dig --> sw
  i([A/D input]):::ext --> ada["level, 6-pole filter"]:::ana --> adc["ADC built round an AM6070"]:::conv --> ram
  mix["mixer"]:::ana --> out([left, right]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The other drums skip the CEM3320. Each also goes straight to its own socket. The lower row, from the A/D input to the DMA chip, is optional.

### Logical: inside the 8088, stock firmware

The processor makes no sound; samples from RAM are fetched by the DMA chip without it.

```mermaid
flowchart LR
  subgraph CPU["8088 program"]
    direction LR
    q["drum and MIDI sequences, songs"]:::dig -.-> t["voice choice, start, level, pitch"]:::dig
    m["MIDI in"]:::dig -.-> q
    q -.-> mo["MIDI out"]:::dig
    f["disk, cassette"]:::dig -.-> q
  end
  p([pads, sliders]):::ext -.-> t
  tm([tempo timer or sync]):::ext -.-> q
  t -.-> v["voice circuits"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Forat's 6.62 adds MIDI clock ([details](https://wiki.jamtronix.com/linn-9000/midi-undocumented/index.md#messages)) and SMPTE (code: its menu texts). The sound path is not changed: it is in the circuits.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Clock | a 556 for each voice, its frequency set by a voltage from the processor | analogue | documented |
| K2 | Samples | a 4040 counter reads one or more 2764 EPROMs; jumpers also allow the LinnDrum's 2732s | digital | documented |
| K3 | Custom sounds | an 8237 DMA chip copies bytes from RAM to any voice, paced by one of four more clocks. A switch puts them in place of the EPROM's | digital | documented |
| K4 | Converter | AM6070, companding and multiplying: the reference current sets the level, so velocity acts here | converter | documented |
| K5 | Low-pass | two-pole op-amp stage after every converter; fixed | analogue | documented |
| K6 | Tom and conga filter | CEM3320 with an envelope | analogue | documented |
| K7 | Tom and conga voices | two generators for four toms, two for two congas; the one unused longest is taken | digital | documented |
| K8 | Hi-hat | looping sample; a capacitor charged by the level voltage and drained at a rate set by the decay voltage drives the converter's reference | analogue | documented |
| K9 | Level control | two DAC0800s multiplied, slider level × how hard the pad was hit, then sample-and-holds | converter | documented |
| K10 | Pads and sliders | read by an ADC0804: pressure and velocity from resistive rubber pads | converter | documented |
| K11 | Sampling input | 16-step level, 6-pole filter, sample-and-hold, successive approximation round an AM6070, so samples are stored companded | analogue, converter | documented |
| K12 | Mixer | op-amps, with two extra inputs | analogue | documented |
| K13 | Oscillators, LFO, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 8088, 5 MHz (15 MHz ÷ 3) | documented |
| P2 | Program memory | six EPROM sockets; five 16 KB chips used, 80 KB | documented; code |
| P3 | Sequence memory | 32 KB as sold, 128 KB on the board | documented |
| P4 | Sound engine | samples from EPROM or RAM, one converter per voice; no sound chip | documented |
| P5 | Sample rate | 11 to 37 kHz | reported ([Wikipedia](https://en.wikipedia.org/wiki/Linn_9000), [linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| P6 | Voices | 13 at once | reported ([Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)) |
| P7 | Sounds | 18: bass, snare, sidestick, hi-hat, four toms, two congas, two rides, two crashes, tambourine, cabasa, claps, cowbell | documented |
| P8 | Sequences | 50 drum, 50 MIDI with 32 tracks; up to 999 bars | documented |
| P9 | Tempo | 50 to 250 BPM; 48 steps a quarter note | documented |
| P10 | Display | 32 characters | documented |
| P11 | Built | about 1,100 | reported ([Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel 8088 | CPU | — | documented |
| H2 | 8254 | tempo, sync and tape timing | — | documented |
| H3 | 8259 | interrupts: MIDI first, then timer, sync, tempo | — | documented |
| H4 | 6850-type USART | MIDI | — | documented (the schematic) |
| H5 | 8237, 74LS670 | DMA for custom sounds, high address bits | ports `0x90`–`0x9F`; routing `0x80`–`0x83` | documented |
| H6 | AM6070, one per voice | converters | — | documented |
| H7 | 2 × DAC0800, 5 × 4051 | pitch, level and decay voltages, 40 held | — | documented |
| H8 | ADC0804 | pads, sliders, pedal | — | documented |
| H9 | CEM3320 | tom and conga filters | — | documented |
| H10 | FDC2797 | floppy controller (option) | — | documented |
| H11 | AM6070, 2502, LM311, LF398 | sampling converter (option) | — | documented |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0xEC000`–`0xEFFFF` | program EPROM B | documented; code |
| A2 | `0xF0000`–`0xFFFFF` | EPROMs C, D, E, F | documented; code |
| A3 | `0xFFFF0` | reset: a jump to `0xF0000`, which jumps on | code |
| A4 | `0x04000` up | sequences on disk were saved from here; from `0x80000` in the newer format | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |

## Sources

The Linn 9000 owner's and service manual and Linn's schematics; [linn9000fs](https://sourceforge.net/projects/linn9000fs/) for the disk side. Details in [sources.md](https://wiki.jamtronix.com/linn-9000/sources/index.md).
