# SP-12: hardware

From E-mu's SP-12 service manual, version 1.1, 1985 ([Wayback copy](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)), unless a row says otherwise.

## I/O

All rows: documented (the service manual, version 1.1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mix out | out | 1/4" jack | mono unbalanced | the mix pot sets only this |
| IO2 | Channel outputs 1–8 | out | 1/4" jack | mono unbalanced | 1–2 dynamic filters, 3–4 and 5–6 fixed filters, 7–8 unfiltered (documented: [owner's manual](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)) |
| IO3 | Metronome out | out | 1/4" jack | click, or 24 pulses a quarter note | |
| IO4 | SMPTE / sync / cassette in, out | in; out | 1/4" jack | SMPTE at 2400 or 2000 baud; click sync; cassette data at 2400 baud | at least 250 mV in for SMPTE and cassette; 4 V, 1 ms pulses for click |
| IO5 | Sample in | in | 1/4" jack | mono unbalanced; gain 0, 20 or 40 dB | |
| IO6 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | |
| IO7 | Disk | in, out | 6-pin DIN | Commodore serial bus: service request, ground, attention, clock, data | for a Commodore 1541 drive and its standard cable |
| IO8 | Footswitches, three | in | 1/4" jack | run/stop, step, tap/repeat | |
| IO9 | Mains | in | mains lead | not stated | |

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

Like the Drumulator before it: a Z80, E-mu's discrete "microcontroller", one shared 12-bit DAC, then analogue channels.

```mermaid
flowchart LR
  panel([buttons, sliders, LCD, LEDs]):::ext -.-> cpu["Z80A, 3.3 MHz; CTC, SIO; program EPROMs, battery RAM"]:::dig
  io([MIDI, SMPTE/cassette, Commodore disk]):::ext -.-> cpu
  cpu -.-> uc["microcontroller: registers, adders, microcode PROM"]:::dig
  rom["factory sounds in ROM"]:::dig --> uc
  sram["user sounds: battery-backed static RAM"]:::dig --> uc
  uc --> dac["12-bit DAC, shared by 8 channels"]:::conv --> sh["demultiplexer, sample-and-holds"]:::ana --> flt["filters per channel pair"]:::ana --> mix["mixer"]:::ana --> outs([Mix, channel outs]):::ext
  inp([Sample in]):::ext --> pre["gain, anti-alias filter"]:::ana --> sar["SAR with the 12-bit DAC"]:::conv --> sram
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the microcontroller, stock firmware

A fixed circuit, not a programmed processor: the Z80 loads each channel's start, length, pitch step and level, and the
microcode steps through sound memory (documented). The same scheme as the [SP-1200](https://wiki.jamtronix.com/sp-1200/hardware/index.md#block-diagrams) (documented).

```mermaid
flowchart LR
  subgraph UC["microcontroller (fixed microcode)"]
    direction LR
    reg["register file: 8 channels"]:::dig -.-> add["adders: address steps, pitch by dropping or repeating samples"]:::dig
    add -.-> lv["level register"]:::dig
  end
  cpu["Z80 program in EPROM"]:::dig -.-> reg
  add -.-> mem["sound ROM and RAM"]:::dig
  mem --> dac["12-bit DAC"]:::conv
  class UC box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Replacement sound ROMs exist (reported: [R-Massive](https://zine.r-massive.com/?p=5771)); they change the sounds, not the program.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Playback | eight channels time-share one 12-bit DAC under the microcontroller | digital (discrete), converter | documented |
| K2 | Level | an 8-bit multiplying DAC sets each channel's level from a microcontroller register | converter | documented |
| K3 | Sound memory | ROM for the factory sounds; the 12 bits split between a byte-wide ROM and a half of a shared nibble ROM | digital | documented |
| K4 | Sampling | the 12-bit DAC with a comparator and successive-approximation register, under CPU control | converter | documented |
| K5 | Filters | channels 1 and 2 dynamic, 3 to 6 fixed in two strengths, 7 and 8 none | analogue | documented |
| K6 | Oscillators, LFO, effects | none | — | documented |
| K7 | Dynamics | a piezo sensor reads how hard a play button is hit | analogue | documented; reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80A, 3.3 MHz | documented |
| P2 | Program memory | 24 KB EPROM | documented |
| P3 | RAM | 40 KB battery-backed: 16 KB standard, 24 KB optional | documented |
| P4 | User sample memory | 1.2 s standard, 5 s with the Turbo kit (18 more 8K × 8 static RAMs and a new PAL); 2.5 s at most a sound, the Turbo's memory being in two 2.5 s zones. A 1986 review gives just under 2 s standard, Wikipedia 2.2 s | documented; reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12)) |
| P5 | Sounds | 24 factory sounds (bass, snares, rim, toms, electronic toms, hi-hats, crash, ride, claps, cowbell) and 8 user sounds; 32 locations in four banks | documented |
| P6 | Format | 12-bit linear; 27,500 samples a second by E-mu's owner's manual (1.2 s = 33,000 samples); 26.04 kHz by Wikipedia and Rossum Electro-Music; R-Massive reads the factory ROMs as 27.5 kHz | documented ([E-mu's owner's manual 2.3](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf)); reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12); [Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/); [R-Massive](https://zine.r-massive.com/?p=5771)) |
| P7 | Sequencer | 100 segments, 100 songs, at least 5,000 notes; with the Turbo, over 15,000 | documented |
| P8 | Tempo | 40–240 BPM | documented |
| P9 | Size, weight | 19.5 × 15.4 inches, 5.5 inches high at the back; 19 lb shipping | documented |
| P10 | Price | $2,745 | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A (IC107) | CPU | — | documented |
| H2 | EPROMs; IC114 holds the code the debug EPROM replaces | program | not stated | documented |
| H3 | 74HCT138 | CPU memory decode | — | documented |
| H4 | Z80 CTC | 1.2 ms panel scan, sequencer, SMPTE and sync timing | I/O port | documented |
| H5 | Z80 SIO | channel A MIDI; channel B SMPTE, sync and cassette | I/O port | documented |
| H6 | 8-input ADC | sliders and dynamic buttons | two I/O ports | documented |
| H7 | 6 × 23256 mask ROMs (MS1 IC09, MS2 IC27, MS3 IC10, MS4 IC28, LS12 IC58, LS34 IC59) | factory sounds | not on the CPU's bus | reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| H8 | 8K × 8 CMOS static RAMs | user sounds, battery-backed by a lithium cell | — | documented |
| H9 | 12-bit DAC, 8-bit multiplying DAC | sound, level | — | documented |
| H10 | microcontroller | discrete: register file, adders, microcode PROM | — | documented |

## Memory map

Not given in the service manual's text. The panel, CTC, SIO, ADC and microcontroller are Z80 I/O ports (documented).

## Sources

E-mu's SP-12 service manual 1.1 (1985) and owner's manual 2.3 (1985); [R-Massive](https://zine.r-massive.com/?p=5771) for the sound ROMs. Full list in [sources.md](https://wiki.jamtronix.com/sp-12/sources/index.md).
