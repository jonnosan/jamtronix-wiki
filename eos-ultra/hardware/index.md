# E-mu EOS Ultra series: hardware

## I/O

For the E4XT Ultra unless stated; the other models differ as in the comparison chart (documented) and the reviews.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main and submix outputs | out | 1/4-inch jack | mono balanced each | 8 (E5000 Ultra: 4), 16 with the 8-output expander (E5000: 12) (documented: comparison chart) |
| IO2 | Sample inputs | in | 1/4-inch jack | mono balanced each | 20-bit sigma-delta converters (reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |
| IO3 | AES/EBU in and out, word clock | in, out | XLR, BNC | digital audio, word clock | on the D-WAM board: standard on E4XT and E-Synth Ultra, option 6862 on the others (documented) |
| IO4 | MIDI A In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | all models (documented) |
| IO5 | MIDI B In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | on the D-WAM board (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-e4xt-ultra)) |
| IO6 | ASCII keyboard | in | PC-AT keyboard | keyboard | on the D-WAM board (reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |
| IO7 | SCSI | in, out | 50-pin | SCSI | a second port as option 6865 (documented) |
| IO8 | ADAT | in, out | optical | 8 in, 16 out | option 6861 (documented) |
| IO9 | Internal drives | — | SCSI (6301) or IDE (6303) | hard disk | 3.2 GB fitted in the E4XT Ultra (documented) |
| IO10 | Floppy drive | in, out | built in | 3.5-inch HD | (documented) |
| IO11 | Mains | in | IEC | not stated | (documented) |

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

Digital from the ADC to the DACs. Parts from the Ultra parts list in E-mu's technical documents (documented).

```mermaid
flowchart LR
  panel([panel, ASCII keyboard]):::ext -.-> kchip["K-chip"]:::dig -.-> cpu["ColdFire 5206"]:::dig
  io([MIDI, floppy, SCSI]):::ext -.-> per["85C80, 82078"]:::dig -.-> cpu
  cpu -.-> fpga["Altera FLEX 6016 FPGA"]:::dig
  cpu -.-> g["2 × G2.0 chip"]:::dig
  in([inputs]):::ext --> adc["CS5335 ADC"]:::conv --> g
  g <--> ram["sample SIMMs, up to 128 MB"]:::dig
  g --> h["4 × H1.5 chip, filters"]:::dig --> fx["EMU8000 effects"]:::dig --> dac["4 × CS4329 DAC"]:::conv --> outs([outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Where the FPGA sits in the sound path, and how the EMU8000 is joined to the buses, are not shown in any source read; the order
above is inferred from the Classic board in [e6400/hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md).

### Logical: inside the G-chip, H-chips and EMU8000, stock firmware

```mermaid
flowchart LR
  subgraph V["one of 64 or 128 voices"]
    direction LR
    s["sample playback"]:::dig --> f["Z-plane filter, 21 types"]:::dig --> a["amplifier, pan"]:::dig
    e["3 envelopes, 2 LFOs, 24 cords"]:::dig -.-> s & f & a
  end
  a --> bus["Main and 3 sub buses"]:::dig
  bus --> fa["effect A: reverbs, delays"]:::dig
  bus --> fb["effect B: modulation, distortion"]:::dig
  fa & fb --> o([outputs]):::ext
  class V box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Effects A (44 reverb and delay types) and B (32 modulation and distortion types) on four buses (reported:
[Sound On Sound](https://www.soundonsound.com/reviews/emu-e4xt-ultra)); 21 filter types (reported:
[Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)). The RFX-32 card adds two E-mu R-chips: up to 16 stereo
effects on 14 buses, a mixer and a patchbay (reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-rfx32)).

### Logical: modified firmware

The unofficial [EOS 4.71-beta2](https://github.com/rfidmusic/EOS-4.71-beta) changes the voice: Fuzz filters that drive the
H-chip into overload, sample slicing, wavetable scanning by a cord, tempo-synced LFOs, a balanced pan (reported). Builds 1 and 2
also had filters modelled on the CEM3320, dropped in build 3.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 64 standard, 128 with option 6860 (standard on the E4XT Ultra; not possible on the E5000) | digital (G-chip) | documented |
| K2 | Filters | one per voice | digital (H-chip) | documented |
| K3 | Effects | two stereo processors, 24-bit | digital (EMU8000); RFX-32 option (R-chips) | documented; reported |
| K4 | Sampling | stereo, 20-bit converters | converter | reported ([Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |
| K5 | Outputs | stereo DACs, balanced | converter, analogue | documented |
| K6 | Sound ROM and flash | four sound-ROM SIMM places; E-Synth (6870) and Orbit/Phatt (6871) 16 MB ROMs; 16 MB flash (6876) | digital | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | ColdFire 5206, 3.3 V | documented (parts list) |
| P2 | CPU, as read from the code | ColdFire: the 4.70 reset code sets the ColdFire base registers MBAR and RAMBAR by `movec` (code); MCF5206e (ColdFire V2), big-endian (reported: [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)) | code; reported |
| P3 | CPU RAM | 8 MB, about 4 MB usable | documented (EOS 4.0 manual) |
| P4 | Sample RAM | 72-pin SIMMs, two places, up to 128 MB; as shipped 64 MB (E4XT), 16 MB (E-Synth, E6400), 4 MB (E5000) | documented |
| P5 | Display | 240 × 64 LCD; green on the E5000 | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |
| P6 | Case | 3U rack, all models | reported ([Sound On Sound](https://www.soundonsound.com/reviews/emu-e5000-ultra)) |
| P7 | Prices | E4XT Ultra £2,799 (1999); E4 Platinum £4,149 (2002); UK, with VAT | reported ([Sound On Sound](https://www.soundonsound.com/reviews/emu-e4xt-ultra), [Sound On Sound](https://www.soundonsound.com/reviews/emu-rfx32)) |

## Chips

From the Ultra main board parts list (documented). Chip-select addresses are from the 4.70 code (reported:
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md)).

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | ColdFire 5206 (U65) | CPU | registers at `0x20000000` | documented; code (address, set at reset) |
| H2 | Altera FLEX 6016 (U45), an E-mu-programmed part | FPGA, loaded at boot | — | documented |
| H3 | 2 × E-mu G2.0-chip | sound engine | — | documented |
| H4 | 4 × E-mu H1.5-chip | digital filters | — | documented |
| H5 | E-mu K-chip | panel | — | documented |
| H6 | EMU8000 (U29) | effects | — | documented |
| H7 | 85C80 | SCSI and serial controller | — | documented |
| H8 | 82078 | floppy controller | — | documented |
| H9 | CS4329 × 4, CS5335 | 20-bit stereo DACs, 20-bit stereo ADC | — | documented |
| H10 | Digital audio receiver; CY2292 clock generator; TLC2932 PLL | digital in, clocks | — | documented |
| H11 | 93C46 | settings EEPROM | — | documented |
| H12 | 1 K × 9 FIFO; 256 K × 4 DRAM | — | — | documented |
| H13 | Programmed PLD IP1030 | glue logic | — | documented |
| H14 | PC-AT keyboard controller | ASCII keyboard | chip select `0x03700000` | reported |

## Memory map

From the 4.70 reset code: the rows marked code were read from the bytes at the entry `0x20602`; the rest is reported by
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000000`–`0x0001FFFF` | flash on chip select 0: the boot loader | reported |
| A2 | `0x00020000` up | flash: EOS, run in place; entry `0x00020602` | code (entry); reported |
| A3 | `0x02000000`, `0x03000000`, `0x04000000`, `0x05000000`, `0x06000000`, `0x08000000` | other chip selects; `0x03000000` the most used I/O, `0x08000800` much used | reported |
| A4 | `0x10000000`–`0x107FFFFF` | 8 MB OS DRAM; the vector base and the first stack at `0x10000000`, then the stack at `0x10800000` | code (vector base, stacks); reported (size) |
| A5 | `0x107FE000` | 8 KB on-chip SRAM (RAMBAR) | code |
| A6 | `0x20000000` | ColdFire module registers (MBAR) | code |
| A7 | `0x10200000` | where the boot loader unpacks the image and checks its sum before writing flash | reported |

**Disk units in 4.70**, loaded at `0x20000`.

All rows: reported ([rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/disk_units.md)), unless a row says otherwise.

| ID | Item | What is reported |
|---|---|---|
| U1 | Units | 0–44, SCSI ID × 4 + partition; SCSI ID 11 is the floppy drive; a drive letter maps to a unit as (letter − A) div 4 |
| U2 | Driver | one generic block driver, `0x7F8B8`, serves every unit through two identical tables of 45 records of 22 bytes, `0x7F9CE` and `0x7FDAC` |
| U3 | Floppy and SCSI | the floppy driver `0x41B30`; SCSI read `0x1133B8` (CDB `08`/`28`) and write `0x113470` (`0A`/`2A`) |
| U4 | State | 0x8A bytes per SCSI ID from `0x1030CE5C`; a flag at `0x102BFF44` makes the driver skip the partition offset |

The disk strings ("No Floppy Disk", "Floppy CRC Error", "Disk Write Protected", "Mounting IDE drive", "Mounting SCSI drive") are in
the 4.70 image (code).

## Sources

E-mu's *EOS Technical Documents* (Ultra parts list and schematic SK10485, boot diagnostics) and comparison chart; the 4.70
image's reset code; [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) for the other addresses. Details in [sources.md](https://wiki.jamtronix.com/eos-ultra/sources/index.md).
