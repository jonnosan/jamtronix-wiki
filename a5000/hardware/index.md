# Yamaha A3000, A4000 and A5000: hardware

The connections are from Yamaha's manuals. The chips and addresses of the A4000/A5000 are those the
[A-Series emulator](https://github.com/finny76/A5005-FB) project found in the firmware and in the service manual's parts list
([technical notes](https://github.com/finny76/A5005-FB/blob/main/README_Technical.md), [findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md));
every I/O address below is referenced in the 1.50 master image read here (code). Nothing comparable was found for the A3000.

## I/O

All rows: documented (Yamaha's owner's manuals, D1 and D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | STEREO OUT L/MONO, R | out | jack | mono unbalanced each (not stated; inferred) | main outputs |
| IO2 | ASSIGNABLE OUT | out | jack | a pair (A4000/A5000); the A3000 has four outputs in all | per sample, or the analogue input passed through |
| IO3 | PHONES | out | jack | stereo | front |
| IO4 | INPUT L, R | in | jack | line or mic, mono or stereo | front; can also be passed straight to the outputs (A/D In) |
| IO5 | MIDI IN, OUT, THRU (A4000); IN-A, IN-B, OUT, THRU-A, THRU-B (A5000) | in, out | 5-pin DIN | MIDI | the A5000 has 32 receive channels |
| IO6 | SCSI | in, out | half-pitch 50-pin | SCSI | disks, CD-ROM, removable drives; the A3000's is the same type |
| IO7 | Internal drive bay | — | IDE (A4000/A5000, cable supplied), SCSI (A3000) | hard disk or ZIP | documented; [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000) also mentions internal SCSI |
| IO8 | Floppy drive | in, out | built in | 3.5-inch, 1.44 MB HD and 720 KB DD | can be swapped for a ZIP drive (A4000/A5000) |
| IO9 | AIEB1 option: OPTICAL IN/OUT, DIGITAL IN/OUT | in, out | optical; RCA | S/PDIF; in at 32, 44.1 or 48 kHz, out at 44.1 kHz | option board |
| IO10 | AIEB1 option: ASSIGNABLE OUT AS1–AS6 | out | jack | three pairs | option board |
| IO11 | Mains | in | IEC inlet | AC | internal supply, so no DC polarity applies |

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

Digital from the converter in to the converters out. This is the A4000; the A5000 adds a second CPU and SWP30B, whose output joins the first
chip's mix (reported: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).

```mermaid
flowchart LR
  in([INPUT L, R]):::ext --> adc["PCM1800 A/D"]:::conv --> spf["SPF gate array"]:::dig
  dig([AIEB1 digital in]):::ext --> spf
  spf -.-> cpu["SH7043A (SH-2)"]:::dig
  cpu --> ram["sample DRAM, SIMMs to 128 MB"]:::dig
  disk([SCSI, IDE, floppy, panel, MIDI]):::ext -.-> cpu
  ram --> swp["SWP30B: voices, filters, effects"]:::dig
  cpu -.-> swp
  swp --> dac["D/A"]:::conv --> out([stereo and assignable outs]):::ext
  swp --> dout([AIEB1 digital out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the SWP30B, stock firmware

The OS sets up the tone generator; the chip's insides are not published. The blocks below are the parameters the manual offers for each sample.

```mermaid
flowchart LR
  subgraph SWP["SWP30B, as the OS uses it"]
    direction LR
    w["sample playback, loops"]:::dig --> f["filter, two per sample"]:::dig --> eq["EQ"]:::dig --> a["amplitude"]:::dig --> fx["effects, 3 (A4000) or 6 (A5000)"]:::dig
    eg["amplitude, filter, pitch EGs"]:::dig -.-> a
    lfo["LFO"]:::dig -.-> f
  end
  fx --> o([outputs]):::ext
  class SWP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Sample playback | AWM2, 16-bit samples in RAM; 64 voices (A3000, A4000) or 126 (A5000) | digital, SWP30B on the A4000/A5000 | documented; reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/README_Technical.md)) |
| K2 | Filter | digital, low-pass, high-pass, band-pass and notch types; 16 types on A3000 Version 2 | digital | reported ([Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000-v2)) |
| K3 | EGs, LFO | amplitude, filter and pitch EGs and an LFO per sample; a program LFO that can follow MIDI clock | digital | documented |
| K4 | Effects | three blocks (A3000, A4000) or six (A5000); usable on the analogue input alone | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| K5 | Total EQ | four bands on the stereo and phones outputs | digital | documented |
| K6 | Input | PCM1800 converter and a gate array that takes it, or the digital input, into memory by DMA | converter | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| K7 | Analogue filter or VCA | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | A4000: one Hitachi SH7043A (SH-2), whose clock they take as 28 MHz; A5000: two. A3000: not found | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/README_Technical.md), [findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (big-endian SH-2 images with an SH-2 vector table, one for each CPU) |
| P2 | Program memory | flash, two 28F800B5 chips (A4000/A5000); EPROMs (A3000) | reported ([A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md), [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_A3000)) |
| P3 | Sample memory | A3000 2 MB, A4000/A5000 4 MB on board; 72-pin SIMMs in pairs to 128 MB | documented |
| P4 | Sampling | 16-bit; 44.1, 22, 11 and 5 kHz, the lower three also as noisy "LoFi" variants; 32 MB the largest sample | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| P5 | Voices, parts | A3000 64 and 16; A4000 64 and 16; A5000 126 and 32 | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| P6 | Display | A3000: two-line display; A4000/A5000: graphic LCD (SED1335 controller) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000), [A-Series emulator](https://github.com/finny76/A5005-FB)) |
| P7 | Controls | five push knobs (encoders), F1–F6, mode keys | documented |

## Chips

All rows are A4000/A5000 and come from the [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) project; each address was found referenced in the 1.50 master image.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi SH7043A (HD6437043AE00F in the A5000 parts list) | master CPU; a second one on the A5000 | — | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| H2 | Yamaha SWP30B | tone generator and effects; a second on the A5000 | `0xD80000`–`0xD81FFF` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H3 | 2 × 28F800B5 | program flash, 32-bit wide | `0x000000`; the OS from `0x040000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H4 | Fujitsu MB89352 | SCSI controller | `0x800000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H5 | NEC D65636 ("SPF") | audio input gate array | `0x880000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H6 | NEC D65621 ("SMI") | sample memory interface | `0x980000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H7 | IDE / ATAPI interface | internal drive | `0xC80000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| H8 | SED1335 | LCD controller | `0xE80000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB)); code (referenced in the 1.50 image) |
| H9 | PCM1800 | input A/D converter | — | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| H10 | 2 × CY7C136 | dual-port RAM between the A5000's two CPUs | `0x400000` | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |

## Memory map

The master CPU's map, A4000/A5000, as the emulator project reads the firmware; every base below is referenced in the 1.50 master image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000` up | flash; boot block below `0x040000`, the OS above | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A2 | `0x800000`, `0x880000`, `0x980000` | SCSI, audio input, sample memory interface | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A3 | `0xA00000`–`0xA00003` | panel keys (three rows) and encoder latches | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A4 | `0xB80000` | key LEDs, active low | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A5 | `0xC80000` | IDE / ATAPI | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A6 | `0xE00000`–`0xE00005` | floppy controller and its DMA port | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A7 | `0xF80003` | jumper or DIP byte: bit 3 debug console, bit 2 first serial channel | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A8 | `0x400000` | dual-port RAM to the A5000's second CPU | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A9 | `0xD80000`–`0xD81FFF` | SWP30B | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |
| A10 | `0xE80000` | SED1335 LCD controller | reported ([A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)); code (referenced in the 1.50 image) |

Both MIDI ports are the SH-2's own serial channels, at 31,250 baud (reported: [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)).

## Sources

The owner's manuals for connections and specifications; the [A-Series emulator](https://github.com/finny76/A5005-FB) project for chips and
addresses. Details in [sources.md](https://wiki.jamtronix.com/a5000/sources/index.md).
