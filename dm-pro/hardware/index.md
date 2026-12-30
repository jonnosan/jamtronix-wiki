# Alesis DM Pro: hardware

No service manual or schematic was used. Connectors and specifications are from the
[reference manual](https://www.alesis.com/rscdn/1578/documents/DM_Pro_RefManual.pdf) and the
[product page](https://www.alesis.com/products/view/dm-pro-drum-module); the card interface from the
[SysEx specification](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN OUT L, R | out | 1/4" jacks | two mono unbalanced outputs, −10 dBV, making a stereo pair; the only outputs that carry the effects | balanced cables may be used (documented) |
| IO2 | STEREO AUX OUTS 1/2, SOLO AUX OUT 3, 4 | out | 1/4" jacks | four mono unbalanced outputs | documented |
| IO3 | PHONES (front) | out | 1/4" stereo jack | headphones, stereo, level by VOLUME | documented |
| IO4 | RCA aux inputs L, R | in | RCA | a stereo line input (−10 dBV) mixed into the main and headphone outputs | documented |
| IO5 | Trigger inputs | in | eleven 1/4" jacks | 16 triggers: five of the jacks carry two each | reported ([Sound On Sound](https://www.soundonsound.com/reviews/alesis-dm-pro)); 16 documented |
| IO6 | Hat pedal, aux pedal | in | 1/4" jacks | a switch or a continuous pedal each | documented |
| IO7 | MIDI In, Out/Thru | in; out | 5-pin DIN | MIDI | documented |
| IO8 | Card slot (front) | — | PCMCIA Type I | 5 V SRAM or flash cards, or Alesis ROM QCards; up to 8 MB a card | documented |
| IO9 | POWER | in | DIN socket from an external adapter | voltage and polarity not stated | documented |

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

Digital up to the DACs. No chip is identified; the boxes are the functions the documents name.

```mermaid
flowchart LR
  trig([16 trigger inputs, pedals]):::ext -.-> tcpu["trigger processor, its own program"]:::dig
  midi([MIDI, panel]):::ext -.-> cpu["main processor"]:::dig
  tcpu -.-> cpu
  cpu -.-> voice["64-voice sample playback"]:::dig
  rom["16 MB sound ROM"]:::dig --> voice
  card([PCMCIA card, up to 8 MB]):::ext --> voice
  voice --> fx["effects, as the Q20"]:::dig --> dac["20-bit DACs, 48 kHz"]:::conv --> outs([6 outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice and effects chips, stock firmware

```mermaid
flowchart LR
  drum["drum: up to 4 sounds, velocity layers"]:::dig --> mix["mix: level, pan, output, FX level, bus"]:::dig
  mix --> rev["reverb bus"]:::dig --> main["main outputs"]:::conv
  mix --> multi["multi-effects bus: delay, overdrive, EQ, chorus, flange, resonator"]:::dig --> main
  mix --> aux["aux outputs, dry"]:::conv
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
| K1 | Voices | 64 voices from a 16 MB ROM of more than 1,000 samples, plus card samples | digital | documented |
| K2 | Drums | up to four sounds each, 1,664 drum programs across banks, 128 user drums, 64 user kits | digital | documented |
| K3 | Effects | the Q20's engine: a reverb bus and a multi-effects bus, to the main outputs only | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/alesis-dm-pro)) |
| K4 | Converters | 20-bit DACs, 48 kHz | converter | documented |
| K5 | Triggers | 16 inputs with gain, velocity curves, crosstalk and thresholds, in four stored trigger setups | digital | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Main processor | not identified; its code is not 68000-family (code: almost no 68000 opcodes in either byte order), and it reads its 16-bit EPROM big-endian (inferred) | code; inferred |
| P2 | Trigger processor | not identified; its own program has a version number of its own | documented (the version); inferred (a processor) |
| P3 | Sound | 64 voices, 16 MB ROM, cards to 8 MB, up to 24 MB of samples at once | documented |
| P4 | Effects | the Q20's engine | documented |
| P5 | User memory | 64 kits, 128 drums, 64 effects, 4 trigger setups, the globals | documented |
| P6 | Display | a custom graphic LCD | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | main processor; program on a 27C4002 EPROM (512 KB, 16 bits wide, socketed) | — | code (size); reported (part, socket) |
| H2 | not identified | trigger processor; program on a 27C512 EPROM (64 KB, socketed) | — | code (size); reported (part, socket) |
| H3 | Am29F040-compatible flash, on the card | user samples and banks | card sectors 0–63 | documented |

## Memory map

Not known for the processors. A card is addressed as up to 64 sectors of 1 KB blocks, 128 blocks a sector
(documented).

## Sources

Alesis's documents only. Full list in [sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md).
