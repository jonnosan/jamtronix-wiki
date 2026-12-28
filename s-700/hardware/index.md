# Roland S-770, S-750 and S-760: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out L/R | out | 1/4" jack | mono unbalanced each | all models |
| IO2 | Individual outputs | out | 1/4" jack | mono unbalanced each | S-770/750: six, assignable; an Analogue Outs setting makes eight of the outputs separate (reported: [Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912)). S-760: four outputs in all, as two stereo pairs or four mono (reported: [Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)) |
| IO3 | Analogue inputs | in | XLR (S-770); jacks (S-750, S-760) | balanced stereo, mic to line (S-770) | documented (S-770 manual); reported for the others ([Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912), [Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)) |
| IO4 | Digital in, out | in, out | coaxial and optical | S/PDIF / AES-EBU format | S-770 standard; S-750 none; S-760 with the OP-760-1 board (one stereo in, two stereo outs) |
| IO5 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO6 | RGB | out | 8-pin DIN | TTL digital RGB, separate syncs | S-770/750 standard; S-760 with OP-760-1 |
| IO7 | Monochrome | out | RCA | composite video | S-770/750 |
| IO8 | EXT CTRL | in | 9-pin | mouse (MU-1) or RC-100 | S-760 with OP-760-1; a non-Roland mouse can short the port's 5 V line (reported: [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| IO9 | SCSI | in, out | DB-25 | SCSI | hard disks, CD-ROM, MO, removable drives; the S-760 powers the bus (5 V termination power) and the S-750 and S-770 do not, so a ZuluSCSI needs its own supply on those (reported: [llamamusic.com: SCSI projects](https://llamamusic.com/s50s550/SCSI_and_ZIP.html)) |
| IO10 | Floppy | in, out | built in | 3.5", 2HD (1.44 MB) and 2DD | |
| IO11 | Internal hard disk | — | built in | 40 MB SCSI | S-770 standard |
| IO12 | Mains | in | IEC | AC | |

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

The S-770, from its service notes (documented). Everything between the converters is digital.

```mermaid
flowchart LR
  ai([analogue in]):::ext --> adc["serial A/D"]:::conv --> io["MB87423 wave I/O"]:::dig
  di([digital in]):::ext --> aes["MB653806 AES/EBU, PLL"]:::dig --> io
  io <--> wram["wave RAM, 2-16 MB"]:::dig
  adr["MB87422 wave address"]:::dig -.-> wram
  io --> tvf["TVF gate array"]:::dig --> mix["TC23SC100AF mix"]:::dig --> dac["D/A"]:::conv --> o([outputs]):::ext
  cpu["N80C196KB CPU"]:::dig -.-> adr & io & tvf
  ga["HG62E33: DRAM, DMA, serial"]:::dig -.-> cpu
  cpu -.-> per["SCSI MB89352, FDC uPD72068, VDP RF5C16A"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The S-760 is a later, smaller board: an 80C196KB at 16 MHz with Roland sampler ICs (IC18, IC19, IC29), an output DSP
(IC30, TC24SC220AF-007), an SED1335 LCD controller and a 93C46 EEPROM (reported: [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)).

### Logical: inside the sampler chips, stock firmware

```mermaid
flowchart LR
  subgraph V["one voice, as the OS sets it"]
    direction LR
    s["sample, 16-bit, up to 4 per partial"]:::dig --> p["pitch, loops"]:::dig --> f["TVF: low, band or high pass"]:::dig --> a["TVA"]:::dig
  end
  l["LFO, envelopes"]:::dig -.-> p & f & a
  a --> m["mix, EQ (S-760)"]:::dig --> out([outputs]):::ext
  class V box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

For the S-760, [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) publishes "OS Next" (a 16-part sampler OS that
also reads Akai programs, WAV on FAT16 and ISO 9660 discs) and "S-760FX" (the unit as a real-time effects processor:
filter, delay, chorus, freeze through the sampler chips and the output DSP) (reported). None known for the S-770 or S-750.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit stereo at 48, 44.1, 24 or 22.05 kHz; on the S-770, 2 MB gives 22.5 s mono at 48 kHz | converter, digital | documented |
| K2 | Converters | S-770: the manual gives a 16-bit A/D and a 20-bit D/A with 24-bit processing; [Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912) gives a 20-bit A/D and a 16-bit D/A | converter | documented; reported |
| K3 | Voices | 24 | digital | documented |
| K4 | Structure | sample, partial (up to four samples by velocity), patch, performance (32 parts), volume | digital (software) | documented |
| K5 | Filter | TVF per partial: low, band or high pass, with envelope and LFO | digital | documented |
| K6 | Equaliser | S-760: eight two-band equalisers, by MIDI controller too | digital | documented |
| K7 | Resampling | S-750 and later: a whole performance resampled internally | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912)) |
| K8 | Effects | none (no reverb or delay in stock OS) | — | documented |

## Specifications

| ID | Item | S-770 | S-750 | S-760 | Tag |
|---|---|---|---|---|---|
| P1 | CPU | Intel N80C196KB, PLCC-68 | not stated | Intel 80C196KB, 16 MHz | documented (S-770 service notes); reported ([JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)) |
| P2 | Wave memory | 2 MB, to 16 MB with RAS-770 (1 MB SIMMs) | 2 MB, to 18 MB with the RAS750E board and 4 MB Mac SIMMs, in 8 MB steps | 2 MB, to 32 MB with 72-pin SIMMs | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912), [llamamusic.com](https://llamamusic.com/s50s550/DIY_page.html)) |
| P3 | Hard disk | 40 MB internal | none (by [Music Technology](https://www.muzines.co.uk/articles/roland-s750-sampler/912)); its manual's precautions mention an internal hard disk | none | reported; documented |
| P4 | Display | LCD; monitor for full editing | LCD; graphic pages need a monitor | 160 × 64 backlit LCD; monitor with OP-760-1 | documented; reported |
| P5 | Disk capacity | the hard disk holds 128 volumes, 512 performances, 1,024 patches, 4,096 partials, 8,192 samples; memory one volume, 64, 128, 255 and 512 | the same | the same | documented (S-770 manual) |
| P6 | SCSI drives | up to 600 MB formatted per drive | the same | the same | documented ([Compatibility Guide](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)) |

## Chips

S-770, from its service notes' circuit description and parts list.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel N80C196KB | CPU | — | documented |
| H2 | Hitachi HG62E33 | gate array: DRAM, DMA, serial I/O, interrupts | — | documented |
| H3 | Mitsubishi M5M44256 | 256K × 4 DRAM for the system program, loaded from disk | — | documented |
| H4 | Ricoh RP93C46 | EEPROM: system parameters such as the master clock | — | documented |
| H5 | Fujitsu MB89352 | SCSI controller: internal disk, MO-7, CD-5 and others | — | documented |
| H6 | Ricoh RF5C16A | VDP: the monitor picture, with its own DRAM | — | documented |
| H7 | NEC uPD72068 | floppy controller | — | documented |
| H8 | NEC uPD6501 | I/O gate array: switches, LEDs, EXT CTRL | — | documented |
| H9 | Fujitsu MB87422, MB87423 | wave gate arrays: wave RAM addressing; sample read and write, A/D interface | — | documented |
| H10 | Fujitsu MB87424 | in the parts list beside MB87422 and MB87423; probably the time-variant filter, which the circuit text names as IC35 | — | documented (parts list); inferred (its role) |
| H11 | Toshiba TC23SC100AF | mix gate array: sums and assigns to outputs | — | documented |
| H12 | Fujitsu MB653806 | AES/EBU receiver and PLL phase comparator | — | documented |
| H13 | 128 Kbit EPROM | boot program | — | documented (parts list) |

## Memory map

Not known: no schematic memory map or program image was read.

## Sources

The S-770 service notes (March 1990) and the owner's manuals; reviews and [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) for the S-750 and S-760. Details in [sources.md](https://wiki.jamtronix.com/s-700/sources/index.md).
