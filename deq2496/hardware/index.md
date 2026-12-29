# Behringer DEQ2496: hardware

V2 hardware unless said otherwise. Addresses are runtime addresses in firmware 2.5.

## I/O

All rows: documented (DEQ2496 user manual: rear-panel drawing and specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN IN L, R | in | 2 × XLR | mono balanced each | 22 kΩ, max +12 or +22 dBu |
| IO2 | MAIN OUT L, R | out | 2 × XLR | mono balanced each | 100 Ω, max +12 or +22 dBu |
| IO3 | AUX OUT L, R | out | 2 × 1/4" TRS | mono balanced each | 100 Ω, max +12 dBu |
| IO4 | RTA/MIC IN | in | XLR | mono balanced | 2 kΩ, switchable +15 V phantom |
| IO5 | DIGITAL IN 1 | in | XLR | digital stereo (AES/EBU or S/PDIF) | 110 Ω |
| IO6 | DIGITAL OUT 1 | out | XLR | digital stereo (AES/EBU or S/PDIF) | 110 Ω |
| IO7 | DIGITAL IN 2 | in | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO8 | DIGITAL OUT 2 | out | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO9 | WORDCLOCK IN | in | BNC | clock | 44.1–96 kHz |
| IO10 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO11 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO12 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO13 | Mains | in | IEC | mains power | 85–250 V |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

Analogue only around the converters; all processing is digital. The chips are the reported V2 ones. Which converter serves which socket, and how audio is routed between the chips, have not been traced [inferred]; which SHARC does what is in [P1](#P1) and [P2](#P2).

```mermaid
flowchart LR
  ain(["MAIN IN L, R"]):::ext --> pre["input stage"]:::ana --> ad["A/D, AK5393"]:::conv --> dsp["2 x SHARC, ADSP-21065L"]:::dig
  mic(["RTA/MIC IN"]):::ext --> mp["mic preamp, 15 V phantom"]:::ana --> cod["codec, AK4524"]:::conv --> dsp
  din(["digital in: XLR, TOSLINK, word clock"]):::ext --> dix["transceiver, AK4114"]:::dig --> dsp
  dsp --> da["D/A, AK4393"]:::conv --> out["output stage, bypass relays"]:::ana --> ao(["MAIN OUT L, R"]):::ext
  dsp --> dix --> dout(["digital out: XLR, TOSLINK"]):::ext
  dsp --> cod --> aux(["AUX OUT L, R"]):::ext
  ctl(["MIDI, keys, wheels"]):::ext -.-> cpu["host CPU, Blackfin BF531"]:::dig
  fl["flash, 512 KB"]:::dig -.-> cpu
  cpu -.-> lcd["LCD, 320 x 80"]:::dig
  cpu -.->|"program, settings"| dsp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSPs, stock firmware

From the two SHARC programs and the Blackfin's audio interrupt ([P1](#P1) to [P10](#P10)) [code]. Where the feedback filters sit among the filters, and how each output tap is taken, is from the manual [documented; inferred].

```mermaid
flowchart LR
  in["DSP A: input select"]:::dig --> eq["DSP A: graphic EQ, parametric EQ, feedback filters"]:::dig --> dyn["DSP A: compressor or expander, dynamic EQ"]:::dig --> w["DSP B: stereo imager"]:::dig --> lim["DSP B: peak limiter, dither"]:::dig --> dl["Blackfin: delay"]:::dig --> o["outputs"]:::dig
  in --> rta["DSP B: 61-band analyser"]:::dig
  rta -.->|"auto EQ"| eq
  in -->|"output tap"| dg["digital out, AUX OUT"]:::dig
  eq --> dg
  dyn --> dg
  w --> dg
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None published.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BB1 | Sound source | none for the music path; a pink-noise generator for measuring | digital, DSP | documented |
| BB2 | Graphic EQ | 31 third-octave bands | digital, DSP | documented |
| BB3 | Parametric EQ and feedback filters | up to 10 filters a side, each a parametric band or a feedback notch | digital, DSP | documented |
| BB4 | Dynamic EQ | up to 3 filters a side whose gain follows the level in their band | digital, DSP | documented |
| BB5 | Dynamics | compressor or expander (DSP A), and a peak limiter with zero attack (DSP B, [P7](#P7)) | digital, DSP | documented; code |
| BB6 | Stereo imager | width of the stereo signal | digital, DSP | documented |
| BB7 | Delay | up to 300 ms a channel, made by the Blackfin and not by a DSP ([M11](#M11)) | digital, host CPU | documented; code |
| BB8 | Analyser | 61-band FFT analyser, level meters, auto EQ from the mic input | digital | documented |
| BB9 | Bypass | relays join analogue in to out, also with the power off; module bypasses are digital | analogue; digital | documented; measured 15 Dec 2026 (power off) |
| BB10 | Conversion | 24-bit, 44.1 to 96 kHz | converter | documented; reported (the chips) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor (V2) | Analog Devices Blackfin ADSP-BF531 | reported ([Malvineous](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md)); code (the instruction set) |
| H2 | Host processor (V1) | an ARM core: the 1.4 application opens with an ARM exception vector table | code |
| H3 | Audio DSPs | 2 × Analog Devices ADSP-21065L (SHARC) | reported |
| H4 | Program flash | 512 KB, SST39SF040 | reported; code (its unlock sequence) |
| H5 | RAM | 2 MB SDRAM, seen as two halves: `0x000000`–`0x0FFFFF` and `0x400000`–`0x4FFFFF` | reported (the size); code; measured 28 Dec 2026 (its set-up register) |
| H6 | Converters | AKM 24-bit (AK5393 ADC, AK4393 DAC, AK4524 codec), AK4114 digital audio transceiver | reported |
| H7 | Display | 320 × 80 monochrome LCD with no controller of its own (see M6) | code |
| H8 | MIDI | DIN in, out and thru on the UART | documented; code |
| H9 | Clocks | crystal 30 MHz, core 300 MHz, system 100 MHz: worked out from the clock registers and the UART's divisor. At 96 kHz the Blackfin has 3,125 cycles for each sample | measured 28 Dec 2026 (the registers); inferred (the figures) |
| H10 | Caches | instruction cache on, data cache off: code in SDRAM runs fast once cached, each data read from SDRAM is slow | measured 28 Dec 2026 (the registers) |
| H11 | DSP time | the firmware works out the sample rate as 60,000,000 ÷ period, so a DSP has 625 cycles a sample at 96 kHz. Stock DSP A uses about 600 of them, DSP B about 316, the rest going to the analyser | code; inferred (cycles counted in a simulator) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | SST39SF040 | program, presets, settings, boot logo | async bank 0, `0x2000_0000` | code |
| C2 | ADSP-21065L (A) | audio DSP | async bank 1, `0x2010_0000` | code (it loads a program and writes settings there) |
| C3 | ADSP-21065L (B) | audio DSP | async bank 2, `0x2020_0000` | code, as C2 |
| C4 | AKM converters / AK4114 | audio I/O | SPI (master, 16-bit words) | code (the SPI set-up); the target inferred |

## Memory map

From the code: the application's boot-stream block headers give every load address, and the code's own
accesses give the rest.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x0000_8000`–`0x0006_B312` | SDRAM: application code and data (the boot stream loads them here) | code |
| M2 | `0x2000_0000`–`0x200F_FFFF` | flash: JEDEC unlock at `0x2000_AAAA` / `0x2000_5554` (the chip's `5555` / `2AAA`). The chip sits on the low half of a 16-bit bus, so the code reads flash offset `n` at `0x2000_0000 + 2n`, up to `0x200F_FFFF` | code |
| M3 | `0x2010_0000`, `0x2020_0000` | the two SHARCs: a 32-bit word moved as four byte accesses to one address, register = offset ÷ 2 | code |
| M4 | `0xFF80_6000`–`0xFF80_7937` | L1 data, zero-filled at boot: DMA buffers for SPORT0 receive (`0xFF80_6010`), SPORT1 transmit (`0xFF80_6024`) and the **LCD frame** (`0xFF80_6038`, 6,400 bytes) | code |
| M5 | `0xFFA0_8000`–`0xFFA0_8211` | L1 instruction memory: the start-up code (the entry point) | code |
| M6 | PPI + DMA channel 0, timers 0 and 1 | **the LCD is driven directly**: the PPI streams the frame buffer in an endless DMA loop; timer 0 is the line pulse and timer 1 the frame pulse (every 80 lines) | code; the pulse roles inferred from their periods |
| M7 | Timer 2 (PWM, period 1,000) | set from the CONTRAST value | code; that it is the LCD bias is inferred |
| M8 | SPORT0 receive and transmit, SPORT1 transmit | 32-bit words, small 4-word DMA loops: the running link to the DSPs or converters | code; the role inferred |
| M9 | UART | MIDI; the receive state machine reads `UART_RBR` (`0xFFC0_0400`) | code |
| M10 | GPIO | pins 2, 6 and 7 inputs, the rest outputs | code |
| M11 | `0x004C_0000`–`0x004F_FFFF` | SDRAM: the output delay, a ring of 32,768 stereo frames (341 ms at 96 kHz), two 32-bit words a frame with the 24-bit sample in the upper bits. The write offset is at `0xFF80_6034`; the word at `0xFF80_6030` chooses which output pair is kept | code; measured 28 Dec 2026 (the sample format) |
| M12 | `0xFF80_4000`–`0xFF80_5FFF` | L1 data that 2.5 names nowhere: free for code of your own | code |

## Inside the firmware

For anyone changing 2.5. P1 to P3 and P10 to P13 give the Blackfin's addresses, P5 to P9 the
DSP's own (code in 48-bit words, data in 32-bit words unless marked).

| ID | Item | What is known | Tag |
|---|---|---|---|
| P1 | DSP A's program | `0x41600` in the Blackfin's memory, 642 instructions: inputs, then the graphic and parametric EQ (some 41 filter sections a side), then the compressor and the dynamic EQ | code |
| P2 | DSP B's program | `0x439B4`, 1,086 instructions: stereo width, limiter, dither, and the analyser in the time left over | code |
| P3 | Loading them | reset (both at once) `0xA146`, loader `0xA180`, called for A at `0x894C` and for B at `0x895A`; one register read `0xA07A`, written `0xA0D6` | code |
| P4 | Reading a cell | the host gets the upper 14 bits of a float: 4064 is 1.0, and 32 counts are 6.02 dB | code; inferred (the scale) |
| P5 | Input levels | A `0xC003`–`0xC006`, for the unit's meters | code |
| P6 | Compressor | the detector takes a side's level at A `0x827D` (left) and `0x828E` (right), before the dynamic EQ. Eight gain calculators, four a side with the compressor first, 27 cells each from `0xC197`; their gains from `0xC187` | code |
| P7 | Limiter | B `0x833F`–`0x835C`: output = input × threshold ÷ the larger of envelope and threshold. Thresholds `0xC044` and `0xC049`, envelopes `0xC045` and `0xC04A` (left, right). It works on samples, so peaks between samples can pass the threshold | code; measured 29 Dec 2026 (true peak over the threshold) |
| P8 | Free in DSP A | code `0x8382`–`0x87FF`, data `0xC300`–`0xC30D` | code |
| P9 | Free in DSP B | code from `0x8600` up to the data at 48-bit `0x9000`; data `0xC400`–`0xDBFF` | code |
| P10 | Audio interrupt | `0xFFA0_8160`: four 32-bit words a sample in from SPORT0, one pair through the ring of M11, all four on. The ring holds the main output after compressor and limiter with the I/O page set as usual | code; measured 29 Dec 2026 (what the ring holds) |
| P11 | Tasks | a cooperative scheduler with 8 slots at `0x3BCE8`, 28 bytes each; stock starts four. Make a task `0xB0CC`, start it `0xB3B6`, sleep or wait `0xB40A`, let others run `0xB220` | code |
| P12 | Key numbers | 1 to 3 the push of the upper, large and lower wheel, 4 PAGE, 5 A, 6 B, 7 METER, 8 RTA, 9 COMPARE, 10 MEMORY, 11 to 19 GEQ, PEQ, DEQ, WIDTH, FBD, DYN, UTILITY, I/O, BYPASS. An event is `0x80` + key for a short press, `0x40` + key for a held one | code; measured 28 Dec 2026 (all but COMPARE, UTILITY, BYPASS) |
| P13 | Settings slots | bytes `0x1F8` to `0x1FD` of each 512-byte slot are never written | code; measured 29 Dec 2026 (all 16 slots of one unit) |

## Sources

Chip list from [Malvineous' write-up and photo](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) of the main board; everything else from the 2.5 code
([sources.md](https://wiki.jamtronix.com/deq2496/sources/index.md)).
