# Roland SP-404 family: hardware

Nothing here was measured or traced by us; the MKII processor and OS rows are also checked against strings in Roland's 5.52 images ([R2](https://wiki.jamtronix.com/sp-404/sources/index.md#R2), [R3](https://wiki.jamtronix.com/sp-404/sources/index.md#R3)). The MKII rows come from Roland's reference manual and from board photographs
and firmware work published by [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md);
the SX rows from its owner's manual and from [jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md),
which cites Roland's SX service notes; the SP-404 rows from Roland's SP-404 service notes.

## I/O

### SP-404MKII

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | PHONES | out | 1/4-inch stereo jack, and a 3.5 mm stereo mini jack | stereo | documented |
| IO2 | LINE OUT L/MONO, R | out | 1/4-inch TRS jacks | mono balanced each (impedance balanced) | documented |
| IO3 | LINE IN L/MONO, R | in | 1/4-inch jacks | mono unbalanced each | documented |
| IO4 | MIC/GUITAR IN | in | 1/4-inch TRS jack for a mic, 1/4-inch jack for a guitar | mono | documented |
| IO5 | MIDI IN, MIDI OUT | in, out | 3.5 mm stereo mini jacks | MIDI over TRS; Roland names its BMIDI cables | documented |
| IO6 | USB | in, out | USB-C | USB audio (class 2.0, no driver), USB MIDI, and an undocumented serial port ([midi-undocumented.md](https://wiki.jamtronix.com/sp-404/midi-undocumented/index.md#summary)); powers the whole unit from a 5 V, 1.5 A or better USB-C source over a C-to-C cable, but not from a USB-A port | documented; reported for the serial port |
| IO7 | DC IN | in | jack | DC from the supplied adaptor, polarity not stated | documented |
| IO8 | Battery | in | 6 × AA, alkaline or Ni-MH | about 2.5 h (alkaline) or 3.5 h (Ni-MH) | documented |
| IO9 | SD card | in, out | SD slot | SDHC and SDXC; exFAT SDXC since 5.50; cards up to 1 TB since 3.00 | documented |

### SP-404SX and SP-404A

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO10 | LINE IN L, R | in | RCA | mono unbalanced each | documented |
| IO11 | LINE OUT L, R | out | RCA | mono unbalanced each | documented |
| IO12 | PHONES | out | 1/4-inch stereo jack | stereo | documented |
| IO13 | MIC IN | in | 1/4-inch jack | mono; a built-in mic is used when nothing is plugged in | documented |
| IO14 | MIDI IN | in | 5-pin DIN | MIDI | documented |
| IO15 | DC IN | in | jack | from the adaptor, polarity not stated | documented |
| IO16 | SD card | in, out | SD slot, screwed cover | SD and SDHC up to 32 GB; holds all samples and patterns | documented |

### SP-404

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO17 | LINE IN L, R; LINE OUT L, R | in, out | RCA | mono unbalanced each | documented |
| IO18 | PHONES, MIC | out, in | 1/4-inch stereo jack; 1/4-inch jack | stereo; mono | documented |
| IO19 | MIDI IN | in | not stated (an opto-coupler on the board) | MIDI | documented |
| IO20 | DC IN | in | jack | 9 V, polarity not stated; or 6 × AA | documented |
| IO21 | Memory card | in, out | CompactFlash, 32 MB to 1 GB | samples and patterns beyond the internal memory | documented |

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

MKII: everything between the converters is digital. Roland's audio diagram and the chips reported by
[jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md); which chip feeds which socket is inferred.

```mermaid
flowchart LR
  in([LINE IN, MIC/GUITAR]):::ext --> adc["PCM1802 ADC"]:::conv --> bmc["Roland BMC + 32 MB SDRAM"]:::dig
  bmc --> dac["PCM4104 DAC"]:::conv --> out([LINE OUT, PHONES]):::ext
  cpu["i.MX RT1062 + 64 MB SDRAM"]:::dig -- "SAI audio" --> bmc
  bmc -.->|"UART 1 Mbaud: effects, LEDs, SHIFT"| cpu
  cpu -.-> mem["eMMC 16 GB, 2 × 4 MB NOR, SD"]:::dig
  panel([pads, knobs, keys]):::ext -.-> cpu
  cpu -.-> oled([OLED 128 × 64]):::ext
  usb([USB-C]):::ext -.- hub["USB2422 hub"]:::dig
  hub -.- cpu
  hub --- bmc
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The hub's two devices: the serial port from the main processor, USB audio and MIDI from the BMC (reported by
[nickpetty/dm-404](https://github.com/nickpetty/dm-404) and [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md); not settled).

SX and A, from the service-notes block diagram as reported by [jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md):

```mermaid
flowchart LR
  sd([SD card]):::ext -.-> cpu["SH7263 (SH-2A), 2 × 8 MB SDRAM, 4 MB NOR"]:::dig
  midi([MIDI IN]):::ext -.-> cpu
  panel([pads, knobs]):::ext -.-> cpu
  cpu -- "sample blocks by DMA" --> wsp["WSP mixing and effects DSP, 8 MB SDRAM"]:::dig
  in([LINE IN, MIC]):::ext --> codec["AK4556 codec"]:::conv --> wsp
  wsp --> codec
  codec --> out([LINE OUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

SP-404, from its service notes' parts list (the converter is one AK4552 codec):

```mermaid
flowchart LR
  cf([CompactFlash]):::ext -.-> ga["LC24085B interface, LC4032V CPLD"]:::dig
  ga -.-> cpu["µPD703107 (V850), NOR and NAND flash, SDRAM"]:::dig
  midi([MIDI IN]):::ext -.-> cpu
  cpu -.-> dsp["TC220C DSP (MR3)"]:::dig
  in([LINE IN, MIC]):::ext --> codec["AK4552 codec"]:::conv --> dsp
  dsp --> codec
  codec --> amp["op-amps"]:::ana --> out([LINE OUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the i.MX RT1062, stock firmware

The main processor plays the samples and mixes them; the BMC applies the effects ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md); its audio block is 1.333 ms).

```mermaid
flowchart LR
  subgraph CPU["system program (APP1) on the i.MX RT1062"]
    direction LR
    smp["sample voices, 32"]:::dig --> mix["pad mix to buses"]:::dig
    seq["pattern sequencer, 480 PPQN"]:::dig -.-> smp
    ts["time stretch, pitch"]:::dig --> smp
    sg["sound generator"]:::dig --> mix
  end
  pads([pads, MIDI]):::ext -.-> smp
  mix -- "SAI" --> bmc["BMC (next diagram)"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Roland BMC, stock firmware

Its program (APP0) is encrypted, so only the routing from Roland's audio diagram is shown (documented); what runs where inside the chip is not known.

```mermaid
flowchart LR
  subgraph BMC["Roland BMC, APP0"]
    direction LR
    ifx["INPUT FX, 17"]:::dig
    b12["BUS 1, BUS 2: 42 MFX"]:::dig --> b34["BUS 3, BUS 4"]:::dig
    ifx --> b12
  end
  i([inputs via ADC]):::ext --> ifx
  cpu["sample mix from the CPU"]:::dig --> b12
  b34 --> o([outputs via DAC, USB audio]):::ext
  class BMC box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The published MKII firmwares change only the main processor's program (APP1); none changes APP0. They add voices made
on the CPU: synths and drum synths in [DOOM OS](https://klangfeldlabs.com/doom-os), [SP-ETC](https://github.com/tracelistener/SP-ETC) and
[Side-Piece](https://freakierfirmware.com/sp-404mk2/), speech in [Tallfree](https://github.com/izzieg-byte/tallfree), and per-pad filters in
the examples of [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/ON_A_UNIT.md) (reported). On the SX,
[EXTRAfirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware) adds a CPU resampler for varispeed and chromatic play, and
[404Next](https://github.com/jeromeboivin/404next) adds a drum synth and a sidechain (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sample playback (MKII) | 32 voices of 16-bit samples at 48 kHz, read from SDRAM | digital, i.MX RT1062 | documented; the chip reported |
| K2 | Time stretch and pitch (MKII) | per pad, with BACKING and ENSEMBLE algorithms | digital, i.MX RT1062 | documented; the chip reported |
| K3 | Effects (MKII) | 42 MFX on BUS 1 and 2, a related set on BUS 3 and 4, 17 input effects | digital, BMC | documented; the chip reported |
| K4 | Converters (MKII) | a PCM1802 ADC and a PCM4104 DAC | converter | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SOURCES.md)) |
| K5 | Sample playback (SX) | 12 mono or 6 stereo voices at 44.1 kHz, read and time-modified in software on the CPU and sent to the WSP in blocks | digital, SH7263 | documented; the chips reported |
| K6 | Effects (SX, SP-404) | 29 types | digital (SX: the WSP, a two-core DSP with its own 16.9344 MHz clock; SP-404: the TC220C) | documented; the chip reported for the SX ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/wsp.md)) |
| K7 | Converters (SP-404, SX) | SP-404: AK4552 codec, 24-bit A/D and D/A; SX: AK4556 codec | converter | documented (SP-404); reported for the SX ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/wsp.md)) |
| K8 | Oscillators, filters, LFO in the analogue domain | none | — | documented |

## Specifications

| ID | Item | SP-404MKII | SP-404SX / A | SP-404 | Tag |
|---|---|---|---|---|---|
| P1 | Polyphony | 32 voices | 12 (6 stereo) | 12 | documented |
| P2 | Sample format | 16-bit linear, 48 kHz | 16-bit linear WAV or AIFF, 44.1 kHz | Roland's own format at 44.1 kHz, STANDARD or LO-FI; WAV and AIFF in and out | documented |
| P3 | Storage | 16 GB internal: 16 projects of 10 banks × 16 samples and 16 patterns; SD for import, export and backup | all on the SD card: 10 banks × 12 samples and 12 patterns | internal 2 banks × 12; CompactFlash 8 more banks | documented |
| P4 | Longest sample | 16 min (about 185 MB) | about 180 min stereo (2 GB) | not stated | documented |
| P5 | Sequencer | 480 ticks per quarter note; 1–64 bars | 96 ticks; 1–99 bars; about 16,000 notes | 96 ticks; 1–99 bars; about 8,000 notes | documented |
| P6 | Pads | 16 + sub pad, velocity sensitive, RGB | 12 + sub pad | 12 | documented |
| P7 | Display | 128 × 64 OLED | 3-character 7-segment LED | 3-character 7-segment LED | documented |
| P8 | CPU | NXP i.MX RT1062, Cortex-M7, rated 600 MHz | Renesas SH7263 (SH-2A with FPU), probably 200 MHz | NEC µPD703107 (V850E family) | reported (MKII, SX); for the MKII the RT1060 family also code ([H1](#H1)); documented (SP-404), the family inferred from the part number |
| P9 | Power | adaptor 1,100 mA; USB 1,500 mA; 6 × AA | adaptor or 6 × AA | 9 V DC, 300 mA, or 6 × AA | documented |
| P10 | Size, weight | 178 × 276 × 71 mm, 1.1 kg | not restated | 177.6 × 256.7 × 72.1 mm, 1.3 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NXP i.MX RT1062 (Cortex-M7, FPU) | MKII main processor; runs APP1 on micro T-Kernel. APP1 5.52 names the RT1060 family (`MIRXRT1060-EVK.bin`, `i.MX ReBoot Menu`, `PAD 2: IMX`), carries the banner `micro T-Kernel Version 2.00.44`, and is little-endian Thumb-2 code with a Cortex-M vector table; it holds LLVM libc++abi's recursive-initialisation message, which points to a Clang-based compiler such as Arm Compiler 6 rather than GCC | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); code (strings, vector table); inferred (the compiler; [nickpetty/dm-404](https://github.com/nickpetty/dm-404) reports an Arm Compiler scatter table) |
| H2 | Roland BMC (trade records name a Fujitsu custom IC MB8AL1031) | MKII effects processor and, by others' notes, USB audio and MIDI; runs APP0. A co-processor beside the i.MX, not the main CPU: APP1 5.52 talks to it (`send sysexc to enable BMC out`, `BMC Erase...`, `BMC: %s`) and its update menu lists it beside the i.MX (`PAD 1: BMC`, `PAD 2: IMX`); APP0's banner names `TD003_C0A`, version 1.03, build 07426 | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); code (strings) |
| H3 | ESMT M12L5121632A (64 MB), M12L2561616A (32 MB) | MKII SDRAM for the CPU and the BMC | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| H4 | 16 GB eMMC; two MX25L3233F (4 MB NOR each) | MKII storage; one NOR holds the CPU's loader and APP1 | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| H5 | Microchip USB2422 | MKII two-port USB hub (`0424:2422`) | — | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/00-findings.md)) |
| H6 | TI PCM1802, PCM4104 | MKII ADC, DAC | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SOURCES.md)) |
| H7 | Solomon Systech SSD1309 | MKII OLED controller | — | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SOURCES.md)) |
| H8 | Renesas SH7263 (R5S72631 or R5S72633), 16.665 MHz crystal | SX and A main processor (IC4) | on-chip I/O at `0xFFFC0000` up | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md)) |
| H9 | WSP (IC18; no part number given) | SX mixing and effects DSP, two cores, with its own 8 MB SDRAM (IC19) and AK4556 codec (IC13) | `0x30000000` (CS4, uncached) | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/wsp.md)) |
| H10 | 2 × 8 MB SDRAM, 4 MB NOR | SX memory (IC6, IC7; IC5) | CS3; CS0 | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md)) |
| H11 | NEC µPD703107AGJ | SP-404 CPU (IC2) | — | documented |
| H12 | TC220CCA0AF-B01, marked MR3 | SP-404 DSP (IC10) | — | documented |
| H13 | Lattice LC4032V; LC24085B | SP-404 custom logic (IC11); card interface gate array (IC4) | — | documented |
| H14 | MBM29LV160BE (NOR), TC58DVM72A1 (NAND), M12L16161A (SDRAM) | SP-404 program flash (IC8), sample flash (IC6), RAM (IC3); sizes from the part numbers: 2 MB, 16 MB, 2 MB | — | documented; sizes inferred |
| H15 | AK4552VT | SP-404 24-bit codec (IC20) | — | documented |
| H16 | BU2090FS ×2, PC-400T | SP-404 LED drivers; MIDI IN opto-coupler | — | documented |

Across devices: the MKII pairs a Cortex-M7 microcontroller running a named commercial RTOS (micro T-Kernel) with a
maker's effects chip. The other recent samplers here use larger processors: the ColdFire of the [EOS Ultra](https://wiki.jamtronix.com/eos-ultra/index.md)
and of the [Octatrack](https://wiki.jamtronix.com/octatrack/index.md), and the ARM926 of the [electribe 2](https://wiki.jamtronix.com/electribe-2/index.md), and none of their folders
names a commercial RTOS (inferred, from those folders).

## Memory map

The MKII map is from the code of 5.52, the SX map from the code of 1.07; both reported by others.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000000`–`0x0001FFFF` | MKII ITCM: vectors, fast code, audio loop | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| A2 | `0x20000000`–`0x2001FFFF` | MKII DTCM: data, audio output banks | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| A3 | `0x20200000`–`0x202BFFFF` | MKII OCRAM | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| A4 | `0x60000000`–`0x6007FFFF` | MKII NOR: the loader, which no update file contains | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| A5 | `0x60080000`–`0x603FEFFF` | MKII NOR: APP1, run in place; 5.52's vector table (file offset `0x6EC`, so `0x600806EC`) points reset to `0x60080001` | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); code (the vector table) |
| A6 | `0x80000000`–`0x83FFFFFF` | MKII SDRAM: main code, heap, samples; the top 64 KB uncached. The tail of APP1 5.52 (strings from about file offset `0x250000`) is referenced there at file offset + `0x7FFDE540` | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)); code (the references) |
| A7 | `0x4018C000` | MKII LPUART3, the link to the BMC | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| A8 | `0x0C080000` up | SX SDRAM: the application, unpacked from flash | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| A9 | `0x20000000`–`0x2007FFFF` | SX NOR: bootloader | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| A10 | `0x20080000` up | SX NOR: the application, compressed as in the update file | reported ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| A11 | `0xFFFF3000` | SX on-chip SD host interface | reported ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md)) |

## Sources

Roland's [SP-404MKII Reference Manual 5.50](https://static.roland.com/manuals/sp-404mk2_reference_v550/en-US/index.html) (specifications, audio diagram),
[SP-404SX Owner's Manual](https://static.roland.com/assets/media/pdf/SP-404SX_egfsipd02_W.pdf) and
[SP-404 Service Notes](https://music-electronics-forum.com/filedata/fetch?id=981354) (parts list, test mode). Details in [sources.md](https://wiki.jamtronix.com/sp-404/sources/index.md).
