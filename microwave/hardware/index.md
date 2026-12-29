# Waldorf Microwave: hardware

Microwave I: from Waldorf's service documentation and digital-board schematic, scanned as one file ([polynominal.com](https://www.polynominal.com/site/studio/gear/synth/waldorf_microwave/waldorf_microwave-service-manual.pdf)).
Microwave II/XT/XTk: no service manual was found; the memory map is from a read of OS 2.33's code (tagged code), with chips from [The Usual Suspects' Xenia notes](https://theusualsuspects.io/technical/xenia) and
[Gearmulator's xtLib](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib), the sockets from Waldorf's [manual](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Microwave I: Left, Right | out | 1/4" jacks | two mono jacks making a stereo pair | documented; balance not stated |
| IO2 | Microwave I: single outputs 1–4 | out | 1/4" jacks | mono; voices 1–4 one each | documented (service voice test) |
| IO3 | Microwave I: MIDI In, Out | in; out | 5-pin DIN | MIDI | documented (service MIDI test); a Thru not stated |
| IO4 | Microwave I: card slot | — | cartridge | RAM card for sounds and multis | documented |
| IO5 | Microwave I: mains | in | not stated | internal supply with a 7805 for +5 V | documented; voltage not stated |
| IO6 | Microwave II: Main Out Left/Stereo, Right/Mono | out | 1/4" jacks | stereo pair; Right alone gives mono | documented |
| IO7 | Microwave II: Sub Out Left/Stereo, Right/Mono | out | 1/4" jacks | second stereo pair | documented |
| IO8 | Microwave II: MIDI In, Thru, Out | in; out | 5-pin DIN | MIDI | documented |
| IO9 | Microwave II: power | in | DC jack with cable clip | 12 V DC, 900 mA, from the supplied adapter | polarity not stated; documented |
| IO10 | XT, XTk: Analog In | in | 1/4" jack | external audio into the mixer, filters and effects; needs a note held | documented |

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

Microwave I: digital up to the wave converters, then analogue filters and VCAs, one per voice.

```mermaid
flowchart LR
  panel([6 keys, dial, LCD]):::ext -.-> cpu["68000, 32 MHz crystal; 2 x 27512 EPROM"]:::dig
  midi([MIDI, card]):::ext -.-> cpu
  ram["55257 static RAM, battery"]:::dig -.-> cpu
  cpu -.-> asic["Waldorf ASIC: wave playback"]:::dig
  asic --> dac["wave D/A"]:::conv
  dac --> vcf["CEM filter and VCA, 8 voices"]:::ana --> outs([Left, Right, singles 1-4]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Microwave II/XT/XTk: everything up to the D/A is digital.

```mermaid
flowchart LR
  panel([encoders, buttons, LCD, LEDs]):::ext -.-> pic["PIC: LCD, LEDs, buttons"]:::dig
  pic -.-> mcu["MC68331"]:::dig
  midi([MIDI In, Out, Thru]):::ext -.-> mcu
  flash["512 KB flash, MX29F400"]:::dig -.-> mcu
  mcu -.->|"HDI08 host port"| dsp["DSP56303, 10.24 MHz crystal"]:::dig
  mcu -.->|"2 more host ports"| xp["voice expansion: 2 more DSP56303"]:::dig
  ain([Analog In, XT]):::ext --> adc["A/D"]:::conv --> dsp
  dsp --> dac["D/A, 2 stereo pairs"]:::conv --> outs([Main, Sub]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56303, stock firmware

The Microwave II's voice as the manual describes it. For the Microwave I, the ASIC's inside is not published: one box.

```mermaid
flowchart LR
  subgraph DSP["Microwave II DSP program"]
    direction LR
    wav["2 wavetable oscillators, 8-bit waves"]:::dig --> mix["mixer with noise, ring mod, external in"]:::dig --> flt["2 filters"]:::dig --> amp["amp, pan"]:::dig --> fx["effects"]:::dig
    mod["envelopes, LFOs, mod matrix"]:::dig -.-> wav
    mod -.-> flt
  end
  mcu["68331: decodes the XOR-encoded DSP program, boots the DSP, then sends parameters over the host port"]:::dig -.-> DSP
  fx --> out(["Main, Sub"]):::ext
  asic["Microwave I ASIC: unknown inside, reads waves"]:::dig
  class DSP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) (Microwave II, XT, XTk) changes the 68331 side and the voice: a second wavetable for oscillator 2, phase and amplitude modulation beside FM, nine warp shapes, aliasing and interpolation settings, effect modulation destinations and MPE input (reported). Its own block diagram is not published.

```mermaid
flowchart LR
  w1["osc 1 wavetable, warp"]:::dig --> xm["X-Mod: FM, PM, AM"]:::dig
  w2["osc 2: own wavetable, warp"]:::dig --> xm
  xm --> flt["filters"]:::dig --> fx["effects, modulatable"]:::dig
  mpe(["MPE input"]):::ext -.-> w1
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Microwave I oscillators | two wave oscillators per voice reading wavetables (81 selectable in OS 2.0, waves numbered up to 505, user waves 246–367), played by the ASIC | digital (Waldorf ASIC) | documented (SysEx 2.00; the ASIC on the schematic) |
| K2 | Microwave I filter, VCA | Curtis CEM filter chips, per voice; the newer analogue board uses the CEM 3387 | analogue | documented |
| K3 | Microwave II oscillators | two wavetable oscillators; waves of 128 8-bit samples, 64 waves to a table | digital (DSP56303) | documented; wave format reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| K4 | Microwave II filters, effects | two filters, then effects, all in the DSP | digital (DSP56303) | documented |
| K5 | Sample rate | Microwave II: 40 kHz | digital | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Microwave I: Motorola 68000 (32 MHz crystal on the digital board); Microwave II: MC68331 (CPU32 core) | documented (I, schematic); code (II: its on-chip module addresses, [A6](#A6)), also reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| P2 | DSP | Microwave I: none, a Waldorf ASIC; Microwave II: one DSP56303, three with the voice expansion; the OS addresses three host ports | documented (I); reported (II: [The Usual Suspects](https://theusualsuspects.io/technical/xenia)); three ports code |
| P3 | Program memory | Microwave I: two 27512 EPROMs, 128 KB, low and high byte; Microwave II: 512 KB flash, top boot block; the OS runs in place from it | documented (I); reported (II); in place code |
| P4 | RAM | Microwave I: 55257 static RAMs (32 KB each); Microwave II: 128 KB at 0x000000 for the CPU | documented (I); code (II), also reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| P5 | Voices | Microwave I: 8; Microwave II: 10, 30 with the voice expansion | documented (I, service voice test); reported (II) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68000 | Microwave I CPU | — | documented |
| H2 | 27512 × 2 | Microwave I program, low and high EPROM, socketed | not stated | documented |
| H3 | 55257 | Microwave I static RAM | not stated | documented |
| H4 | Waldorf ASIC | Microwave I wave generation | not stated | documented |
| H5 | CEM 3387 | Microwave I filter, newer analogue board | — | documented |
| H6 | MC68331 | Microwave II CPU: OS, MIDI on its serial port, panel, flash, DSP boot | on-chip modules at 0xFFFFF900 and up ([A6](#A6)–[A8](#A8)) | code; roles reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| H7 | DSP56303 | Microwave II sound; HDI08 host port to the 68331 | the main DSP (DSP1) at 0xFFFFE000; the two expansion DSPs at 0xFFFFD000 and 0xFFFFC000 ([A5](#A5)) | code; the main port agrees with [The Usual Suspects](https://theusualsuspects.io/technical/xenia) (reported) |
| H8 | MX29F400TTC-70 | Microwave II flash, 512 KB: a 256 KB image of the OS bank with the DSP code (128 KB), then a factory region of waves and sounds (128 KB) | 0x100000 | part reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)); contents code |
| H9 | PIC (part not given) | Microwave II LCD, 13 LEDs, 7 buttons | on the 68331's serial ports | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Memory map

Microwave II, OS 2.33, from the code (the 68331's view); the Microwave I's, from OS 2.0's code, [below](#microwave-i-os-20).

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | 0x000000–0x01FFFF | RAM, 128 KB: the exception vector table, copied here at boot, display buffer at 0x700, scanned key code at 0x7DA, mode flag at 0x3D90, device ID at 0x3DD6 | code |
| A2 | 0x100000–0x11FFFF | flash, OS bank, 128 KB: the `c0 de` header near 0x100100, the entry 0x1001A8, the 2.33 overlay to 0x11F658; the OS runs in place from here, not copied to RAM; the XOR-encoded DSP program at 0x11C000–0x11E11E, its decoder at 0x11EA80 | code |
| A3 | 0x120000–0x13FFFF | flash, factory region, 128 KB: waves and sounds, a flash signature at 0x120010; not in the update file | code |
| A4 | 0x1161A4, 0x116232 | the SysEx dispatcher and its data-type jump table ([D1](https://wiki.jamtronix.com/microwave/midi-documented/index.md#D1)) | code |
| A5 | 0xFFFFE000, 0xFFFFD000, 0xFFFFC000 | the three DSP56303 HDI08 host ports: 0xFFFFE000 the main DSP (DSP1), 0xFFFFD000 and 0xFFFFC000 the two expansion DSPs; ICR at +0, CVR at +1, ISR at +2, data at +4 | code |
| A6 | 0xFFFFF900 | 68331 ports | code |
| A7 | 0xFFFFFA00 | 68331 system integration module (SIM) | code |
| A8 | 0xFFFFFC00 | 68331 queued serial module (QSM): MIDI | code |

### Microwave I, OS 2.0

| ID | Range | Contents | Tag |
|---|---|---|---|
| MA1 | 0x00000–0x1FFFF | the two EPROMs, 128 KiB, the program run in place; the 68000 vector table at 0 | code |
| MA2 | 0x40000–0x4FFFF | work RAM: stack top 0x4FFFE; MIDI receive ring at 0x41DE0 (1 KiB), transmit ring at 0x421E0; wave staging buffer at 0x40DE0 | code |
| MA3 | 0x80000–0x8FFFF | battery-backed patch RAM: sounds from 0x80000 (64 and the edit buffer), multis from 0x85A00 (64), table blocks 0x8CB00–0x8D300, the global and MIDI settings near 0x8D381 with the SysEx device number at 0x8D385, user waves 0x8D400–0x8FE80, the run-time clock from 0x8FFF5 | code |
| MA4 | 0x100000 | the wave ASIC's write window: one 16-bit word a sample, the address stepping by itself; the bank and page latch is at 0x1C019A (bit 7 the write strobe), each voice's wave select at 0x1C0080 | code |
| MA5 | 0x1C0000–0x1C01FF | I/O: the MIDI ACIA (status 0x1C0100, data 0x1C0102); a second ACIA for the System Monitor (0x1C0104, 0x1C0106); panel keys and value wheel 0x1C0090; LCD 0x1C0088 and 0x1C008A, written only; LED strobe 0x1C008C; timer acknowledge 0x1C0192 | code; the chips behind them inferred |

### DSP56303 (Microwave II)

| ID | Space, address | Contents | Tag |
|---|---|---|---|
| A9 | P:$60 | HDI08 receive and transmit vectors | code |
| A10 | P:$80, P:$92 | transmit dispatch; host enable | code |
| A11 | P:$800, P:$87F, P:$8A0, P:$946 | effect kernels: chorus, delay, pan delay, crystal | code |
| A12 | Y:$400 | initialisation data | code |
| A13 | P `000000`–`01FFFF` | program memory, 128 K words; external SRAM for X and Y from `020000` | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Sources

Waldorf's service documentation for the Microwave I; a read of OS 2.33, [The Usual Suspects](https://theusualsuspects.io/technical/xenia) and [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib) for the Microwave II. Full list in [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md).
