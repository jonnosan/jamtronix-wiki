# Roland S-770, S-750 and S-760: hardware

## I/O

All rows: documented (the owner's manuals), unless a row says otherwise.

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
| P1 | CPU | Intel N80C196KB, PLCC-68 | not stated | Intel 80C196KB, 16 MHz; its OS uses instructions only the 80C196KB and KC have | documented (S-770 service notes); reported ([JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)); code (S-760 KB/KC instructions) |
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

### S-760, from the code

From the System 2.24 OS and the boot monitor (addresses as the CPU sees them). The peripheral types are read from
how the code drives them; the part numbers are not on the image.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H14 | Intel 80C196KB/KC (MCS-96) | CPU; the code sets up IOS0, IOS1, INT_MASK, TIMER1, PORT1, PORT2 and SP | `0x0000`–`0x00FF` (registers) | code |
| H15 | MIDI UART, memory-mapped | status (bit 1: transmit buffer empty), control (reset writes `0x50`), data; the CPU's own serial port is not used. Whether it is a separate ACIA or a gate-array register is not known | `0x0114` / `0x0115` / `0x0116` | code |
| H16 | disk gate array | parallel interface to the disk: status (bits 7 and 6 ready, bit 4 busy) and data; command byte `0x4b` | `0xe000` / `0xe002` | code |
| H17 | uPD765-class floppy controller | the monitor initialises it from a table at `0x8312` | `0xe400`–`0xe41c` | code |
| H18 | MB89352-class SCSI controller | SCSI | `0xe800`–`0xe81e` | code |
| H19 | 93C46-class Microwire EEPROM | 64 × 16 bits (128 bytes) of settings, bit-banged on Port 1's low three bits (chip select, clock, data); the standard opcodes `0x40` write, `0x80` read, `0xC0` write-enable; every word written is read back and checked | on Port 1 | code |
| H20 | voice and wave-memory registers | `0xc000` voice control and trigger; `0xc00c` / `0xc00e` a 24-bit sample-memory address; `0xc014` address or length; further voice registers at `0xc0xx` and `0xd0xx` | `0xC000`–`0xCFFF`, `0xd0xx` | code |
| H21 | LCD and front panel | `0xf000` LCD control (bit 7 strobe); `0xf00a` key-matrix read (4 × 6, 24 keys, active low); `0xf00c` column strobe | `0xF000`–`0xF012` | code |
| H22 | display and monitor frame buffer | data and address; the display code's busiest registers (560 references) | `0xF800` / `0xF802` | code |

## Memory map

S-760, System 2.24, from the OS's absolute operands and its reset code [code]. The OS code itself is
position-independent: every jump and call is relative or through a register, and absolute addresses are used only
for data and registers, so where a module is loaded does not change how it reads.

| ID | Region | Contents | Tag |
|---|---|---|---|
| M1 | `0x0000`–`0x00FF` | CPU register file and special-function registers | code |
| M2 | `0x0100`–`0x0113` | fixed RAM words: call arguments and dispatch words set at boot (handler addresses stored to `0x108`, `0x10a`, `0x10c`, `0x10e`, `0x110` and `0x112`); `0x102` is the busiest word (~3,906 references), a call argument, not a bank select (the same routine is called with different values in it); `0x10c` a caller-saved context word. The next three addresses, `0x0114`–`0x0116`, are the MIDI UART's registers (H15), not call words | code |
| M3 | `0x0120`–`0x1120` | working RAM, cleared at reset; the stack grows down from `0x1120` | code |
| M4 | `0x1120`–`0x1FFF` | RAM variables, including the MIDI receive ring buffer `0x196c`–`0x1b6b` | code |
| M5 | `0x2000`–`0x3FFF` | boot EPROM at reset, OS RAM once the OS runs: the CPU fetches its vectors (`0x2000`–`0x2080`) from the boot EPROM mapped here at reset; at run time this is the OS's largest RAM data and work area (~9,650 references), with the key-scan state (`0x2065`, `0x206c`, `0x2075`, `0x207d`), the display command queue at `0x21b0` (head `0x21ac`, tail `0x21ae`, 128 bytes) and a RAM jump table at `0x21de`. How the hardware switches the region from ROM to RAM needs the boot EPROM or the schematic | code; inferred (ROM/RAM split) |
| M6 | `0x4000`–`0x7FFF` | code and lighter data | code |
| M7 | `0x8000`–`0x8FFF` | **battery-backed RAM**: system and patch parameters, kept at power-off; device ID `0x8f9a`, basic channel and Exclusive-receive switch `0x8f9b`, controller mode `0x8f98`, boot flags | code |
| M8 | `0x9000`–`0xBFFF` | code and overlay window, and work RAM: the SysEx receive buffer `0xb04f`, the command accumulator `0xb048` (command byte `0xb049`), the checksum `0xb04c`, the handshake sub-table from `0xb158`, the address-area table `0xafb6` | code |
| M9 | `0xC000`–`0xCFFF` | voice and wave-memory registers (H20) | code |
| M10 | `0xE000`, `0xE400`, `0xE800` | disk gate array, floppy and SCSI controllers (H16 to H18) | code |
| M11 | `0xF000`–`0xF012`, `0xF800`/`0xF802` | LCD, key matrix and frame buffer (H21, H22) | code |

The OS is about 526 KB, far more than the CPU's 64 KB address space. It is a resident kernel (reset, main loop, MIDI,
key and display drivers, event queue, SysEx) plus overlays linked each at its own run-time base: one module makes 54
calls to a place that, in the file, is padding between two modules [code]. The OS writes no code-bank register, and
the `0xc00c`/`0xc00e`/`0xc014` window is wave memory for the voices, not code paging [code]. The boot monitor has no
bank or memory-map latch either: every absolute store in the clean 1.11 image is accounted for [code]. So the large OS
runs by software overlays (inferred from the absence of a latch): the monitor loads a resident kernel of about 58–64
KB and jumps to it, and the OS copies overlay modules from disk into a fixed window as they are needed. The window's
base, which modules stay resident and the monitor's OS loader are not yet traced in the 1.11 image.

## Interrupts

The CPU's reset vector (`0x2080`) and interrupt vectors (`0x2000`–`0x2013`) are not on the system disk; they are in
the boot EPROM, which loads the OS and jumps to it (inferred, from the MCS-96 architecture and the monitor's load
path). They are not in the third-party boot image read either ([boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#V11))
[code]. The MIDI receive ring buffer is filled by an interrupt routine and emptied by the main loop [code].

## Sources

The S-770 service notes (March 1990) and the owner's manuals; reviews and [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) for the S-750 and S-760; the S-760's System 2.24 and boot-monitor code. Details in [sources.md](https://wiki.jamtronix.com/s-700/sources/index.md).
