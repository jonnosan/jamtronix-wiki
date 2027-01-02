# Behringer Feedback Destroyer Pro DSP1124P: hardware

No service manual, schematic or board photo was used. Connectors and specifications are from the
[user's manual](https://archive.org/details/manualzilla-id-5948861) and the
[specification sheet](https://archive.org/details/manualsonline-id-4a539b93-ec0a-4799-afb0-6827a638f962); the
controller, the DSP and the memory map are read from the 1.4 firmware (code).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" TRS | servo-balanced, RF-filtered; 60 kΩ balanced, 30 kΩ unbalanced; −10 dBV or +4 dBu by a switch; +16 dBu maximum at +4 | an unbalanced plug is made up by 6 dB automatically (documented) |
| IO2 | Outputs L, R | out | XLR and 1/4" TRS | servo-balanced; 60 Ω balanced | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI, opto-isolated | documented |
| IO4 | Mains | in | IEC socket, fuse holder as voltage selector | 100–120 or 200–240 V AC by model, about 15 W | documented |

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

Analogue to the converters, digital between them. The controller and DSP are identified from the code; the
converter parts are not named.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> pre["servo-balanced input, level switch"]:::ana --> adc["24-bit sigma-delta ADC"]:::conv
  adc --> dsp["TI TMS57002 DSP, 46.875 kHz"]:::dig --> dac["24-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  panel([keys, jog wheel, MIDI]):::ext -.-> mcu["8051-family controller, 32 KB EPROM"]:::dig
  mcu -.-> dsp
  mcu -.-> ee["1 KB I²C EEPROM"]:::dig
  mcu -.-> led["2½-digit LED display, 24 filter LEDs, meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The processing as the manual describes it (documented); the analyser's place is our reading (inferred).

```mermaid
flowchart LR
  in["input L, R"]:::conv --> eng["two engines, left and right, or coupled"]:::dig
  eng --> bank["12 filters per channel: off, parametric, single-shot, auto"]:::dig --> out["output L, R"]:::conv
  ana["analyser: 1/60-octave bands against the whole signal"]:::dig -.-> bank
  in -.-> ana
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
| K1 | Filters | 12 per channel, each fully parametric: one of 31 ISO centres with a fine tune of 1/60-octave steps, bandwidth 1/60 to 2 octaves, gain −48 to +16 dB | digital | documented |
| K2 | Feedback detection | the band from 20 Hz to 20 kHz is split into 1/60-octave steps and each step's level compared with the whole signal; a difference beyond the sensitivity (−3 to −9 dB, default −6) sets a filter | digital | documented |
| K3 | Single-shot | a filter finds a feedback, then locks to its frequency, widening and deepening as needed | digital | documented |
| K4 | Auto | as single-shot, but when all auto filters are used the oldest is freed for new feedback | digital | documented |
| K5 | Engines | left and right work alone or coupled; coupling copies the active side to the other | digital | documented |
| K6 | Converters | 24-bit sigma-delta, 64/128× oversampling, 46.875 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | an 8051-family part of the 8032 class, running from the external EPROM; no external RAM | code |
| P2 | DSP | a TI TMS57002, a 24-bit DSP: its host-port protocol, its program format and its 46.875 kHz rate; the part is not named in the documents | code; documented (24-bit) |
| P3 | Program memory | a 32 KB 27C256 EPROM, data bits 3 and 4 crossed | code |
| P4 | Preset memory | ten presets and a fixed default, kept without a battery (documented), in a 1 KB I²C EEPROM driven bit by bit from port pins (code) | documented; code |
| P5 | Display | 2½-digit LED display with Hz, kHz, 1/60 and dB indicators; 24 filter status LEDs; two eight-LED meters | documented |
| P6 | Audio | 20 Hz–20 kHz −3 dB; noise over 94 dB unweighted; THD 0.0075 %; crosstalk under −76 dB | documented |
| P8 | Delay memory for the DSP | very probably none: the stock program never uses it, and the controller loads the family's memory test but never reads the answer, where the DSP1000P, DSP1224P and DSP1424P stop if it is wrong (code); [Edward d-tech](https://www.dtech.lv), who has dumped several of the family, calls it the one box seen without DRAM for the DSP (reported: the notes with the DSP1424P image in [the collection](https://archive.org/details/vintage-synth-firmware-collection)). No board has been seen | code; reported; inferred |
| P7 | Size, weight | 1U, 190.5 mm deep; about 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-family controller (8032 class) | panel, MIDI, presets, loading the DSP | internal RAM `0x00`–`0xFF` | code |
| H2 | TI TMS57002 | the filters and analyser | host port EXTMEM `0x00`/`0x10`/`0x20` | code |
| H3 | EPROM, 27C256 | the program and the DSP programs | CODE `0x0000`–`0x7FFF` | code |
| H4 | I²C EEPROM, 1 KB | presets and MIDI settings | not in the CPU's address space | code |

## Memory map

The controller's spaces, read from the code. Every `MOVX` reaches I/O, never RAM.

| ID | Space | Range | What | Tag |
|---|---|---|---|---|
| A1 | CODE | `0x0000`–`0x0025` | the 8051 vectors ([J4](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#J4)) | code |
| A2 | CODE | `0x0026`–`0x4188` | 8051 code and tables | code |
| A3 | CODE | `0x4189`–`0x7AD2` | unused, 14,666 bytes of zeros | code |
| A4 | CODE | `0x7B92`–`0x7E97` | the main TMS57002 program ([D1](#D1)) | code |
| A5 | CODE | `0x7E98`–`0x7F57` | the memory-test program ([D2](#D2)) | code |
| A6 | EXTMEM | `0x00`, `0x10`, `0x20` | the DSP host port: status, data, command | code |
| A7 | EXTMEM | `0x30`, `0x31` | the front-panel display latches | code |
| A8 | INTMEM | `0x40` on; `0x12` | the display buffer; the key latch | code |

## DSP programs

Loaded by the controller over the host port, with the TMS57002's own commands: `0x66` loads a program (three-byte
words), `0x62` coefficients (four-byte words), `0x6F` and `0xEF` end a load, `0xEA` and `0xFE` set up writes and
reads. Each program is the status words ST0 and ST1 and 256 instructions, 258 words in all; both disassemble with no
undecodable word.

| ID | Program | At | What it does | Tag |
|---|---|---|---|---|
| D1 | Main | `0x7B92` | **twelve second-order filters in series for each side**, the 24 bands, eight instructions each, carrying their rounding error forward; then, beside the signal path, two more filters a side and level followers the controller can read; no delay-memory instruction; ST0 `0248A2`, ST1 `000020` | code |
| D2 | Boot test | `0x7E98` | a short program that tests the delay memory, the same as the DSP1000P family's; here nothing reads its answer ([P8](#P8)) | code |

## Sources

The user's manual and the specification sheet; the 1.4 firmware for the parts and the map. Full list in
[sources.md](https://wiki.jamtronix.com/dsp1124p/sources/index.md).
