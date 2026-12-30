# Casio FZ-10M: hardware

## I/O

All rows: documented (FZ-1 owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Line out 1–8 | out | jack | mono; balancing not stated | 1 kΩ, 0.3 V RMS on the FZ-1; one voice each |
| IO2 | Mix out | out | jack | mono; balancing not stated | 1 kΩ, 2.4 V RMS on the FZ-1 |
| IO3 | Mic in, line in | in | jack | mono | 10 kΩ, 4 mV; 100 kΩ, 100 mV on the FZ-1 |
| IO4 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | on the V50's own serial unit, no separate UART; Thru is fed from In (reported: [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); the boot code sets that unit up (code) |
| IO5 | External port | in, out | 25-pin D | parallel data link, not RS-232 | FZ to FZ, or to a PC with a cable and software |
| IO6 | Foot switch, foot volume | in | jack | switch; pedal | FZ-1; the FZ-10M's are not stated |
| IO7 | Floppy drive | in, out | built in | 3.5-inch 2HD | |
| IO8 | SCSI (FZ-20M only) | in, out | two ports, labelled Hard Disk and External | SCSI | |
| IO9 | Mains | in | not stated | AC | |

Values are from the FZ-1 owner's manual (documented) unless said; the FZ-10M's XLR connections are reported by [soundprogramming.net](https://soundprogramming.net/samplers/casio/casio-fz-10m/) but not confirmed here. The FZ-20M's SCSI ports are from [Sound On Sound, August 1989](https://www.muzines.co.uk/articles/casio-fz20m-sampler/5621) (reported).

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

Sample playback is digital up to two DACs; the eight outputs are separated by sample-and-hold, then each passes an analogue filter and amplifier chip (MB87186).

```mermaid
flowchart LR
  in([mic, line in]):::ext --> adc["ADC"]:::conv --> ram["wave RAM, 2 MB"]:::dig
  ram --> gaa["GAA: sample addressing"]:::dig --> gax["GAX: split to two DACs"]:::dig --> dac["2 DACs, 16-bit"]:::conv --> sh["sample-and-hold × 8"]:::ana --> dcf["MB87186 DCF/DCA × 4"]:::ana
  dcf --> outs([8 line outs, mix]):::ext
  cpu["V50, 16 MHz"]:::dig -.-> gaa & dcf
  gab["GAB: PCM timing"]:::dig -.-> sh
  midi([MIDI, port, panel, floppy]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

From the FZ-1 service manual (documented) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp) (reported); the converter count and the sample-and-hold split are from the service manual's description of the FZ-1.

### Logical: inside the V50, stock firmware

```mermaid
flowchart LR
  subgraph CPU["V50 program, ROM version B"]
    direction LR
    v["voices: start, loop, pitch"]:::dig
    e["DCA and DCF envelopes, LFO"]:::dig
    m["MIDI, port, disk dumps"]:::dig
    m -.-> v
  end
  k([keys or MIDI]):::ext -.-> v
  v -.-> g["gate arrays"]:::dig
  e -.-> f["filter chips"]:::ana
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The split of jobs is inferred from the voice parameters the owner's manual lists (DCA and DCF envelopes, LFO); the program was read only as far as boot, the MIDI serial unit and the SysEx receiver (code).

### Logical: modified firmware

None known. Loadable program files (Casio's optional software) run alongside the ROM program; see [boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md#firmware-images).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit at 36, 18 or 9 kHz | converter | documented |
| K2 | Wave synthesis | waves drawn or built on the unit, written to wave RAM | digital | documented |
| K3 | Sample addressing | GAA gate array (µPD65081G) | digital | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| K4 | Filter and amplifier | MB87186, two channels a chip, four chips | analogue (digitally set) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| K5 | Envelopes, LFO | DCA and DCF envelopes, LFO to pitch, amplitude, filter | digital (inferred) | documented |
| K6 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V50 (µPD70216), 16 MHz | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| P2 | Program ROM | two 32 KB EPROMs, 64 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| P3 | Sample RAM | FZ-10M and FZ-20M 2 MB, fixed; FZ-1 1 MB, 2 MB with the MB-10 board | reported ([Micro Music, February 1990](https://www.muzines.co.uk/articles/fz-update/5346), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| P4 | Voices | 8 | documented |
| P5 | Sample time at 2 MB | 29.1 s at 36 kHz, 58.2 s at 18 kHz, 116.5 s at 9 kHz | documented |
| P6 | Memory structure | 64 voices, 8 banks of 64 areas | documented |
| P7 | Display | 96 × 64 dot LCD, backlit (FZ-1) | documented |
| P8 | Memory ceiling | the hardware and program address up to 4 MB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [Rainer Buchty](http://www.buchty.net/casio/fz1-simm.html)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V50 µPD70216 | CPU, with timer, UART, interrupt and DMA units inside | internal units at I/O C0h–F0h; their control registers at FFF0h–FFFFh | documented; reported ([Rainer Buchty](http://www.buchty.net/casio/)); code: the boot code writes FFF0h–FFFFh, and the serial (MIDI) data and status are read in the C0h–E2h range |
| H2 | GAA µPD65081G-012 | wave RAM address generator | I/O 00h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [Rainer Buchty](http://www.buchty.net/casio/)) |
| H3 | GAB µPD65042G-052 | PCM interrupt and sample-and-hold timing | I/O 08h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H4 | GAS µPD65012G-074 | bus arbiter, DRAM refresh | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H5 | GAX MB653121 | sample RAM output to two DACs | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H6 | µPD72065 (765-compatible) | floppy controller | I/O 10h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H7 | 2 × 8255 | parallel I/O: external port, LEDs | I/O 18h, 20h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H8 | MB87186 × 4 | filter and amplifier | I/O 80h–9Fh (write only); A0h–BFh is RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H9 | GAL µPD65012G-046, HD44350 + 2 × HD44251 | LCD interface and controllers | I/O 70h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H10 | MB89352 | SCSI controller (FZ-20M) | I/O 30h | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| H11 | µPD8049 and MSM6200 | key scanning and velocity (FZ-1 keyboard only) | — | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x0FFFF` | work RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| A2 | `0x10000`–`0x1FFFF` | 64 KB window on wave RAM, banked | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| A3 | `0x80000`–`0xFFFFF` | program ROM (64 KB, mirrored); the program runs as one segment from the top copy, `F000:0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); the top copy code |
| A4 | `0x06000` up | where a program file from disk is loaded | documented (programmer's reference) |
| A5 | I/O `0x28`, `0x48`–`0x58` | unused, free for added hardware | reported ([Rainer Buchty](http://www.buchty.net/casio/)) |

Found by MAME's authors and Rainer Buchty from the schematics and code; only the ROM's place and the boot jump were checked against the FZ-10M image here (code).

## Sources

The FZ-1 service manual ([Rainer Buchty's copy](http://www.buchty.net/casio/)) and the FZ-20M service manual ([Florian Anwander's page](http://www.florian-anwander.de/casio_fz20m/)); [MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp); our read of the FZ-10M's ROM version B. Details in [sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md).
