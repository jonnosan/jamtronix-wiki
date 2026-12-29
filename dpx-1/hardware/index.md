# Oberheim DPX-1: hardware

## I/O

All rows: documented (owner's manual and addendum), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | AUDIO OUT (mono) | out | 1/4" jack | mono unbalanced, up to 10 V peak to peak into 10 kΩ | muted at power-off |
| IO2 | Individual voice outputs 1–8 | out | 1/4" jack | mono unbalanced each, about 1.2 V peak to peak | option, on a back-panel plate with the CD-ROM port; not muted at power-off |
| IO3 | CD-ROM | in, out | DB-9 | to Optical Media International's CDS3 drive | option, same plate |
| IO4 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO5 | Disk drives | in, out | built in | one 3.5" (double-sided, double-density), one 5.25" | the 3.5" is read first |
| IO6 | Mains | in | IEC, voltage select | AC, 95–130 V or 200–240 V | |

All documented ([owner's manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Owner%20Manual.pdf),
[addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)).
How the HDX-20 hard disk connects is not stated in either.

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

Digital up to the voice converters, analogue after. The digital board's chips are from the service manual's schematic
(drawing 2114, sheets 1 to 4); the analogue side is from the manuals' descriptions and the service manual.

```mermaid
flowchart LR
  d([3.5" and 5.25" drives]):::ext -.-> fdc["1770 floppy controller"]:::dig -.-> cpu["68000, 10 MHz"]:::dig
  m([MIDI]):::ext -.-> mfp["68901 MFP"]:::dig -.-> cpu
  cd([CD-ROM]):::ext -.-> uart["2 x 2661 UART"]:::dig -.-> cpu
  rom["2 EPROMs, H and L: 27256 or 27512"]:::dig -.-> cpu
  cpu -.-> dram["work RAM, 8 x 4464"]:::dig
  cpu -.-> tmr["6 x 8254 timers"]:::dig
  cpu -.-> ram["sample RAM, 1 MB: 16-bit words, 12 bits used"]:::dig
  ram --> v["8 voices, 12-bit"]:::dig --> dac["one 12-bit D/A, shared in turn by the voices"]:::conv --> sh["sample-and-hold per voice"]:::ana --> f["filter, VCA"]:::ana
  tmr -.-> v
  f --> mix["mix"]:::ana --> o([mono out]):::ext
  f --> ivo([8 voice outputs, option]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The analogue board has a single 12-bit converter (U505), shared in turn by the eight voices through sample-and-hold
stages, each voice with its own analogue filter set by latched control voltages (reported: service manual,
analogue-board sheets). The control voltages come from two latches on the digital board ([A14](#A14), documented). That
samples are 16-bit words with 12 bits used is read from the code ([C4](#C4)). The 8254 timers' outputs are labelled
PCLK1 to PCLK8, the voices' pitch clocks (documented: schematic 2114, sheet 4).

### Logical: inside the 68000, stock firmware

```mermaid
flowchart LR
  subgraph CPU["68000 program, 2.2"]
    direction LR
    dsk["first sector of a disk"]:::dig --> det["six format detectors, tried in turn"]:::dig
    mi["MIDI in: sample dump or E-mu SysEx"]:::dig --> det
    det --> ld["the matching format's loader"]:::dig --> rec["one internal recording form"]:::dig --> map["presets, key maps, voice assignment"]:::dig
  end
  map -.-> v["voice playback, filter, envelopes"]:::dig
  class CPU box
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
| K1 | Loading | reads another sampler's disk, works out its format in about a second, converts all samples to 12-bit linear and rebuilds the presets, key maps and per-sample filter settings | digital (68000) | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| K8 | Format detection | six format objects, each with a detect and a load method; the detectors test the first sector (or the SysEx buffer) in turn and the first to match loads ([file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#how-the-22-code-reads-each-format)) | digital (68000) | code |
| K9 | Voice addressing | a state machine of adders, registers and a small static RAM steps each voice's sample address through the sample memory at its own pitch | digital (logic) | reported (service manual) |
| K2 | Voices | eight; four in Dual Oscillator mode, which Mirage sounds using two oscillators need | digital | documented |
| K3 | Filter | one setting per sample from the source disk; Filter Limit stops it opening past the Mirage's own setting; from 2.1 a brightness offset | analogue (inferred) | documented |
| K4 | Envelopes | as the source disk sets them | — | documented |
| K5 | Prophet 2000 stack mode | not implemented | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| K6 | Sampling | none: playback only | — | documented |
| K7 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000 (U311), clocked at 10 MHz: a 20 MHz oscillator (U511) halved by a 74LS393 | documented (service manual, ECO 1117 drawing; schematic 2114); inferred (the frequency, from the divider) |
| P2 | Program memory | two 28-pin EPROMs, L in socket U310 on data lines D0–D7 and H in U413 on D8–D15; a jumper wires pin 1 for 27256 (32 KB each, 64 KB in all) or 27512 (64 KB each, 128 KB in all) | documented (schematic 2114, sheet 2) |
| P3 | Sample memory | 1 MB, 512 K 12-bit samples | documented |
| P4 | Voices | 8 | documented |
| P5 | Resolution | 12-bit linear after conversion | documented |
| P6 | Audio | 80 dB signal to noise, 72 dB dynamic range | documented |
| P7 | Display | two digits with decimal points; LEDs for the six functions, BUSY and ERROR | documented |
| P8 | HDX-20 | an Oberheim rack SCSI hard disk, 20 MB in 19 banks, supported from 2.1 | documented |
| P9 | Work RAM | eight 4464 DRAMs (64K × 4) in two banks of four, chosen by A17: 256 KB, refreshed from a 78 kHz clock | documented (schematic 2114, sheet 2); inferred (the size) |
| P10 | Clocks | a 20 MHz oscillator for the CPU (also sent to the analogue board) and a 16 MHz one divided down to 8 MHz … 62 kHz | documented (schematic 2114) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68000 | CPU | U311 | documented (service manual, schematic 2114) |
| H2 | 2 × 28-pin EPROM, 27256 or 27512 | program, labelled "DPX-1 x.x H" (U413, D8–D15) and "x.x L" (U310, D0–D7) | `0x400000` | documented (service manual, schematic 2114) |
| H3 | SSM2013 | at U102, a VCA; a change order adds parts to stabilise it | U102 | documented (service manual) |
| H4 | 8 × 4464 | work RAM, U111–U114 and U214–U217 | `0x000000` | documented (schematic 2114, sheet 2) |
| H5 | 68901 (U105) | multi-function peripheral (timers, interrupts, serial), with its own DTACK and interrupt acknowledge; **it carries MIDI**: MIDI IN reaches its serial input through an optocoupler (U104), its serial output drives MIDI OUT, and both directions are clocked at 500 kHz (31.25 kbaud at its ×16 rate) | `0xE00000` | documented (schematic 2114, sheets 1 and 3); inferred (Motorola MC68901 by the number; the ×16 rate) |
| H6 | 6 × 8254-2 (U501–U506) | programmable counter/timers, A to F; U504–U506 are in a group marked optional; outputs labelled PCLK1 to PCLK8, the voices' pitch clocks | `0xE00200`–`0xE00C00` | documented (schematic 2114, sheets 1 and 4); inferred (Intel 8254 by the number) |
| H7 | 2 × 2661: A (U206), B (U205) | serial ports; B runs from a 5 MHz baud clock to a connector, presumably the CD-ROM port; A's job is not known | `0xE01000`, `0xE01200` | documented (schematic 2114, sheets 1 and 3); inferred (Signetics SCN2661 by the number; B's port) |
| H8 | 2653 (U101) | named by number only on the sheet; a polynomial generator and checker, for disk or serial CRCs | `0xE01080` | documented (schematic 2114, sheets 1 and 3); reported (its job: service manual) |
| H9 | 1770 (U302) | floppy disk controller for both drives, clocked at 8 MHz; its interrupt goes to the 68901, its data-request line is not connected | `0xE01400` | documented (schematic 2114, sheets 1 and 4: the select line is labelled 1770); inferred (Western Digital WD1770; a WD1772 has the same pins, [Q1](#Q1)) |
| H10 | 74LS138 × 3 (U308, U507, U407), 74LS139 (U406) | address decoders | — | documented (schematic 2114) |
| H11 | 12-bit D/A converter (U505 on the analogue board; not the digital board's U505, an 8254) | the one converter, time-shared by the eight voices through sample-and-holds | analogue board | reported (service manual; the analogue-board sheets not re-read) |
| H12 | 4256 DRAMs (256K × 1) | sample memory, 16 bits wide in two banks, about 1 MB | `0x800000` | reported (service manual); code (the address) |

## Memory map

Decoded by hand from the digital board's schematic (drawing 2114, sheet 1): U308 splits the 16 MB space by A21–A23;
inside the I/O block U507 and U407 decode A9–A12 and U406 A7–A8. Lines not decoded leave each device mirrored
through its block. 8-bit devices sit on the low data byte (BD0–BD7, through buffer U309), so their registers are at odd
addresses [inferred]. Nothing here was checked against a running unit or an image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x1FFFFF` | work RAM, 256 KB, mirrored; while the start-up latch is set the EPROMs answer at every address (RAM is disabled), so the 68000 finds its reset vectors | documented (schematic: U308 output 0, START gating); inferred (the start-up overlay) |
| A2 | `0x200000`–`0x3FFFFF` | not used | documented (schematic) |
| A3 | `0x400000`–`0x5FFFFF` | program EPROMs, mirrored; the first access here clears the start-up latch | documented (schematic: ROMX); inferred (the latch's job) |
| A4 | `0x600000`–`0x7FFFFF` | not used | documented (schematic) |
| A5 | `0x800000`–`0x9FFFFF` | SAMPLE select: the 1 MB sample memory; its layout is on a sheet not read here | documented (schematic); inferred (that it is the sample memory) |
| A6 | `0xA00000`–`0xBFFFFF` | not used | documented (schematic) |
| A7 | `0xC00000`–`0xDFFFFF` | AG select: a block on another sheet, not read here | documented (schematic) |
| A8 | `0xE00000` | 68901 | documented (schematic: U507 output 0) |
| A9 | `0xE00200`, `0xE00400`, `0xE00600`, `0xE00800`, `0xE00A00`, `0xE00C00` | 8254 timers A to F | documented (schematic: U507) |
| A10 | `0xE01000` / `0xE01080` | 2661 A / 2653 | documented (schematic: U407 output 0, U406) |
| A11 | `0xE01200` | 2661 B | documented (schematic: U407) |
| A12 | `0xE01400` | 1770 floppy controller | documented (schematic: U407) |
| A13 | `0xE01600` | disk latch (DSKLAT, U303): drive motor, the two drive selects, side select, and the audio MUTE line | documented (schematic: U407; sheet 4) |
| A14 | `0xE01800`, `0xE01A00` | control-voltage latches 1 and 2 (CVLAT1, CVLAT2; U203, U204): twelve control-voltage lines, CVL0 to CVL11 | documented (schematic: U407; sheet 4) |
| A15 | `0xE01C00`, `0xE01C80`, `0xE01D00`, `0xE01D80` | switch read (SWS, U402: seven panel lines and a ready line) and three 8-bit latches to the panel connector (LLAT, MLAT, NLAT; U403–U405) | documented (schematic: U407 output 6, U406; sheet 4); inferred (that the latches drive the display and LEDs) |

The I/O block answers only with A13 and A14 low, so `0xE00000`–`0xE01FFF` repeats every 32 KB up to `0xFFFFFF`
[documented]. RAM is acknowledged by the refresh logic, the EPROMs and I/O after one wait state, and the 68901 by
itself [documented: schematic].

## Memory map as the 2.2 code uses it

Read from the 2.2 program (Ghidra, base `0x400000`); nothing run. The code reaches its I/O at the top of the address
space, `0xFF8000`–`0xFFFFFF`, writing some addresses in both a `0x00FF…` and a `0xFFFF…` form (the 68000 ignores the
top byte). By the decode above that is the last copy of the I/O block, so an address there is the same device as the
same offset from `0xE00000` (inferred); the last column gives that row.

| ID | Range | Contents, as the code uses it | Schematic row at the same offset | Tag |
|---|---|---|---|---|
| C1 | `0x000000`–`0x03FFFF` | work RAM: the 68000's vector table, built here at boot; the reset stack at `0x1e8c`; the MIDI receive ring `0x0e6a`–`0x1269`; the SysEx and parse buffer at `0x1370`; the directory and preset buffer from about `0xa266` to `0x13e66` | [A1](#A1) | code |
| C2 | `0x200001`, `0x20000F` | `0x20000F` is read as the drive and jumper setting (the drive number is `0xFF` minus the byte); `0x200001` is strobed while the disk code waits (a watchdog, inferred) | [A2](#A2) (shown there as not used) | code; inferred (the watchdog) |
| C3 | from `0x400000`, 128 KB | the program, 128 KB; copyright text `(C)1988,ECC DEVELOPMENT` at `0x4000cc` | [A3](#A3) | code |
| C4 | `0x800000`–`0x8FFFFF` | sample memory, about 1 MB: 16-bit words, the 12 significant bits in bits 15–4 (the reset memory test masks with `0xfff0`); 512 K samples | [A5](#A5) | code; documented (512 K) |
| C5 | `0xFF8001`–`0xFF801F` | registers at odd addresses, written at start-up and around MIDI; service test 03 clears the interrupt registers here and sets the vector register (`0xFF8017`) | [A8](#A8) (the 68901) | code (the use); inferred (the 68901's registers, by offset) |
| C6 | `0xFF802B`, `0xFF802F` | MIDI: `0xFF802F` is the received and sent byte, `0xFF802B` its status (bit 7 set when a byte is waiting); these are the 68901's receiver status and data registers (21 and 23) at odd addresses | [A8](#A8) (the 68901) | code; documented (MIDI is wired to the 68901, [H5](#H5)); inferred (the register match) |
| C7 | `0xFF8201` and the registers above it | worked by the disk driver: drive select written as one bit per drive at `0xFF8201`, a control latch at `0xFF8205`, data and status at `0xFF8209` and the odd registers above it | [A9](#A9) (timer A) | code (the use); inferred (which chip, open: [Q2](#Q2)) |
| C8 | `0xFF9001` and the three registers above it | a serial or disk-data port | [A10](#A10) (2661 A, 2653) | code (the use); inferred (which chip) |
| C9 | `0xFF9401` | used in each floppy byte transfer: bit 1 ready, bit 0 error | [A12](#A12) (the floppy controller) | code; inferred (the 1770's status register: data request and busy) |
| C10 | `0xFF9601` | a strobe or mute, written by the voice code | [A13](#A13) (the disk latch, which holds the mute line) | code |
| C11 | `0xFF9800`–`0xFF986C` | voice and sample-playback control, 16-bit at even addresses | [A14](#A14) (control-voltage latch 1) | code |
| C12 | `0xFF9A00` | a second voice-engine strobe or mute | [A14](#A14) (control-voltage latch 2) | code |
| C13 | `0xFF9C01` | front-panel keys, read; at power-on the value `0x44` opens the service menu ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#B7)) | [A15](#A15) (switch read) | code |
| C14 | `0xFF9C81`, `0xFF9D01`, `0xFF9D81` | the two-digit display and the LEDs, written only | [A15](#A15) (the three latches) | code |

The program's first `0xBF` bytes are not a vector table: past the stack and reset addresses (`0x00001e8c`,
`0x0040054e`) they are a run-length-packed image of start-up RAM, each run a count, a flag (0 for a fill) and data,
which the reset code unpacks into low RAM (code).

## Interrupts

| ID | Source | Handler | Does | Tag |
|---|---|---|---|---|
| V1 | MIDI byte received | the trap at `0x40f996` | reads `0xFF802F` into the receive ring; with MIDI echo on, writes the byte straight back out | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether U302 is a WD1770 or a WD1772: the two share a pinout, and the schematic names it only by its select line, `1770` |
| Q2 | Which chip answers at `0xFF8201` and the registers above it, worked by the disk driver at the offset of 8254 A (one of the optional timers) in the decode |
| Q3 | What 2661 A (U206) does, and whether 2661 B's connector is the CD-ROM port (inferred) |
| Q4 | What answers at `0x200001` and `0x20000F`, which the code reads and strobes in a block the decode shows as not used (a sheet not read, or an option board, inferred) |

## Sources

The DPX-1 owner's manual, the 2.1/2.2 addendum and the service manual with its engineering change orders and its digital-board schematic (drawing 2114, of which sheets 1 to 4 were read for this page). Details in [sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md).
