# SP-1200: hardware

All from E-mu's SP-1200 service manual (1987, [Internet Archive](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) unless a row says otherwise.

## I/O

All rows: documented (SP-1200 service manual, 1987), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mix out | out | 1/4" jack | mono unbalanced | the sum of the eight channels |
| IO2 | Channel outputs 1–8 | out | 1/4" TRS jack | mono unbalanced: the tip carries the unfiltered channel, the ring the filtered one | a plug in the jack takes that channel out of the Mix out, which carries the filtered channels; 1 kΩ output impedance (documented; [owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| IO3 | Metronome out (Clock Out) | out | 1/4" jack | 24 pulses a quarter note, 5 V, about 6 ms | |
| IO4 | Clock in | in | 1/4" jack | pulses, 1–5 V, at least 1 ms; divided by 1–99, so 12 to 1188 a quarter note | |
| IO5 | SMPTE in, out | in; out | 1/4" jack | SMPTE time code, 24, 25 and 30 frames; the input also reads SP-12 data cassettes | |
| IO6 | Sample in | in | 1/4" jack | mono unbalanced, mic to line level; gain 0, 20 or 40 dB | |
| IO7 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | |
| IO8 | Footswitches, three | in | 1/4" jack | momentary, normally open: run/stop, single step, tap tempo or repeat | |
| IO9 | Mains | in | IEC socket with fuse | 110 or 220 V by a switch | |
| R1 | Reissue: channel and mix outputs | out | 1/4" TRS jacks, separate for filtered and unfiltered | balanced; a TS plug gives the original unbalanced output and impedance | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)) |
| R2 | Reissue: memory card | in, out | SD card slot | storage, in place of the floppy | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)) |
| R3 | Reissue: power | in | locking XLR-style connector from an external supply | polarity not stated | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)) |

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

The playback is digital up to one shared DAC; everything after it, the demultiplexer, sample-and-holds, filters and mixer, is analogue.

```mermaid
flowchart LR
  panel([buttons, sliders, LCD, LEDs]):::ext -.-> cpu["Z80A, 3.3 MHz; CTC, SIO; 8 KB boot EPROM, 64 KB RAM"]:::dig
  io([MIDI, SMPTE, clock, floppy]):::ext -.-> cpu
  cpu -.-> uc["microcontroller: registers, adders, microcode PROM"]:::dig
  mem["sound RAM: 4464 DRAMs, 256K 12-bit words"]:::dig --> uc
  uc --> dac["12-bit DAC, time-shared by 8 channels"]:::conv
  lvl["8-bit level DAC"]:::conv -.-> dac
  uc -.-> lvl
  dac --> sh["demultiplexer, 8 sample-and-holds"]:::ana --> flt["filters: SSM2044 on 1–2, fixed on 3–6, none on 7–8"]:::ana --> mix["mixer"]:::ana --> outs([Mix, channel outs]):::ext
  inp([Sample in]):::ext --> aaf["gain, anti-alias filter"]:::ana --> sar["comparator and SAR, using the 12-bit DAC"]:::conv --> mem
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the microcontroller, stock firmware

The "microcontroller" runs a fixed microcode, not a program the OS loads; the Z80 only gives it each sound's start, length, pitch step and level.

```mermaid
flowchart LR
  subgraph UC["microcontroller (fixed microcode)"]
    direction LR
    reg["register file: start, length, pitch, level for 8 channels"]:::dig -.-> add["adders: step through memory, dropping or repeating samples"]:::dig
    add -.-> addr["sound RAM address"]:::dig
    add -.-> lv["level to the level DAC"]:::dig
  end
  cpu["Z80 OS, from disk"]:::dig -.-> reg
  addr -.-> ram["sound RAM"]:::dig
  ram --> dac["12-bit DAC"]:::conv
  class UC box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known for E-mu's units. For the reissue, [mod_pr4x1s](https://sp1200.pr4x1s.fm/) loads a modified build of Rossum's 1.04 into memory, so it is gone at power-off (reported: [altstrument](https://altstrument.org/devices/rossum-electro-music-sp-1200/)). Rossum's reissue keeps the original circuit and board layouts with few exceptions, expands the sample memory to the most the original sound engine can address, and adds memory-card functions to the OS (documented: [Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Playback | the microcontroller steps each channel through sound RAM; pitch is changed by stepping by more or less than one sample, so samples are dropped or repeated | digital (discrete logic and PROM) | documented; reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200)) |
| K2 | Converter | one 12-bit linear DAC, multiplexed over 8 channels; an 8-bit multiplying DAC on its reference sets each channel's level | converter | documented |
| K3 | Sampling | the same 12-bit DAC with a comparator and a successive-approximation register, under CPU control, at 26.04 kHz | converter | documented |
| K4 | Channel separation | a demultiplexer and a sample-and-hold for each channel | analogue | documented |
| K5 | Filters | channels 1 and 2: SSM2044 filters swept by an envelope; channels 3 to 6: fixed low-pass filters in two pairs; 7 and 8: none. No reconstruction filter as such | analogue | documented; reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200)) |
| K6 | Mixer | channel outputs summed into the mix output; the metronome is added to the mix only | analogue | documented |
| K7 | Oscillators, LFO, effects | none | — | documented |
| K8 | Dynamics | the eight play buttons are read for force by a piezo sensor, through the slider ADC | analogue, converter | documented; reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200)) |
| R4 | Reissue filters | SSI2144 in place of the SSM2044, which is no longer made; filter envelopes can be turned off at power-on | analogue | documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)); reported ([Gearnews](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80A, 3.3 MHz | documented |
| P2 | Program memory | 8 KB EPROM (boot); the OS in 64 KB of dynamic RAM, loaded from disk | documented |
| P3 | Sound memory | 256K 12-bit words in four banks of 2.5 s; a sound can't cross a bank, so 2.5 s at most | documented |
| P4 | Sample format | 12-bit linear, 26.04 kHz | documented |
| P5 | Sample time | 10 s; the reissue 20 s | documented; documented ([Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)) |
| P6 | Sounds, sequences | 32 sounds in four banks of eight; 100 segments and 100 songs; about 5,000 notes | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)); reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-1200)) |
| P7 | Voices | 8 channels | documented |
| P8 | Logic | 74HCT series throughout, to keep the power supply small; 74LS parts overload it | documented |
| P9 | Power supply | +5, +15, −15 and +12 V | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A | CPU | — | documented |
| H2 | Z80 CTC | button and slider scan every 1.2 ms; sequencer timing (two counters cascaded for 0.1 BPM steps); SMPTE and sync bit clocks | not stated | documented |
| H3 | Z80 SIO | channel A: MIDI and the floppy; channel B: SMPTE and sync; IC126 switches part of channel B to the floppy while it runs | not stated | documented |
| H4 | EPROM, 8 KB | boot, diagnostics, cassette/MidiDisk interface | — | documented |
| H5 | Dynamic RAM, 64 KB | OS, variables, stack, sequences | — | documented |
| H6 | 4464 DRAMs (64K × 4) | sound memory | not on the CPU's bus; reached through latches IC70 and IC71 | documented |
| H7 | PALs | CPU memory decode (the RAM PAL), sound memory timing (IC69) | — | documented |
| H8 | 12-bit DAC, 8-bit multiplying DAC | sound and level | — | documented |
| H9 | 8-input ADC | sliders, and the dynamic buttons through a 4053 switch | two I/O ports | documented |
| H10 | 2 × SSM2044 | dynamic filters on channels 1 and 2 | — | documented |
| H11 | LM311, one-shot IC94, flip-flop IC95 | SMPTE bi-phase decoding | — | documented |
| H12 | microcontroller | discrete: register file RAM, adders, microcode PROM | — | documented |
| R5 | Reissue: Z80 SIO | channel A: MIDI | I/O `0x50` data, `0x51` control; channel B set up at `0x53` | code (1.04); channel B's port inferred from the layout |
| R6 | Reissue: Z80 CTC | timing | I/O `0x48`–`0x4B` | code (1.04) |
| R7 | Reissue: display | two-line character LCD with an HD44780-style command set: line 1 at `0x80`, line 2 at `0xC0`, a busy flag in bit 7 | I/O `0xA0` command, `0xA1` data, `0xA2` busy flag | code (1.04); the controller type inferred |

## Memory map

Not given in the service manual beyond the RAM test's range: the CPU RAM test covers `0x2000`–`0xFFFF` (documented),
so the boot EPROM very probably sits at `0x0000`–`0x1FFF` and RAM above it (inferred). LEDs, display, buttons, ADC,
CTC, SIO and the microcontroller's latches are Z80 I/O ports (documented); their numbers are not given in the text read.

### Reissue 1.04 (code)

From the Rossum reissue's 1.04 image ([R1](https://wiki.jamtronix.com/sp-1200/sources/index.md#firmware-builds-read)). Rossum states the reissue keeps the original
Z-80 and memory map (documented: [Rossum, SP-1200 documentation](https://www.rossum-electro.com/pages/documentation)), so
these ports very probably match E-mu's units (inferred); none was checked against an E-mu OS.

| ID | Address | What | Tag |
|---|---|---|---|
| Z1 | `0x0000`–`0x614F` | the 1.04 image, code with text between; its last 16 bytes are a trailer ([R7](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#R7)) | code |
| Z2 | `0x6140`–`0x691F` | work RAM the start-up code fills and clears; the interrupt vectors at `0x6150`; a MIDI out queue at `0x6700` | code |
| Z3 | I/O `0x40`, `0x41` | read and written often; on the SP-12 these are the panel's buttons and lamps | code; role inferred |
| Z4 | I/O `0x48`–`0x4B` | Z80 CTC; the start-up code writes its vector base to `0x48` | code |
| Z5 | I/O `0x50`–`0x53` | Z80 SIO: `0x50` channel A data (MIDI), `0x51` channel A control, `0x53` channel B control | code |
| Z6 | I/O `0x58`, `0x60`–`0x63` | read (`0x58`, `0x62`, `0x63`) and written (`0x60`, `0x61`); roles not traced | code |
| Z7 | I/O `0x88`, `0x8C`, `0x90` | written only; on the SP-12 `0x88` is a control latch | code; role inferred |
| Z8 | I/O `0x94`, `0x98`, `0x9C` | written only, often as an address pair (`RST 08` writes HL to `0x98` and `0x9C`); on the SP-12 they set the sample memory's control and address | code; role inferred |
| Z9 | I/O `0xA0`–`0xA2` | the display ([R7](#R7)) | code |
| Z10 | I/O `0xC0` | read and written; role not traced | code |

## Sources

E-mu's SP-1200 service manual (1987), with a theory of operation and schematics; the owner's manual; Rossum Electro-Music's pages for the reissue. Full list in [sources.md](https://wiki.jamtronix.com/sp-1200/sources/index.md).
