# Yamaha DX7: hardware

Chips, RAM and ROM map from the [DX7/DX9 service manual](https://archive.org/details/yamaha_dx7_9_service_manual)
(documented); peripheral addresses from [MAME's preliminary DX7 driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp),
which boots no sound, and [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)
(reported); connectors from the owner's manual and the service manual's specifications (documented).

## I/O

All rows: documented (owner's manual, service manual specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 1/4" jack, rear | mono unbalanced | mono inferred: one output jack; the service manual's adjustment sets −10 dBm |
| IO2 | PHONES | out | 1/4" jack, front left under the wheels | stereo jack, mono signal inferred | follows VOLUME |
| IO3 | BREATH CONTROLLER | in | jack, front left | BC1 breath controller | |
| IO4 | FOOT SWITCH: SUSTAIN, PORTAMENTO | in | two 1/4" jacks, rear | FC-4 or FC-5 switches | |
| IO5 | FOOT CONTROLLER: MODULATION, VOLUME | in | two 1/4" jacks, rear | FC-3A pedals | |
| IO6 | MIDI IN, OUT, THRU | in; out | 5-pin DIN, rear | MIDI; IN through an opto-coupler to the main CPU's P23, OUT from P24 | the wiring documented (service manual) |
| IO7 | Voice cartridge | in, out | slot on the top panel | ROM cartridges (64 voices, A and B halves by a switch on the cartridge) or a RAM cartridge (32 voices) | |
| IO8 | POWER | in | mains cable, switch at the rear right | AC, 40 W (UL, CSA, general), 30 W (Japan) | |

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

All digital up to the DAC; the output stage, volume and filters are analogue (documented: service manual).

```mermaid
flowchart LR
  kb([keyboard, panel keys, wheels, pedals]):::ext -.-> sub["sub-CPU HD6805S1, mask ROM"]:::dig
  sub -.-> adc["M58990 A/D"]:::conv
  sub -.-> cpu["main CPU HD63B03RP, ROM 16 KB, RAM 6 KB"]:::dig
  midi([MIDI IN, OUT]):::ext -.-> cpu
  cart([cartridge]):::ext -.-> cpu
  cpu -.-> lcd["8255, LCD, LEDs"]:::dig
  cpu -.-> egs["EGS YM21290"]:::dig
  egs -.-> ops["OPS YM21280"]:::dig
  ops --> dac["DAC"]:::conv
  dac --> out["volume, filters, output amplifier"]:::ana
  out --> jack([OUTPUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the main CPU HD63B03RP, stock firmware

From [ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)'s account of V1.8 (reported):
the timer interrupt runs the software LFO, pitch envelope and modulation; voices are assigned and loaded into the EGS
and OPS.

```mermaid
flowchart LR
  ev["key and panel events from the sub-CPU"]:::dig -.-> main["main loop: UI, voice add and remove"]:::dig
  midi["MIDI interrupt: buffer, parser"]:::dig -.-> main
  main -.-> tmr["timer interrupt: LFO, pitch EG, modulation"]:::dig
  tmr -.-> egs["EGS: operator pitch, EG rates and levels, amp mod"]:::dig
  main -.-> egs
  main -.-> ops["OPS: algorithm, feedback, mode"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the EGS and OPS

The EGS takes 8-bit data from the CPU and makes envelope and frequency data for the OPS; the OPS makes six operators
from a sine table and combines them in 32 algorithms with feedback, and sends samples to the DAC (documented: service
manual). [Ken Shirriff's die analysis](https://www.righto.com/2021/11/reverse-engineering-yamaha-dx7.html) maps the
OPS in detail (reported).

```mermaid
flowchart LR
  cpu["CPU writes"]:::dig -.-> egs["EGS: envelopes, pitch per voice and operator"]:::dig
  egs -.-> ops["OPS: 6 operators x 16 voices, algorithm, feedback"]:::dig
  ops --> dac["DAC, volume"]:::conv
  dac --> amp["filters, output"]:::ana
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The Special Edition ROM and E! change what the main CPU does, not the sound chips (documented:
[Special Edition guide](https://homepages.abdn.ac.uk/d.j.benson/pages/dx7/manuals/se_rom.pdf); reported:
[E! review](https://www.muzines.co.uk/articles/grey-matter-response-e/2082)).

```mermaid
flowchart LR
  rom["Special Edition ROM or E! board in the ROM sockets"]:::dig -.-> cpu["main CPU"]:::dig
  cpu -.-> egs["EGS"]:::dig
  egs -.-> ops["OPS"]:::dig
  ops --> dac["DAC"]:::conv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Operators | six a voice, sine table, frequency ratio or fixed, 16 voices | digital (YM21280 OPS) | documented |
| K2 | Algorithms, feedback | 32 algorithms, feedback 0–7 on one operator | digital (OPS) | documented |
| K3 | Envelopes | a four-rate, four-level EG for each operator | digital (YM21290 EGS) | documented |
| K4 | Pitch EG, LFO | made by the main CPU's program and written to the EGS | digital (main CPU) | reported ([ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| K5 | DAC, volume | a DAC whose analogue volume is set by a 3-bit value from the CPU | converter | reported ([ajxs, technical analysis](https://ajxs.me/blog/Yamaha_DX7_Technical_Analysis.html)) |
| K6 | Filter | none in the voice; only the output filters | analogue | documented |
| K7 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | main HD63B03RP, 4.713 MHz at EXTAL, divided by four inside; sub HD6805S1P-A33, 4 MHz | documented (service manual: the parts); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp): the clocks) |
| P2 | Program memory | 16 KB at `C000`–`FFFF` (two 8 KB 2764s in early units); 2 KB inside the sub-CPU | documented; the sub-CPU size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| P3 | RAM | three 2 KB CMOS RAMs (M5M511BP-15 as the service manual prints it), battery-backed: 4 KB voice memory, 2 KB working area | documented (service manual) |
| P4 | Sound engine | six-operator FM, 32 algorithms, 16 voices | documented |
| P5 | Display | LCD, 2 lines of 16 characters (HD44780-type controller), and a two-digit LED voice number | documented; the controller reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| P6 | Keyboard | 61 keys, velocity and aftertouch | documented |
| P7 | Battery | backs the voice memory; working range 2.2–3 V; replaced by a dealer | documented |
| P8 | Size, weight | 101.8 × 10.2 × 32.9 cm, 14.2 kg | documented (service manual) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63B03RP | main CPU, expanded multiplexed mode | — | documented |
| H2 | HD6805S1P-A33 (IC13) | sub-CPU: keyboard on/off and velocity, panel switches, analogue inputs; hands two bytes per event to the main CPU through an interrupt | — | documented (service manual); the part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| H3 | ROM IC14 (and IC15 in early units) | main program | `C000`–`FFFF` | documented |
| H4 | 2 KB RAM IC19, IC20 | voice memory | `1000`–`17FF`, `1800`–`1FFF` | documented |
| H5 | 2 KB RAM IC21 | working area | `2000`–`27FF` | documented |
| H6 | 8255 (IC12) | LCD data and control, sustain and portamento pedals, LCD busy | `2800`–`2803` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp), [ajxs](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| H7 | YM21280 OPS | operators | `2804`–`2805` (mode; algorithm and feedback) | documented (role); reported (address) |
| H8 | DAC volume | output level | `280A`–`280B` | reported |
| H9 | ACEPT latch (IC5) | acknowledges the sub-CPU | `280C`–`280D` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| H10 | LED drivers | two-digit voice number | `280E`–`280F` | reported |
| H11 | YM21290 EGS | envelopes, operator pitch | `3000`–`37FF` (write only) | documented (role); reported (address) |
| H12 | M58990P-1 | A/D converter for wheels, slider, pedals, breath, aftertouch, battery | on the sub-CPU's bus | documented (service manual); the part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)) |
| H13 | 40H240 line driver | puts the sub-CPU's data on the main CPU's port 1 | — | documented (service manual) |
| H14 | cartridge interface | voice cartridge | `4000`–`4FFF` | reported ([ajxs](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |

## Memory map

Main CPU. The RAM and ROM ranges are the service manual's; the peripheral decoding is MAME's (two 74LS138s) and ajxs's
(reported).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`001F` | HD6303R internal registers | documented |
| A2 | `0080`–`00FF` | internal RAM | documented |
| A3 | `1000`–`1FFF` | voice memory, 32 voices (IC19, IC20) | documented |
| A4 | `2000`–`27FF` | working area (IC21) | documented |
| A5 | `2800`–`280F` | 8255, OPS, DAC, ACEPT, LEDs (H6–H10) | reported |
| A6 | `3000`–`37FF` | EGS buffers: voice pitch `3000`, operator pitch `3020`, detune `3030`, EG rates `3040`, EG levels `3060`, operator levels `3080`, keyboard scaling `30E0`, amp mod `30F0` | reported ([ajxs](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| A7 | `4000`–`4FFF` | cartridge | reported ([ajxs](https://github.com/ajxs/yamaha_dx7_rom_disassembly)) |
| A8 | `C000`–`FFFF` | program ROM; in the two-ROM set `C000`–`DFFF` IC14, `E000`–`FFFF` IC15 with the test program at `F000`–`FFFF` | documented |

Sub-CPU: its 2 KB ROM is inside the chip at `0000`–`07FF` of its own space (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp)).

## Sources

The [service manual](https://archive.org/details/yamaha_dx7_9_service_manual) for chips and the RAM and ROM map;
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymdx7.cpp) and
[ajxs/yamaha_dx7_rom_disassembly](https://github.com/ajxs/yamaha_dx7_rom_disassembly) for peripheral addresses. Full
list in [sources.md](https://wiki.jamtronix.com/dx7/sources/index.md).
