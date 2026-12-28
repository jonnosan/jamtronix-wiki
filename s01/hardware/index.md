# Akai S01: hardware

## I/O

From the manual's specification page and the reviews. The copy of the specification read is partly garbled; the
reviews settle the number of outputs.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Input | in | 1/4 inch jack (front) | mono, not stated whether balanced | gain switch: high −52 dBm or low −12 dBm; a REC LEVEL knob. Documented |
| IO2 | Output | out | 1/4 inch jack, front and rear | mono, not stated whether balanced | one mixed output, on both panels (reported: [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| IO3 | Headphones | out | stereo 1/4 inch jack (front) | the mono mix, presumably on both channels | documented; the signal inferred |
| IO4 | Foot switch | in | 1/4 inch jack | switch | starts playback or sampling (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)) |
| IO5 | MIDI IN 1, IN 2, OUT, THRU | in, out | 5-pin DIN | MIDI | one input at a time, chosen by a front-panel switch. Documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| IO6 | Floppy drive | — | 3.5 inch | 2DD, 2HD | documented |
| IO7 | Mains | in | IEC | 120 V, 220–230 V or 240 V AC by region, 15 W | documented |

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

The CPU is a Mitsubishi MELPS 740 running from two EPROMs (code); the sound chips are not identified. The manual's
signal diagram, restated: an input stage with gain, a 16-bit ADC, sample memory, an 8 times oversampling filter and a
DAC, two outputs and headphones (documented).

```mermaid
flowchart LR
  inp([input]):::ext --> pre["input stage, gain switch"]:::ana --> adc["16-bit ADC"]:::conv --> eng["sample playback, 8 voices: chips not identified"]:::dig
  mem["1 MB sample memory, 2 MB with EXM01"]:::dig --> eng
  midi([MIDI IN 1 or 2]):::ext -.-> uart["serial port"]:::dig -.-> cpu["MELPS 740 CPU"]:::dig
  rom["two 27C256: program, data"]:::dig -.-> cpu
  ctl([keys, knob, floppy]):::ext -.-> cpu
  cpu -.-> eng
  eng --> os["8 times oversampling filter"]:::dig --> dac["DAC"]:::conv --> out["output stage"]:::ana --> o([out, headphones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the unknown sound chip, stock firmware

```mermaid
flowchart LR
  subgraph CHIP["playback, program unknown"]
    direction LR
    rd["sample read: start, end, loop or one-shot"]:::dig --> p["pitch: coarse, fine, constant pitch"]:::dig --> a["level, release"]:::dig
  end
  m([MIDI notes, bank keys]):::ext -.-> rd
  a --> o([mono mix]):::ext
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

What the parameters do, from the reviews; how and in which chip is not known.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit linear at a fixed 32 kHz, mono; a trigger threshold of 0–100, 100 meaning start by hand | converter | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)); documented (16-bit) |
| K2 | Playback | 8 voices, one sample per bank | digital, chip not known | documented |
| K3 | Envelope | level and release only | digital | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| K4 | Filter, LFO, effects | none; the 8 times oversampling filter is the output filter | — | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)); documented |
| K5 | Loops | on, off or one-shot; set by hand, no crossfade | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| K6 | Mixer | one mono output | — | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Mitsubishi MELPS 740 (a 6502 derivative with its own instructions); exact part and clock not identified | code |
| P2 | Program memory | two 27C256 EPROMs, 32 KB each, not interleaved: the program at `0x8000`–`0xFFFF` in one, data tables in the other | code |
| P3 | Sample memory | 1 MB; 2 MB with the EXM01 board | documented |
| P4 | Sampling time | 15.625 s, 31.25 s expanded (the reviews); the copy of the manual read gives a first figure that does not match | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| P5 | Voices, samples | 8, 8 | documented |
| P6 | Display | three-digit LED display, LEDs in the parameter matrix, four LEDs as a record meter | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| P7 | Size, weight | 2U, 483 × 88 × 431 mm, 6.7 kg | documented |
| P8 | Price | £699 in 1992; £799 in Akai's February 1993 list | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Mitsubishi MELPS 740 family, part not identified | CPU; MIDI comes in through a serial receive register at `0x0018` | I/O registers in zero page | code |
| H2 | not identified | sound generation | — | — |
| H3 | 27C256 EPROM (the second chip of the dump) | program and vectors | `0x8000`–`0xFFFF` | code |
| H4 | 27C256 EPROM (the first chip of the dump) | data tables: its head is a run of records with a rising index byte (`0x14`, `0x15`, `0x16`, `0x17`, `0x19` …) and a value each | not found | code |

## Memory map

From the code of OS 1.0; no schematic, service manual or emulation was found. The program chip's 32 KB fit only at
`0x8000`, under the vectors.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x06`–`0x0F` | I/O registers set at reset by `LDM`; the voice timer writes `0x0A` and `0x0C` | code |
| A2 | `0x0018` | the serial port's receive register, read by the MIDI interrupt | code |
| A3 | `0x0044`, `0x0045`, `0x0050` | MIDI running status, the SysEx manufacturer ID, the data-byte count | code |
| A4 | `0x005b`/`0x005c`, `0x0069`, `0x008d`, `0x0096`, `0x0105` | the current-value registers SysEx and control changes write, the SysEx selector, the Akai command byte | code |
| A5 | `0x007A` | the voice counter, 0–5, of the voice timer interrupt | code |
| A6 | `0x0100` page | the stack, cleared at reset | code |
| A7 | `0x0106` | the unit's device ID for the Sample Dump Standard | code |
| A8 | `0x010f` on | the parameter records, with BCD bounds at `0x0112` and `0x0113`; 23-byte (`0x17`) records from `0x11F`, set up at reset | code |
| A9 | `0x8000`–`0xFFFF` | the program EPROM; reset enters at `0x8002`; about 40 % is used, the rest erased (`0xFF`) | code |
| A10 | `0xB30E` | the 24-entry table from SysEx selector to parameter slot | code |
| A11 | `0xFFD0`–`0xFFFF` | the interrupt vectors | code |
| A12 | the data EPROM | where the CPU sees it (a banked window or a data port) was not found | code |

## Interrupts

| ID | Vector | Handler | What it does | Tag |
|---|---|---|---|---|
| V1 | `0xFFFC` (reset) | `0x8002` | the reset path ([boot-and-firmware.md](https://wiki.jamtronix.com/s01/boot-and-firmware/index.md#boot-sequence)) | code |
| V2 | `0xFFF6` | `0xA748` | MIDI receive: running status, System Real-Time dropped, dispatch by status class through `0xA786` | code |
| V3 | `0xFFEE` | `0xB18A` | the voice and envelope timer, counting six voices, writing I/O `0x0A` and `0x0C`; the manual gives eight voices, and how the two counts relate was not found | code |
| V4 | two timer vectors | `0xB27F`, `0xB276` | timer interrupts, not decoded | code |
| V5 | `0xFFFA` (NMI) and most spare vectors | `0xB30D` | a bare `RTI`: the default for unused interrupts | code |
| V6 | `0xFFFE` (IRQ, BRK) | `0xFFFF` | erased: no handler | code |
| V7 | six vectors, `0xFFD0`–`0xFFDA` | `0xFFFF` | erased: no handler, not the `RTI` default | code |
| V8 | `0xFFDE` | `0x8002` | points into the reset and start-up code | code |

## Sources

The S01 operator's manual and the 1992 reviews; no service manual was found. The CPU, the chips' roles, the memory map
and the interrupts are from the OS 1.0 code. Details in [sources.md](https://wiki.jamtronix.com/s01/sources/index.md).
