# Oberheim Matrix-6R: hardware

Chips and addresses are from [MAME's Matrix-6 driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp),
written by m1macrophage from the Matrix-6 schematics (reported). Connectors are from the Matrix-6 owner's manual and
[polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html); calibration points from the
Matrix-6 service manual (documented). The memory map and interrupts were checked against a read of the 6R's OS 2.13
([sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md#firmware-builds-read)), which uses each range below (code); the rows say where its use was not
traced. The 6R has the 6's processor, display and voice boards and no keyboard.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Outputs | out | 1/4" jacks | two mono unbalanced outputs; a split can put its two patches left and right (STEREO, master 56) | documented (Matrix-6 manual); reported ([polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)) |
| IO2 | Headphones | out | 1/4" jack, front | stereo | reported ([polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)) |
| IO3 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | Thru is a hardware copy of In (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| IO4 | Pedal 1 | in | 1/4" TRS | continuous pedal; the ring is read as a switch | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| IO5 | Pedal 2 | in | 1/4" TRS | footswitch or a trigger, invertible (master 42) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| IO6 | Cassette To, From | out; in | 1/4" jacks | tape data | documented |
| IO7 | Memory Protect | — | rear switch | cuts the write line of RAM1 and RAM2 and tells the program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| IO8 | REMOTE | in | front connector | serial: the unit clocks about 32 bits in and ORs them with the panel switches | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)); connector type not stated |
| IO9 | Mains | in | cable | AC, set at the factory | documented |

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

Digital control, analogue voices: the same voice architecture as the [Matrix-1000](https://wiki.jamtronix.com/matrix-1000/hardware/index.md)
(reported).

```mermaid
flowchart LR
  midi([MIDI In]):::ext -.-> acia["6850 ACIA"]:::dig
  panel([buttons, REMOTE]):::ext -.-> cpu["6809, 2 MHz; 27256 EPROM; 3 x 8 KB battery RAM"]:::dig
  acia -.-> cpu
  cpu -.-> via["6522 VIA: banking, cassette, pedals"]:::dig
  via -.-> vfd["10937 driver, 16-character VFD"]:::dig
  cpu -.-> tmr["4 x 8254 timers"]:::dig
  cpu -.-> dac["DAC, multiplexed CVs"]:::conv
  tmr -.-> v["6 x CEM3396 voices"]:::ana
  dac -.-> v
  v --> out([Outputs, Headphones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 6809, stock firmware

The same engine as the Matrix-1000's, with splits and the editing panel added (reported:
[Tauntek code notes](http://www.tauntek.com/codeinfo.txt)).

The update stack is reported; the interrupt structure is from the 2.13 code: the ACIA's FIRQ only moves bytes into a
ring, and the timer IRQ drains the ring into the MIDI parser, scans the panel and refreshes the voice DACs.

```mermaid
flowchart LR
  acia["ACIA FIRQ: receive ring"]:::dig -.-> irq["timer IRQ: MIDI parser, panel scan, DAC refresh"]:::dig
  irq -.-> edit["patch and split editing"]:::dig
  in["panel, REMOTE"]:::dig -.-> irq
  edit -.-> build["update stack builder"]:::dig
  mods["3 envelopes, 2 LFOs, vibrato, 2 ramps, tracking"]:::dig -.-> stack
  build -.-> stack["per-voice update stack"]:::dig
  stack -.-> out["DCO timers, DAC CVs"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Tauntek's 2.14/2.15](http://www.tauntek.com/Matrix6Firmware.htm) keeps the blocks and rebuilds only the changed part
of a voice's update stack (reported).

```mermaid
flowchart LR
  in["MIDI, panel"]:::dig -.-> chk["range check, signed amounts"]:::dig
  chk -.-> part["partial stack rebuild"]:::dig
  part -.-> stack["per-voice update stack"]:::dig
  stack -.-> out["timers, DAC"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Oscillators | two DCOs a voice, pitch from 8254 counters; the service manual calibrates three high-frequency oscillators (L1–L3, 3.500–3.505 MHz) | analogue, digital timers | documented (HFOs); reported (8254s: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| K2 | Filter, VCAs | 4-pole low-pass and two VCAs a voice in the CEM3396 | analogue | reported ([polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)) |
| K3 | Modulation | envelopes, LFOs, vibrato, ramps, tracking and the matrix computed by the 6809 | digital (6809) | documented (parameters); reported (method) |
| K4 | CV path | DAC at U712 into multiplexers and sample-and-holds; not emulated in MAME | converter, analogue | documented (U712); reported |
| K5 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | MC6809, 8 MHz crystal, 2 MHz E clock | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| P2 | Program memory | 27256 (32 KB) at U5; a 2764 socket at U47 unpopulated | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| P3 | RAM | three 6264 (8 KB), battery backed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| P4 | Sound engine | six analogue voices, one CEM3396 each; 100 patches, 50 splits | documented (voices, memory); reported (chip) |
| P5 | Display, panel | 16-character VFD, 23 membrane buttons, volume | reported ([polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| P6 | Size | 3U rack | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC6809 (U16) | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H2 | 27256 (U5) | program | 8000–FFFF | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H3 | 6264 (U8, U7, U6) | RAM0, RAM1, RAM2 | 2000, 4000, 6000 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H4 | 6850 ACIA (U3) | MIDI, FIRQ | 1406–1407 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H5 | 6522 VIA (U9) | port A: keyboard data ready, PROTECT, footswitch, BSEL, cassette out, display clear, pedal rings; port B: keyboard clear, multiplexer, latches; CB1/CB2 display serial; IRQ | 1800–180F | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H6 | 4 × 8254 (U727–U730, voice board) | DCO timers, write-only | 0000, 0400, 0800, 0C00 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H7 | 10937 and VFD (display board) | 16 characters, serial; write-only; the reset code sets the VIA's PCR to 0xA1, CB2 shifting out | via the VIA | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H8 | 74LS174 latches (display board) | mode and column LEDs; bit 5 enables the footswitch | 1038, 1039 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| H9 | 6 × CEM3396 | voices | — | reported ([polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)) |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) (reported), decoded
by a 74LS138 (U23) and sub-decoders; the last column is how the 6R's 2.13 program uses each range (code).

| ID | Address range | Contents | In 2.13's code | Tag |
|---|---|---|---|---|
| A1 | 0000–0FFF | four 8254 timers, mirrored in each 1 KB; each one's control register at its base + 3 | the four timers, 0x0000–0x0C03; their control-word writes were not traced | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A2 | 1000–102F | sound control latches L1–L6 (voice board) | the CEM3396 parameter latches L1–L6; the reset code writes 0xFF to 0x1007, 0x100F and 0x1010 to set latches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A3 | 1038, 1039 | mode LEDs, column LEDs | write-only; the VFD is fed through the VIA instead, and that routine was not traced | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A4 | 1406–1407 | ACIA | 0x1406 control and status, 0x1407 data; control 03 resets it, 95 enables the receive interrupt, B5 receive and transmit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A5 | 1800–180F | VIA | bit 1 of 0x1801 is the memory-protect switch | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A6 | 1C00–1DFF | DAC | voice CVs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A7 | 1F00, 1F40 | keyboard FIFOs (Matrix-6; the 6R reads FF) | read as the key matrix | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A8 | 1F80–1F82 | panel switches, three bytes | three switch rows, 0x1F80–0x1F82 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A9 | 2000–3FFF | RAM0, always writable | work RAM, stack, MIDI rings, master data, mode state ([RAM0](#ram0)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A10 | 4000–5FFF | RAM1, read-only while Memory Protect is on | patches, first part: 80 bytes each | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A11 | 6000–7FFF | RAM2 (read-only while protected), or ROM0 when BSEL is set | patches, second part: 6 bytes each; splits, 14 bytes each in two areas ([L3](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md#L3)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |
| A12 | 8000–FFFF | program EPROM | the 32 KB program; reset enters at 0x8000 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); code |

### RAM0

| ID | Address | Contents | Tag |
|---|---|---|---|
| R1 | 0x3FFF | top of the stack | code |
| R2 | 0x347F | master data, written by SysEx opcode 03 | code |
| R3 | 0x348E | receive-SysEx flag: 0 ignores all SysEx | code |
| R4 | 0x3490–0x3493 | the four assignable MIDI controllers | code |
| R5 | 0x35CE–0x37CD | MIDI receive ring, 512 bytes | code |
| R6 | 0x37CE–0x39CD | MIDI transmit ring, 512 bytes | code |
| R7 | 0x39CE, 0x39D0, 0x39D2, 0x39D4 | the rings' four pointers | code |
| R8 | 0x39F1, 0x39F2 | operating-mode bytes that gate SysEx opcode 06 | code |
| R9 | 0x3A29 | the IRQ vector, a pointer in RAM | code |
| R10 | 0x3AD1 | pointer to the current mode's input handler | code |
| R11 | 0x3B24 | one-shot flag of SysEx opcode 05 | code |
| R12 | 0x3B26 | power-on diagnostic flag ([K3](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#K3)) | code |
| R13 | 0x3A1E | state flag that gates `F0 10 02 0D` ([U3](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U3)) | code |

The patch and split layout in RAM1 and RAM2 is in [file-formats.md](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md#memory-layout).

## Interrupts

| ID | Vector | Handler | Does | Tag |
|---|---|---|---|---|
| V1 | RESET | 0x8000 | initialisation | code |
| V2 | FIRQ | 0x8356 | the ACIA only: moves bytes between the UART and the rings | code |
| V3 | IRQ | 0x8474; the IRQ path jumps through a pointer in RAM at 0x3A29, so a program can re-point it | the VIA timer tick: voice DACs, panel scan, and the MIDI parser (0xC501) fed from the receive ring | code |

## Sources

[MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) for chips and addresses; the
Matrix-6 manuals for connectors and calibration. Full list in [sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md).
