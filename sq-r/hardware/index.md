# Ensoniq SQ-R: hardware

The connectors are from the SQ-R musician's manual (on
[ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html)). No service manual was used. Chips and
addresses are from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp), whose
SQ-1 and SQ-R ("sqrack") entries share one machine description, and from its board layout of an SQ-2; they are the
SQ-1 platform's, assumed for the SQ-R (inferred).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left/Mono, Right/Mono outputs | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | either alone gives mono (documented) |
| IO2 | Phones | out | stereo jack, front | stereo (two channels on one jack) | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | Thru passes In only (documented) |
| IO4 | Pedal/CV | in | 1/4" three-conductor jack | CVP-1 pedal, or 0–10 V DC on the tip; 68 kΩ, DC coupled, scanned every 32 ms | documented |
| IO5 | Card slot | in/out | Ensoniq cartridge, front | SC and ISC ROM cards, MC-32 and MC-64 RAM cards | documented |
| IO6 | Power | in | mains | AC | polarity not applicable (documented) |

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

Digital up to the DAC, analogue after it. The DAC (a TDA1541A) and the GLU gate arrays are from MAME's SQ-2 board
layout (reported) and assumed for the SQ-R (inferred).

```mermaid
flowchart LR
  panel([panel keys, LCD]):::ext -.-> duart["MC68681 DUART: MIDI, panel"]:::dig
  midi([MIDI In, Out]):::ext -.-> duart
  duart -.-> cpu["68000; 2 x 64 KB EPROM; battery RAM"]:::dig
  cpu -.-> otis["ES5505 OTIS"]:::dig
  wave["wave ROMs 2 x 512 KB"]:::dig --> otis
  card([card]):::ext -.-> cpu
  otis --> esp["ES5510 ESP effects"]:::dig
  cpu -.-> esp
  esp --> dac["TDA1541A DAC"]:::conv --> outs["output stages"]:::ana --> jacks([L, R, Phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the ES5505 and ES5510, stock firmware

```mermaid
flowchart LR
  cpu["68000 program: envelopes, LFOs, voice allocation"]:::dig -.-> osc["OTIS: 3 oscillators per voice, waves and transwaves"]:::dig
  osc --> flt["OTIS filters"]:::dig --> amp["amplifier, pan"]:::dig --> bus["output channels"]:::dig
  bus --> esp["ESP: reverb, chorus, flange, delay, distortion"]:::dig
  cpu -.-> esp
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
| K1 | Oscillators | three per voice, from over 100 sampled waves and nine transwaves | digital (ES5505) | documented; chip reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| K2 | Filter | the OTIS chip's filters per voice | digital (ES5505) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/es5506.cpp) has them in its ES5505 model) |
| K3 | Envelopes, LFO | computed by the 68000 | digital | inferred from the VFX family |
| K4 | Effects | one effects processor: reverb, chorus, flange, delay, distortion, compression, wah | digital (ES5510) | documented (types reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/sq-R)); chip reported |
| K5 | Converter, outputs | one stereo DAC, two outputs and phones | converter, analogue | documented (outputs); DAC reported for the SQ-2 |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000, 10 MHz in MAME's SQ-1 and SQ-R machine (the 32-voice models faster) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| P2 | Program memory | 128 KB: two 64 KB EPROMs | documented (size); parts reported |
| P3 | RAM | 64 KB work RAM, battery backed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| P4 | Sound | 21 voices (32 on the Plus/32); 8 parts; 100 ROM sounds, 80 internal, drum kits | documented in outline (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/sq-R)) |
| P5 | Display | 16 × 2 character LCD | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| P6 | Size | one rack unit, 3.97 kg | reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68000 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| H2 | EPROMs, 2 × 64 KB (upper, lower) | program | `C00000`–`C3FFFF` (a 256 KB window) | reported |
| H3 | Ensoniq ES5505 (OTIS) | sample playback, filters; also reads the analogue inputs | `200000`–`20001F` | reported |
| H4 | Ensoniq ES5510 (ESP) | effects DSP | `260000`–`2601FF` | reported |
| H5 | Motorola MC68681 | DUART: channel A MIDI, channel B the front panel | `280000`–`28001F`; interrupt level 3, vector `40` | reported |
| H6 | Wave ROMs, 2 × 512 KB | waves, shared with the SQ-1 | ES5505 bus | reported |
| H7 | RAM | work RAM, low and high | `000000`–`03FFFF`, `FF0000`–`FFFFFF` | reported |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)'s SQ-1 map
(reported).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`03FFFF` | work RAM, low; in supervisor program fetches the board maps the ROM here instead, for the reset vectors | reported |
| A2 | `200000`–`20001F` | ES5505 registers; its interrupt on autovector 1 | reported |
| A3 | `260000`–`2601FF` | ES5510 host registers | reported |
| A4 | `280000`–`28001F` | MC68681 DUART | reported |
| A5 | `330000`–`3BFFFF` | RAM, marked as sequencer memory with a question mark (the keyboards) | reported |
| A6 | `C00000`–`C3FFFF` | program ROM | reported |
| A7 | `FF0000`–`FFFFFF` | work RAM, high | reported |

## Sources

The musician's manual for ports; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) for chips and addresses. Full list in [sources.md](https://wiki.jamtronix.com/sq-r/sources/index.md).
