# Korg M1R: hardware

No M1R service manual was used. The connectors are from the M1R owner's manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/korg/korg-m1r/)); chips and addresses from the
[MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp), which covers the M1, M1 EX, M1R
and M1R EX with one board description, and from the M1 emulators [tfraudet/za0](https://github.com/tfraudet/za0) and
[Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1). The M1R's board is assumed to match the M1's
except for the keyboard scanner (inferred).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT 1/L, 2/R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | the effects' outputs (documented) |
| IO2 | OUTPUT 3, 4 | out | 1/4" jacks | two mono unbalanced jacks | dry, or mixed into 1 and 2 by pan (documented) |
| IO3 | PHONES | out | 1/4" stereo jack, front | stereo (two channels on one jack) | outputs 1 and 2 (documented) |
| IO4 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | documented |
| IO5 | ASS. PEDAL/SW 1, 2 | in | 1/4" jacks | pedal or footswitch | assigned in Global (documented) |
| IO6 | PROG/SEQ DATA | in/out | card slot, front | MCR-03 RAM card or a ROM program card (a Bee Card format) | documented; format reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| IO7 | PCM DATA | in | card slot, front | PCM (multisound) ROM card | documented |
| IO8 | Power | in | mains cord | AC, 11 W | polarity not applicable (documented) |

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

Digital up to the DAC board, analogue after it. The DAC board's parts are not in the sources used here; the M1's has a
16-bit converter with sample-and-holds and filters ([tfraudet/za0](https://github.com/tfraudet/za0), reported).

```mermaid
flowchart LR
  panel([keys, dial, LCD, MIDI, cards]):::ext -.-> cpu["NEC V50, 16 MHz; 2 x 27C512; 64 KB battery RAM"]:::dig
  cpu -.-> tg["TG MB87402 x2"]:::dig
  rom["PCM ROM 4 MB"]:::dig --> tg
  card([PCM card]):::ext --> tg
  tg --> vdf["VDF MB87404 x2"]:::dig --> mde["MDE MB87405 effects"]:::dig
  cpu -.-> vdf
  cpu -.-> mde
  mde --> dac["16-bit DAC, 4 channels"]:::conv --> outs["filters, amplifiers"]:::ana --> jacks([OUT 1–4, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the TG, VDF and MDE chips, stock firmware

Korg calls it AI synthesis: a PCM oscillator, a filter and an amplifier per voice, with envelopes and LFOs computed by
the V50 (documented in outline; the split between CPU and chips reported by [tfraudet/za0](https://github.com/tfraudet/za0)).

```mermaid
flowchart LR
  cpu["V50 program: EGs, LFOs, voice allocation"]:::dig -.-> osc["TG: PCM playback, 16 or 32 oscillators"]:::dig
  osc --> vdf["VDF: low-pass filter"]:::dig --> vda["VDA: amplifier, pan"]:::dig
  vda --> bus["4 buses A, B, C, D"]:::dig --> fx["MDE: two effects, 33 types"]:::dig
  cpu -.-> vdf
  cpu -.-> fx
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
| K1 | Oscillators | PCM multisounds, 16 voices of one oscillator or 8 of two | digital (TG) | documented |
| K2 | Filter | VDF low-pass with its own envelope; no resonance | digital (VDF) | documented |
| K3 | Amplifier | VDA with envelope and pan | digital | documented |
| K4 | Envelopes, LFOs | computed by the V50 and written to the chips | digital (V50) | reported ([tfraudet/za0](https://github.com/tfraudet/za0)) |
| K5 | Effects | two multi-effects with 4 inputs and 4 outputs, 33 types | digital (MDE) | documented; type count reported ([luginf/Me-1-synth](https://github.com/luginf/Me-1-synth)) |
| K6 | Converter, outputs | 16-bit DAC, four analogue outputs with low-pass filters | converter, analogue | reported ([tfraudet/za0](https://github.com/tfraudet/za0)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V50 (µPD70216), 16 MHz (32 MHz crystal halved) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| P2 | Program memory | 128 KB: two 27C512 EPROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| P3 | RAM | 64 KB, battery backed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| P4 | Sound | 16 voices; PCM 2 M words (4 MB) at 16 bits; 100 programs and 100 combinations (or 50 and 50 with more sequencer memory) | documented |
| P5 | Sequencer | 10 songs, 100 patterns, 8 tracks, up to 7700 notes | documented |
| P6 | Display | 40 × 2 character LCD, backlit; HD44780 controller | documented; controller reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| P7 | Size | 430 × 405 × 88 mm, 5.9 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V50 (µPD70216) | CPU, with its own timers, DMA, interrupts and serial unit | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| H2 | 27C512 × 2 (IC23 high, IC32 low) | program | `E0000`–`FFFFF` | reported |
| H3 | MB87402 (TG), two | tone generators | I/O `1000`–`11FF` | reported |
| H10 | Names and rate | Korg's names for the set are TGI (MB87402), TGII (MB87403A), VDF (MB87404) and MDE, "Multi Digital Effects" (MB87405), run at 31.25 kHz. The MB87403A is not in the MAME list this table follows | — | reported ([dtech.lv, Korg chips](https://www.dtech.lv/techarticles_korg_dsps.html)) |
| H4 | MB87404 (VDF 1, VDF 2) | filters; each has its own table ROM | I/O `0100`, `0200` | reported |
| H5 | MB87405 (MDE) | effects | I/O `0500`–`0503` | reported |
| H6 | M58990P-1 | analogue-to-digital converter for controls | I/O `0900` | reported |
| H7 | Sony CXD1095 | parallel I/O: panel keys, card status, chip resets | I/O `0A00`–`0A0F` | reported |
| H8 | HD44780 | LCD controller | I/O `0B00` | reported |
| H9 | RAM, 64 KB | program, combination, sequence and global memory | `00000`–`0FFFF` | reported |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp), where most I/O entries
are comments and not yet emulated (reported).

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | memory `00000`–`0FFFF` | battery RAM | reported |
| A2 | memory `50000`–`5FFFF` | memory card, 32 KB on the low byte lane (a comment) | reported |
| A3 | memory `E0000`–`FFFFF` | program EPROMs | reported |
| A4 | I/O `0100`, `0200` | VDF 1, VDF 2 | reported |
| A5 | I/O `0500`–`0503` | MDE | reported |
| A6 | I/O `0900`, `0A00`, `0B00` | ADC, PIO, LCD | reported |
| A7 | I/O `1000`–`11FF` | TG | reported |

## Sources

The M1R owner's manual for ports and figures; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp),
[tfraudet/za0](https://github.com/tfraudet/za0) and [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1) for chips. Full list in [sources.md](https://wiki.jamtronix.com/m1r/sources/index.md).
