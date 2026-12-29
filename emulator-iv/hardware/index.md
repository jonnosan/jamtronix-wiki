# E-mu Emulator IV and e64: hardware

## I/O

From the EIV manual's specifications (documented) unless tagged otherwise.

All rows: documented (the EIV manual's specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main outputs L, R | out | XLR and 1/4-inch TRS, the same signal | mono balanced each | +4 dBu; the e64 has the jacks only (reported: [Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| IO2 | Submix outputs 1–3 | out | 1/4-inch TRS | mono balanced each | six outputs in three pairs |
| IO3 | Sample inputs L, R | in | 1/4-inch jack | mono each | −10 to +50 dB gain in software; input impedance 4 kΩ in the manual, 10 kΩ in [Sound On Sound](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html) |
| IO4 | Digital in, out | in, out | XLR | AES/EBU or S/PDIF, set in software | |
| IO5 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | a second MIDI In on the option card (EIV) |
| IO6 | SCSI | in, out | 2 × 50-pin | SCSI, termination switched in software | |
| IO7 | ASCII keyboard | in | PC-AT keyboard | keyboard | connect before power-on |
| IO8 | Expansion slots | — | 3 on the rear (EIV only) | MIDI card, effects card, outputs | none on the e64 (reported: [Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| IO9 | Floppy drive | in, out | built in | 3.5-inch HD | |
| IO10 | Mains | in | IEC | 100–240 V AC, 50/60 Hz, under 50 W | |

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

Digital from the input converter to the DACs. Parts from the EIV digital and analogue board parts lists in E-mu's technical
documents (documented).

```mermaid
flowchart LR
  panel([panel, ASCII keyboard]):::ext -.-> kchip["K-chip, panel scan"]:::dig -.-> cpu["68C020, 25 MHz"]:::dig
  midi([MIDI, floppy, SCSI]):::ext -.-> io["68901 MFP, 82078, 85C80"]:::dig -.-> cpu
  flash["Intel flash: boot block, OS (3.00b fits 1 MB)"]:::dig -.-> cpu
  cpu -.-> g["2 × G2.0 chip, 128 voices"]:::dig
  in([inputs]):::ext --> adc["16-bit sigma-delta ADC"]:::conv --> g
  dig([AES/EBU in]):::ext --> g
  g <--> ram["sample SIMMs, up to 128 MB"]:::dig
  g --> h["4 × H1.5 chip, Z-plane filters"]:::dig --> dac["8 × 18-bit DAC"]:::conv --> out["SSM2142 line drivers"]:::ana --> outs([main, submix]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

How the G-chips and H-chips share the work is inferred from the later board's code in [e6400/hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md).

### Logical: inside the G-chip and H-chips, stock firmware

```mermaid
flowchart LR
  subgraph V["one of 128 voices"]
    direction LR
    s["sample playback, pitch over 10 octaves"]:::dig --> f["Z-plane filter"]:::dig --> a["amplifier, pan"]:::dig
    e["3 envelopes, 2 LFOs"]:::dig -.-> f & a
    c["patch cords"]:::dig -.-> s & f & a
  end
  m([MIDI, wheels, pedals]):::ext -.-> c
  a --> mix["main and submix buses"]:::dig
  class V box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

From the EIV manual (documented). Filter types: 12, 24 and 36 dB lowpass, highpass, bandpass, swept EQ, phasers, a flanger
and vocal formant filters at launch; 17 types from 3.00; 18 cords, then 24 from 4.01.

### Logical: modified firmware

None known for these units before EOS 4. For the patched Classic EOS 4.63 see [e6400](https://wiki.jamtronix.com/e6400/eos-4.63/index.md); whether it runs on an
EIV or e64 board is not known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | stereo or mono at 22.05, 24, 44.1 or 48 kHz; digital in at 32, 44.1 or 48 kHz; resampling of the main outputs | converter, digital | documented |
| K2 | Voices | 128 on the EIV, 64 on the e64; output rate 44.1 or 48 kHz | digital (G-chip) | documented; reported ([Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| K3 | Filters | digital Z-plane filters, one per voice | digital (H-chip) | documented |
| K4 | Modulation | three multi-stage envelopes and two LFOs per voice; cords from any source to any destination | digital | documented |
| K5 | Effects | none built in; an EIV effects option card (SK518) | digital | documented (parts list, schematics) |
| K6 | Outputs | eight 18-bit DACs to balanced drivers | converter, analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68C020, 25 MHz | documented (parts list) |
| P2 | CPU RAM | 1 MB (eight 128 K × 8 SRAMs on the EIV board) | documented (EOS 4.0 manual; parts list) |
| P3 | OS flash | Intel 28F200BX or 28F400BX parts, in pairs for a 32-bit bus | documented (schematic SK500); inferred (pairs) |
| P4 | Sample memory | EIV: 8 MB standard in 30-pin SIMMs, fitted in pairs of 4 or 16 MB, up to 128 MB; e64: up to 64 MB | documented (EIV manual, technical documents) |
| P5 | e64 memory as shipped | 2 MB | reported ([Sound On Sound, July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |
| P6 | Display | 240 × 64 LCD | documented |
| P7 | Weight, size | 8 kg; 43.5 × 13.3 × 33.6 cm | documented |
| P8 | Price at launch | EIV with 8 MB £4,800, MIDI option £200; e64 £2,650 (UK, with VAT) | reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html), [July 1995](https://www.soundonsound.com/reviews/emu-systems-e64)) |

## Chips

From the EIV digital board parts list (documented). Addresses from the EOS 3.00b code where it names them (see [memory map](#memory-map)).

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68C020, 25 MHz | CPU | — | documented |
| H2 | 2 × E-mu G2.0-chip | sound engine | — | documented |
| H3 | 4 × E-mu H1.5-chip | digital filters | 0x464000 (window referenced as in 4.62) | documented; code (address) |
| H4 | E-mu K-chip | panel scanning (inferred from its role on the later board) | 0x500000 | documented; inferred (role); code (address) |
| H5 | MC68901 MFP | MIDI, timers, UART | 0x5A0000 | documented; code (address) |
| H6 | 82078 | floppy controller | — | documented |
| H7 | 85C80 | SCSI controller | data port 0x4A0000 | documented; code (address) |
| H8 | 93C46 | 64 × 16 EEPROM: settings | — | documented |
| H9 | 1 K × 9 FIFO | — | — | documented |
| H10 | Digital audio transmitter and receiver | AES/EBU, S/PDIF | — | documented |
| H11 | 16-bit sigma-delta ADC; 8 × 18-bit serial DAC; 2 × 7524 MDAC | converters | — | documented |
| H12 | Programmed PLDs IP749, IP751, IP860 | memory, sample and chip-select logic; the update checklist names the revisions needed | — | documented |
| H13 | Crystals 16, 24, 45.1584 and 49.152 MHz | CPU and sample clocks | — | documented |

## Memory map

From the EOS 3.00b code, compared with 4.62 [code unless tagged otherwise]. The memory map and the external-chip windows
are **the same as 4.62's**, whose full map, read for the later AP524 board, is in [e6400/hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md#memory-map):
the literal references to each I/O window occur as often in 3.00b as in 4.62 (106 in each to the SCSI data port, for example).
That the EIV and e64 boards decode the same addresses is inferred from EOS 4 running on them unchanged (documented: EOS 4.0 manual);
it was not checked against their schematics.

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | 0x0–0xFFFF | flash: the boot block; not on the OS-update floppy | code |
| A2 | 0x10000–0xFF400 | flash: the 3.00b OS. Floppy header at 0x10000, vector table at 0x10400, initialised-data image at 0xF9400–0xFF400 (4.62: 0x10000–0x140000) | code |
| A3 | 0x464000 | H-chip filter window | code |
| A4 | 0x4A0000 | SCSI data port | code |
| A5 | 0x500000, 0x580000, 0x5A0000 | K-chip (panel), LCD controller, 68901 MFP: literal references in the code (4, 1 and 2), the same counts as 4.62 | code |
| A6 | 0x540000 | expansion bus | code |
| A7 | 0x5E0000 | jack-detect latch | code |
| A8 | 0x520000, 0x530000, 0x560000 | G-chip, floppy controller and EMU8000 windows: reached only through base pointers, with no literal addresses (as in 4.62); taken as identical from the identical board | inferred ([Q2](#Q2)) |
| A9 | 0x00E00000 | the RAM buffer named in the update floppy's header ([M5](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#M5)) | code |
| A10 | from 0xF00400 | RAM variables: 0x6000 bytes of initialised data copied from flash 0xF9400 at reset (4.62: 0x8000 bytes from 0x138000, to the same address) | code |
| A11 | up to 0x00FFBFFE | stack (the same top as 4.62) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EIV and e64 boards (AP413, AP437, AP500) decode the same addresses as the AP524 board, checked against their schematics |
| Q2 | The G-chip, floppy-controller and EMU8000 windows are taken as identical to 4.62's; a trace of how the code sets up its base pointers to those chips would make them code facts |

## Sources

E-mu's *EOS Technical Documents* (parts lists, schematics SK414, SK500, SK411, SK415, SK417, SK518, the update checklist) and the
*Emulator IV Operation Manual*. Details in [sources.md](https://wiki.jamtronix.com/emulator-iv/sources/index.md).
