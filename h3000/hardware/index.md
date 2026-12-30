# Eventide H3000 family: hardware

From Eventide's own service manual ([Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Service.pdf)), which
describes the signal-processing architecture, the block diagram and every block's circuit, and the user manual
([Eventide](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Manual.pdf)) for the sockets. The 6809's memory map
is from [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin), which emulates the board; it was not
checked against the schematic. Nothing was measured.

## I/O

All rows: documented (H3000 manual, D1; the opto-isolator from the service manual, D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio In L, R | in | 2 × female XLR | mono balanced each (pin 3 positive) | +4 dBm or −10 dBm by internal jumpers |
| IO2 | Audio Out L, R | out | 2 × male XLR | mono balanced each | |
| IO3 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | IN through a 6N137 opto-isolator |
| IO4 | PORT D | out | 1/4" jack | a TTL square wave at the tip | tape speed control for Timesqueeze |
| IO5 | PORTS A, B, C | — | not stated | — | for future expansion |
| IO6 | AC | in | IEC socket, fuse, 115/220 V switch | AC | no DC input |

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

The signal path is digital between a 16-bit A/D and two 16-bit D/As; the input and output stages and the level
attenuators (multiplying DACs) are analogue.

```mermaid
flowchart LR
  in([XLR in L, R]):::ext --> att["input stage, MDAC levels"]:::ana --> adc["16-bit A/D, 44.1 kHz"]:::conv
  adc --> bus["global bus"]:::dig
  bus --> pel["3 x TMS32010 (PELs), 2 K words RAM each"]:::dig
  pel --> bus
  bus --> dly["delay memory, 64 K words DRAM"]:::dig
  dly --> bus
  host["68A09 host, OS EPROM, NVRAM"]:::dig -.-> bus
  syn["two frequency synthesizers"]:::dig -.-> dac
  bus --> dac["2 x 16-bit D/A, 22–88 kHz"]:::conv --> outs["output stage"]:::ana --> out([XLR out L, R]):::ext
  panel([panel, MIDI, effect EPROMs]):::ext -.-> host
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the PELs, stock firmware

The three PELs run whatever algorithm the 6809 has loaded; there is no fixed signal chain. What the hardware gives every
algorithm:

```mermaid
flowchart LR
  subgraph PELS["three TMS32010s, 104 cycles a sample"]
    direction LR
    p1["PEL 1"]:::dig --> mb["three mailboxes"]:::dig --> p2["PEL 2"]:::dig --> p3["PEL 3"]:::dig
    p3 --> mb
  end
  adc["A/D"]:::conv --> p1
  p2 <--> dly["delay lines: address register with auto-increment"]:::dig
  host["6809: parameters through the host registers"]:::dig -.-> p1
  p3 --> dac["D/A, rate from the synthesizers (pitch shift)"]:::conv
  class PELS box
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
| K1 | Pitch shift | the primary design goal: delay lines read while the output D/A runs at a rate set by two frequency synthesizers, 22–88 kHz, so no decimation filters are needed | digital, PELs and synthesizers | documented |
| K2 | Delay | 64 K words in four 64K × 4 DRAMs reached through a delay address register that counts up after each read; refresh takes 4 of the 104 bus slots | digital | documented |
| K3 | Reverb, filters, modulation, vocoder, sampling | algorithms in the effect EPROMs, run on the PELs | digital, PELs | documented (the algorithms) |
| K4 | Levels, mix, feedback | multiplying DACs on a fader bus, set by the 6809 | analogue, digitally set | documented |
| K5 | Oscillators | none in hardware; the function generator is in software | digital | documented |
| K6 | Converters | one multiplexed 16-bit A/D at a fixed 44.1 kHz; two 16-bit D/As, synchronous or variable rate | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68A09 (U50), about 4.5 MHz oscillator, 1.14 MHz bus (E and Q clocks) | documented |
| P2 | Program memory | the OS on one 512 Kbit (64 KB) EPROM (U53); the DSP programs and presets on up to four effect EPROMs (U250–U253) of 256 K, 512 K or 1 Mbit | documented |
| P3 | RAM | 8 KB static RAM (U54); 8 KB NVRAM with a built-in battery of about ten years' life (U55) for user presets | documented |
| P4 | DSP | three TMS32010 (or TMS32010-16, or the CMOS TMS320C10-14) at 18.35 MHz, 218 ns an instruction; 2 K words of program RAM and 144 words of data RAM each | documented |
| P5 | Boot PROMs | two 32 × 8 PROMs (S288 type) per PEL, PROMSL1A/B, 2A/B, 3A/B; they make each PEL load its program and decide which PEL is which | documented; the 32 × 8 size reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| P6 | Clocks | a 36.69 MHz master clock from the A/D section, divided by a PAL; 44.1 kHz input sample rate; a 1 kHz NMI for the 6809 | documented |
| P7 | MIDI | a 68A50 ACIA (U66) clocked at 500 kHz | documented |
| P8 | Display | 40 characters × 2 lines LCD (U1), four soft keys beneath it | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 68A09 (U50) | host CPU ("brain") | — | documented |
| H2 | 27512-type EPROM (U53) | operating system | `0x8400`–`0xFFFF` and paged at `0x0000` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H3 | 4 × EPROM (U250–U253) | effect EPROMs: DSP code, algorithms, presets | paged at `0x0000`–`0x3FFF` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H4 | 8 KB SRAM (U54) | 6809 working RAM | `0x4000`–`0x7FFF` (8 KB mirrored), and paged | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H5 | 8 KB NVRAM (U55) | user presets and settings | paged at `0x0000` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H6 | PAL (U56) | the 6809's address decode and extended addressing | — | documented |
| H7 | quad latch (U51) | the brain page latch | `0x8052` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H8 | 68A50 ACIA (U66) | MIDI | `0x8300`–`0x8301` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H9 | 74LS259 (U62) | bit latches: PEL reset, BIO enable, NMI reset and others | `0x80A0`–`0x80A7` | documented (part); address reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H10 | LCD (U1) | 40 × 2 characters, HD44780-type commands | `0x8060`–`0x8063` | documented (size); address and command set reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| H11 | 3 × TMS32010 (U110, U120, U130) | the PELs | the global bus | documented |
| H12 | 2 × 2K × 8 RAM per PEL (U111, U112 and the like) | PEL program memory | the PEL's own bus | documented |
| H13 | 2 × S288 PROM per PEL (U113, U114 and the like) | boot code of each PEL | the PEL's program space | documented |
| H14 | 4 × 64K × 4 DRAM (U150–U153) | delay memory | the global bus | documented |
| H15 | 16-bit A/D (U15), two 16-bit D/As | converters | the global bus | documented |

## Memory map

The 6809's map, from [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)'s board emulation (written
for OS 2.17); the page latch, PAL and EPROM wiring it implements are described in the service manual.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x3FFF` | a 16 KB window chosen by the page latch: pages `00`–`7F` the effect EPROMs (bits 4–5 the chip, bits 0–3 the 16 KB page), `80`–`9F` the PEL host port (writes load DSP program words), `A0`–`BF` the NVRAM, `C0`–`DF` the RAM, `E0` and up the OS EPROM in 16 KB pages | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A2 | `0x4000`–`0x7FFF` | the 8 KB RAM, mirrored | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A3 | `0x8000`–`0x800F` | writes to the global bus, a 16-bit word as two bytes | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A4 | `0x8052`; `0x8053`, `0x8056`, `0x8057` | the page latch; keypad, switches and wheel reads, keypad row select | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A5 | `0x8060`–`0x8063` | LCD | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A6 | `0x80A0`–`0x80A7` | bit latches; `0x80A7` clears the 1 kHz NMI | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A7 | `0x8300`–`0x8301` | MIDI ACIA: status and control, data | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| A8 | `0x8400`–`0xFFFF` | the OS EPROM, fixed (its bytes from `0x0400` to `0x7FFF`), vectors included | reported ([Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)); code (the 2.16 vectors, [J4](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#J4)) |

### The DSP side

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | Global bus | 8 read and 8 write ports, the TMS32010's own I/O space; one write port widened into sixteen 12-bit registers by its top four data bits (flags, interrupts, the two synthesizers) | documented |
| G2 | Bus slots | 104 a sample period: one for the host, 103 for the PELs; two PELs may read the same device at once | documented |
| G3 | Host registers | the 6809 writes an address and a data register; for code the top 4 address bits pick the PEL and the low 12 the word, for parameters the top 8 data bits pick the PEL | documented |
| G4 | Mailboxes | three 16-bit registers between PELs, and the only path from the PELs back to the 6809 | documented |
| G5 | Sync | a clock-drop circuit keeps the three TMS32010s in step; BIO marks the sample period, a status bit odd and even cycles | documented |

## Sources

Eventide's service manual and user manual; [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)
for the memory map. Full list in [sources.md](https://wiki.jamtronix.com/h3000/sources/index.md).
