# Yamaha TG77: hardware

No TG77 service manual was read. The connectors are from the TG77 owner's manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)); the CPU and program chips
from owners' reports in a [Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/);
the Yamaha chips' part numbers from [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/);
the SY77's board layout from [Sound On Sound, February 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT 1/2: L/MONO, R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | one effect group (documented) |
| IO2 | OUTPUT 3/4: L, R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | the other effect group (documented) |
| IO3 | INDIVIDUAL OUTPUT 1–8 | out | 1/4" jacks | eight mono unbalanced jacks | dry, unpanned elements (documented) |
| IO4 | PHONES | out | 1/4" stereo jack, front | stereo (two channels on one jack) | outputs 1 and 2 (documented) |
| IO5 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | documented |
| IO6 | DATA | in/out | card slot, front | MCD64 RAM card or a voice ROM card | documented |
| IO7 | WAVEFORM | in | card slot, front | waveform ROM card (more AWM2 waves) | documented |
| IO8 | CONTRAST | — | rear knob | LCD contrast | documented |
| IO9 | Power | in | mains cord | AC, 28 W | polarity not applicable (reported: [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |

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

Digital up to the three DACs, analogue after them. Which Yamaha chip does what is not stated in the sources used; the
roles below are the schematic's block names as an owner reported them in a
[Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/) (EGM, OPS,
M3, PAN), matched to the chips by inference.

```mermaid
flowchart LR
  panel([keys, slider, LCD, MIDI, cards]):::ext -.-> cpu["H8/532, 20 MHz crystal; EPROMs; battery RAM"]:::dig
  cpu -.-> eg["envelope chips (EGM)"]:::dig
  eg -.-> fm["AFM operators (OPS)"]:::dig
  eg -.-> awm["AWM2 sample voices"]:::dig
  wave["wave ROM 4 MB"]:::dig --> awm
  card([WAVEFORM card]):::ext --> awm
  fm --> dsp["effects, pan (M3, PAN)"]:::dig
  awm --> dsp
  dsp --> dac["YM3029 DAC x3"]:::conv --> outs["output amplifiers"]:::ana --> jacks([OUT 1–4, INDIVIDUAL 1–8, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice chips, stock firmware

A voice has one, two or four elements; each element is AFM or AWM2 and has its own filters and envelopes; an AFM
operator can take an AWM2 wave as its modulator (documented).

```mermaid
flowchart LR
  afm["AFM element: 6 operators, 45 algorithms, 16 waves"]:::dig --> flt["filters per element, with EGs"]:::dig
  awm["AWM2 element: 112 waves at 32 or 48 kHz"]:::dig --> flt
  awm -.-> afm
  flt --> amp["amplitude EG, pan table"]:::dig --> grp["output group 1 or 2"]:::dig --> fx["effects: 2 modulation, 2 reverb"]:::dig
  amp --> ind["individual output 1–8"]:::dig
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
| K1 | Oscillators | AFM: six operators, 45 algorithms, three feedback loops, 16 operator waves; AWM2: 112 16-bit waves | digital (Yamaha chips) | documented; details reported ([Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757)) |
| K2 | Filters | up to two per element, eight per voice, with resonance and their own EGs | digital | reported ([Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_TG77)) |
| K3 | Envelopes, LFO | six-segment AFM EGs, AWM2 EGs, a pitch EG, LFOs | digital | documented |
| K4 | Effects | four blocks: two modulation and two reverb, in several series and parallel modes | digital | documented |
| K5 | Converter, outputs | three four-channel YM3029 DACs for 12 jacks | converter, analogue | reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi H8/532 (HD6475328F10), 20 MHz crystal | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| P2 | Program memory | 27C010 EPROMs (1 Mbit each), or a 2 Mbit mask ROM | reported (the same thread) |
| P3 | RAM | battery backed, size not stated; the battery is a CR2032 | reported (the same thread) |
| P4 | Sound | 32 notes: 16 AFM and 16 AWM2; 16 parts; wave ROM 4 MB | documented; ROM size reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |
| P5 | Memory | two preset banks and 64 internal voices (four banks of 16), multis, and 64 more voices on a card | documented |
| P6 | Display | 240 × 64 dot LCD, backlit | documented |
| P7 | Size | 3U, 8 kg | reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD6475328F10 (H8/532) | CPU | — | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| H2 | M5M27C101K-12 or D27C010-120V10 (IC130–IC133 and others) | program EPROMs | — | reported (service manual parts, as quoted in the same thread) |
| H3 | YM7102 × 2, YM7103 × 2, YM7107 × 2, YM7119 × 2 | YM7107 is Yamaha's OPS3, the FM operator chip; YM7103 its EGM2, the envelope generator; YM7119 the AWM sample player with its digital filter; YM7102 is named PAN | — | reported (the chips and counts: [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/); the names, and the YM7119's role: [dtech.lv, Yamaha chips](https://www.dtech.lv/techarticles_yamaha_chips.html), for the SY77); inferred (the YM7107's and YM7103's roles, from the names) |
| H4 | YM3029 × 3 | four-channel DACs | — | reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |
| H5 | 74HC245 (IC101, IC102), 74ALS08 (IC140) | data buffers; a gate that reroutes the ROM selects on mask-ROM boards | — | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |

## Memory map

From the 1.02 code; no schematic was read.

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | `0x00000`–`0x3FFFF` | the 256 KB program image, loaded flat at 0: code mostly below `0x18000`, text and tables above | code |
| M2 | code pages 8 and D | far references that land back in the same image when masked with `0x3FFFF`, so they are mirrors | inferred |
| M3 | around `0xA802`–`0xA817` | the sound chips' address and data ports, by the code that streams to them (`0x82F9`); the page is not pinned, since ROM bytes fill `0xA800` in the flat load | code (accesses); page open |
| M4 | around `0xFF70`–`0xFF7F` | the on-chip serial port used for MIDI, read by the parser `0x17396`; on-chip registers and RAM take the top of page 0 (the image is `FF`-filled from `0xFF80`) | code; inferred (page) |
| M5 | around `0x50000`–`0x54000` | battery-backed work and patch RAM, by the code's references | inferred |

## Sources

The owner's manual for ports and features; owners' reports for the CPU and program chips; soundprogramming.net for
the Yamaha chips. Full list in [sources.md](https://wiki.jamtronix.com/tg77/sources/index.md).
