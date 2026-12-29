# Yamaha SPX990: hardware

From Yamaha's SPX990 [service manual](https://archive.org/details/yamaha_yamaha_spx990) (1993): specifications,
block diagram, LSI pin descriptions and parts list (documented), and the
[owner's manual](https://archive.org/details/manualzz-id-1326386) for the panel. The service manual's parts list
names IC positions; the address decoding inside the gate array is not given.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" phone | +4 or −20 dBm by a switch; 20 kΩ; up to +24 dBm at +4 | documented |
| IO2 | Outputs L, R | out | XLR and 1/4" phone | +4 or −20 dBm by a switch; 150 Ω; up to +18 dBm at +4 | documented |
| IO3 | MIDI In | in | 5-pin DIN | MIDI, through a 6N137 or PC910 photocoupler to the CPU's serial input (port 2 bit 3) | documented |
| IO4 | MIDI Out/Thru | out | 5-pin DIN | the CPU's serial output (port 2 bit 4), or a copy of MIDI In, by a rear switch | documented |
| IO5 | Trigger | in | 1/4" phone | a foot switch that opens the effect gate | documented |
| IO6 | Bypass or Inc/Dec | in | 1/4" phone | a foot switch: bypass, or step programs | documented |
| IO7 | Memory card | in/out | card slot | Yamaha MCD32 or MCD64 RAM card | documented |
| IO8 | Mains | in | power cord | 120, 230 or 240 V by model; 25 W | documented |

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

From the service manual's block diagram and pin descriptions (documented).

```mermaid
flowchart LR
  ain([inputs L, R]):::ext --> pre["level switch, input level, pre-emphasis"]:::ana --> adc["PCM1760P ADC + DF1760P filter"]:::conv
  adc --> deq1["YM6104 DEQ2, IC19"]:::dig --> dsp["YM6007 DSP2, IC20"]:::dig --> deq2["YM6104 DEQ2, IC17"]:::dig
  dram["7 × 256 Kbit DRAM, IC21–27"]:::dig --- dsp
  mod["YM3807 MOD, IC18"]:::dig -.-> dsp
  deq2 --> flt["YSF210 filter, IC28"]:::conv --> dac["2 × PCM63P DAC"]:::conv --> aout([outputs L, R]):::ext
  midi([MIDI In, Out]):::ext -.-> cpu["HD63B03YP CPU, 8 MHz, IC2"]:::dig
  rom["1 Mbit EPROM XM249, IC3"]:::dig -.-> cpu
  ram["32 KB SRAM, battery, IC4"]:::dig -.-> cpu
  cpu -.-> acia["HD63B50P ACIA, IC5"]:::dig -.-> ga["YSP99 gate array, IC6"]:::dig
  ga -.-> dsp
  ga -.-> mod
  ga -.-> deq1
  panel([LCD, keys, LEDs, encoder, card, foot switches]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

```mermaid
flowchart LR
  in["input, stereo or mono"]:::conv --> pre["pre effect: EQ, compressor and others, on the first DEQ2"]:::dig
  pre --> main["main effect: reverb, delay, pitch, modulation and others, on the DSP2"]:::dig
  main --> post["post effect, on the second DEQ2"]:::dig --> out["output"]:::conv
  ctl["controllers 1 and 2, MIDI trigger, clock"]:::dig -.-> main
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Which effect runs on which chip is our reading of the block diagram and the program structure (inferred).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Programs | a pre effect, a main effect and a post effect per program; 80 presets, 100 user, 100 per card | DSP chips | documented |
| K2 | Delay memory | seven 64K × 4 DRAMs on the DSP2's memory bus; test 14 names the failing one | DRAM | documented |
| K3 | DSP control | the gate array has separate serial control outputs for the DSP2, the MOD chip and each DEQ2, and takes DSP control data from the ACIA (documented); the host loads each effect's program through it ([A5](#A5)) | gate array | documented; code (the load) |
| K4 | ROM paging | the gate array drives three ROM page lines and a bank-select line, so the 128 KB EPROM is seen in pages | gate array | documented |
| K5 | Clocks | the gate array makes the master clock, word clock and 64, 128 and 256 fs clocks | gate array | documented |
| K6 | Card | the gate array also selects the card page and switches between card and ROM | gate array | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi HD63B03YP (HD6303Y, 6800 family), 8 MHz crystal, Yamaha part XD245A00 | documented |
| P2 | DSP | Yamaha YM6007 "DSP2", serial data 28 bits per channel, 64-bit frames | documented |
| P3 | Equalisers | two Yamaha YM6104 "DEQ2" | documented |
| P4 | Modulation | Yamaha YM3807 "MOD", a modulation data generator | documented |
| P5 | Converters | 20-bit A/D (PCM1760P with DF1760P digital filter) and D/A (two PCM63P, YSF210 filter); 44.1 kHz | documented |
| P6 | Program memory | one 1 Mbit EPROM at IC3 (XM249) | documented |
| P7 | Work memory | KM62256BLP-8, 32 KB SRAM, kept by a CR2032 lithium cell | documented |
| P8 | Delay memory | MS51464-12NC or MSM41464-10, 7 × 256 Kbit | documented |
| P9 | Audio | 20 Hz–20 kHz ±0.5 dB; dynamic range over 100 dB, typically 106; distortion under 0.005 % | documented |
| P10 | Panel | 24 × 2 LCD, 7-segment program number, eight-segment meters, six function keys, page keys, MEMORY, STORE, EDIT, BYPASS, data dial | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63B03YP (IC2) | CPU: program, panel, MIDI on its serial port | on-chip registers `$00`–`$1F` | documented; code (the address) |
| H2 | YSP99 LZ95D59 (IC6) | gate array: clocks, ROM and card paging, RAM and ROM enables, DSP control serialiser | not known | documented |
| H3 | HD63B50P (IC5) | ACIA between the CPU and the gate array's DSP control link | `$0700` control and status, `$0701` data | documented; code (the address) |
| H4 | XM249 EPROM, 1 Mbit (IC3); an HN27C301AG in the F dump | program | paged | documented; reported (the part) |
| H5 | KM62256BLP-8 (IC4) | 32 KB battery-backed SRAM | from `$0800` | documented; code (the address) |
| H6 | YM6007 (IC20) | DSP2, the main effect | — | documented |
| H7 | YM6104 (IC17, IC19) | DEQ2, before and after the DSP2 | — | documented |
| H8 | YM3807 (IC18) | MOD | — | documented |
| H9 | MS51464 × 7 (IC21–27) | delay DRAM | — | documented |
| H10 | PCM1760P (IC35), DF1760P (IC29) | ADC and its filter | — | documented |
| H11 | PCM63P (IC106, IC206), YSF210 (IC28) | DACs and their filter | — | documented |

## Memory map

From the revision F code; the service manual gives the paging pins but no addresses.

| ID | Range | What | Tag |
|---|---|---|---|
| A1 | `$0000`–`$001F` | the 6303Y's on-chip registers; port `$17` selects the ROM or card page | code |
| A2 | `$0040`–`$013F` | internal RAM | code |
| A3 | `$0400` | panel keys and status in (read at power-on for the test-mode keys) | code |
| A4 | `$0500` | LED strobe | code |
| A5 | `$0700`–`$0701` | the HD63B50 ACIA: the DSP control link | code |
| A6 | `$0800`–about `$1FFF` | external SRAM; the stack near `$1E9B` | code; inferred (the top) |
| A7 | `$6000`–`$7FFF` | 8 KB window for a page of the EPROM or the card; the page's ID byte at `$7FFF`; page table at `$90B9` | code; inferred (the size) |
| A8 | `$8000`–`$FFFF` | the fixed kernel: the EPROM's top 32 KB (`0x18000`–`0x1FFFF`), with the vectors | code |

The DSP chips are not in this map: the CPU reaches them only through the ACIA (A5) and the gate array. A command is
four bytes: chip select (`$80` for the DSP2), register (bit `$20` for a read) and data, sent by the routine at
`$9C16`; the routine at `$9C6C` reads bytes back. Each effect's DSP block, about 1 KB, is streamed from its EPROM page
by `$9ACB` when a program is recalled (code).

## Sources

Yamaha's service and owner's manuals; the collection's note for the F dump's chip. Full list in
[sources.md](https://wiki.jamtronix.com/spx990/sources/index.md).
