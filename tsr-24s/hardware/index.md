# DigiTech TSR-24 and TSR-24S: hardware

No service manual or schematic was found. Connectors and the processor's figures are from the
[TSR-24S owner's manual](https://www.tube-tester.com/sites/tsr24/man/TSR-24S-engl.pdf); the clock and the battery RAM from
[tube-tester.com's TSR-24 page](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left Input (1), Right Input (2) | in | 1/4" TRS | two mono balanced inputs (TSR-24S); +4 dBu nominal, +18 dBu maximum, 20 kΩ balanced | either alone serves a mono source (documented); the TSR-24's are unbalanced (reported: [Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)) |
| IO2 | Main Outputs L, R | out | 1/4" TRS | two mono outputs, 50 Ω, +4 dBu nominal | the master mix control acts on these only (documented) |
| IO3 | Auxiliary Outputs L, R | out | 1/4" TRS | two mono outputs, independent of the mains | all four outputs can be fed in any combination (documented) |
| IO4 | Footswitch | in | 1/4" jack | DigiTech FS-300 or a switch | bypass and other functions set in the Utility menu (documented) |
| IO5 | MIDI In, MIDI Out, MIDI Thru | in; out; out | 5-pin DIN | MIDI | Out can merge In with the unit's own data (documented) |
| IO6 | AC line input | in | mains cord socket | 100, 120, 230 or 240 V AC by model, 30 W | documented |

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

Analogue to the converters, digital between them. The host CPU's part is not known; the PPC-200 is an optional
second processor board.

```mermaid
flowchart LR
  ins([Inputs 1, 2]):::ext --> pre["input stages"]:::ana --> adc["18-bit delta-sigma ADC"]:::conv
  adc --> sdisc["S-DISC DSP, 48 kHz"]:::dig
  ram["delay RAM 256 K x 24"]:::dig --> sdisc
  ppc["PPC-200 card (option)"]:::dig --> sdisc
  sdisc --> dac["18-bit DACs"]:::conv --> outs["output stages"]:::ana --> jacks([Main, Aux L and R]):::ext
  panel([panel, footswitch, MIDI]):::ext -.-> cpu["host CPU, 10 or 20 MHz; EPROMs; battery RAM"]:::dig
  cpu -.-> sdisc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the S-DISC, stock firmware

The user's algorithm is a chain of modules; the host compiles it for the S-DISC (documented: the manual's
algorithm chapters; compilation reported by [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)).

```mermaid
flowchart LR
  in["inputs 1, 2"]:::conv --> mods["effect modules: reverb, delay, chorus, pitch, sampler, EQ, flange, mod, gates"]:::dig
  mods --> mix["mixer modules, up to 16 inputs"]:::dig --> out["outputs 1 to 4"]:::conv
  budget["228 CPU blocks, 256 RAM blocks"]:::dig -.-> mods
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
| K1 | Effects | user-built algorithms of 78 effect and 25 mixer modules: 10 reverbs, 17 delays, 10 EQs, 3 samplers, 8 chorus and flange types, 10 pitch shifters, gates, Silencer noise reduction, wah, phaser, tremolo, ducker, a tuner | digital (S-DISC) | documented; counts reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| K2 | Sampler | up to 5 s mono or 2.5 s stereo at 48 kHz; doubled with the PPC-200 | digital | documented; reported ([Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)) |
| K3 | Converters | 18-bit 128× delta-sigma ADC, 18-bit PCM DACs, 48 kHz | converter | documented |
| K4 | Analogue stages | balanced inputs and TRS outputs, +4 dBu | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Host CPU | Zilog Z180 / Hitachi HD64180 family (Z180-only OUT0 instructions to the MMU registers at reset); 10 MHz on the TSR-24, 20 MHz on the TSR-24S, shown as a suffix after the version at power-on | code; reported (clocks: [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| P2 | DSP | DigiTech S-DISC (Static/Dynamic Instruction Set Computer): 24-bit signal path, 48-bit internal path, 24 × 24 multiplier, 12.3 MIPS data ALU, 18.4 MIPS address ALU | documented |
| P3 | Delay memory | 256 K × 24 bits dynamic (5.46 s); 256 static 24-bit registers (5.33 ms) | documented |
| P4 | Memory | 128 user programs and 32 user algorithms in battery-backed RAM; factory programs 129–240 | documented; numbering reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| P5 | Display | a two-line LCD, program-number window and status LEDs | documented |
| P6 | Battery | lithium coin cell, CR2032 | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z180 host CPU | runs the panel, MIDI and the algorithm compiler | — | code |
| H2 | S-DISC | the DSP | — | documented |
| H3 | RAM at U21 | user memory, kept by the lithium cell; the cell's voltage can be read between its pins 16 and 32 | — | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| H4 | EPROMs | the program: two 27C020 at U30 and U33 (2.00) or one 27C4001 at U30 (2.30, board 05-6209 rev B) | physical 0x00000–0x7FFFF | reported (parts, positions: the images' names and notes); code (size) |
| H5 | MIDI in: the Z180's own serial channel ASCI1 | its interrupt (vector 0x0FD9) reads the status and data registers and fills a receive ring buffer at 0xED5C, which the MIDI routine at 0x105D empties | Z180 I/O 0x05, 0x09 | code |

## Memory map

From the 2.30 read (code); 2.00 sets the MMU the same way.

| ID | Logical range | What | Tag |
|---|---|---|---|
| M1 | 0x0000–0x8FFF | common area 0: fixed ROM, physical 0x00000–0x08FFF; reset, the MIDI receive routine (0x105D) and most menu text | code |
| M2 | 0x9000–0xAFFF | bank area, 8 KB: a window on the ROM chosen by the BBR register (I/O 0x39), written all through the code; the test menu, effect names and tables live out here | code |
| M3 | 0xB000–0xFFFF | common area 1: physical 0x80000–0x84FFF, RAM apart from the panel block (M5); the stack starts at 0xFFFE; MIDI channel at 0xF7DC, SysEx state at 0xF4E9 | code; inferred (RAM, from its use) |
| M4 | I/O 0x38, 0x39, 0x3A, 0x33 | the Z180's CBR (set to 0x75), BBR, CBAR (set to 0xB9) and IL (set to 0) | code |
| M5 | 0xC814–0xC81B | the front-panel interface, set up at reset: 0xC814 is written and 0xC818–0xC81A are read, a scanned key matrix (row select, then columns) | code; inferred (a matrix) |
| M6 | 0x8F00 | the interrupt table (I = 0x8F, the Z180's own vectors): timer 0 → 0x603F, timer 1 → 0x60C9, ASCI1 → 0x0FD9 | code |
| M7 | 0xCAC7 | the clock flag set at start-up ([boot-and-firmware.md](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#boot-sequence)); delay loops and the power-on version screen read it | code |

DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) shows the host's RAM as banks
of a 16-bit address space, readable and writable over SysEx, with a 56-byte configuration block that gives the software
version and the physical addresses (4 bytes each) of the factory and user program and algorithm tables (documented;
untried).

## Sources

The owner's manual, DigiTech's S-DISC SysEx document and a repairer's FAQ pages; nothing from a service manual. Full list in [sources.md](https://wiki.jamtronix.com/tsr-24s/sources/index.md).
