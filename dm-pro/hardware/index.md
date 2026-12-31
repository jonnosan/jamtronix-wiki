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
| P1 | Main processor | Hitachi H8/510 (H8/500 family, 16-bit, big-endian), 24 MHz crystal, at U8 | documented ([the service manual's schematic](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html)); code (big-endian: the image reads in the CPU's order only with each word's bytes swapped) |
| P2 | Trigger processor | not identified; its own program has a version number of its own | documented (the version); inferred (a processor) |
| P3 | Sound | 64 voices, 16 MB ROM, cards to 8 MB, up to 24 MB of samples at once | documented |
| P4 | Effects | the Q20's engine | documented |
| P5 | User memory | 64 kits, 128 drums, 64 effects, 4 trigger setups, the globals | documented |
| P6 | Display | a custom graphic LCD | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi H8/510, U8 | main processor: panel, MIDI, card, the voice chip's host | — | documented ([the service manual's schematic](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html)) |
| H2 | not identified | trigger processor; program on a 27C512 EPROM (64 KB, socketed) | — | code (size); reported (part, socket) |
| H3 | Am29F040-compatible flash, on the card | user samples and banks | card sectors 0–63 | documented |
| H4 | 27C4002 EPROM, U17 | the main program, 512 KB on the 16-bit bus | — | documented ([the service manual's schematic](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html)); reported (socketed, the image's notes) |
| H5 | KM681000 SRAM, 128 K × 8, U14 | user memory, battery-backed | — | documented ([the service manual's schematic](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html)) |
| H6 | Alesis "SG2" ASIC, U35, 24.576 MHz | voice and effects engine: a host port to the H8/510, its own bus to the sample ROM, effects DRAMs and the converters; the QSR's SG family ([qsr](https://wiki.jamtronix.com/qsr/index.md)) | — | documented ([the service manual's schematic](https://www.manualslib.com/manual/2787947/Alesis-Dm-Pro.html)); inferred (the family) |

## Memory map

Main processor, from its code (offsets in the byte-swapped image). Its on-chip registers are not at the
generic H8/510 addresses. A card is addressed as up to 64 sectors of 1 KB blocks, 128 blocks a sector
(documented).

| ID | Address | What | Tag |
|---|---|---|---|
| M1 | from 0x00000 | vector table, 4 bytes an entry: reset → 0x001F4; NMI (0x2C), IRQ0–7 (0x80–0x9C) and the timers (0xA0–0xB8) | code |
| M2 | 0x0D4, 0x0E4 | two serial-receive vectors, to 0x00D95 and 0x00E70; both handlers read 0xFE8B | code |
| M3 | 0xFE80–0xFF1F | the chip's register block; port set-up at 0xFF00–0xFF17 | code |
| M4 | 0xFE88–0xFE8B | a serial port: 0xC2 written to 0xFE89 at reset (0x00209), status read at 0xFE8A, data at 0xFE8B; it carries MIDI | code; inferred (MIDI) |
| M5 | 0x1178–0x1577 | the MIDI receive ring in SRAM, 1 KB; write pointer at 0x00AA, read pointer at 0x00AC | code |
| M6 | 0x0BF89 | channel-message dispatch: status in 0x013F, data in 0x0140–0x0141, the status's high nibble picks the handler; SysEx is one of its entries | code |
| M7 | 0x16114 | the main program's entry after start-up | code |


## Sources

Alesis's documents only. Full list in [sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md).
