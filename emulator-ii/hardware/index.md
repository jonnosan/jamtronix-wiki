# Emulator II: hardware

From E-mu's 1985 [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) (its theory of operation, specifications, schematics and parts list; the same schematics are
also a [separate item](https://archive.org/details/e-mu_Emulator_II_Schematics)) unless marked. I/O addresses are from the
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) driver, a skeleton that runs no sound, where the
manual does not give them.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Channel outputs 1–8 | out | 1/4" jacks | analogue audio, mono, always at full level | one per channel; E-mu numbers them 0–7 inside (documented: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO2 | Mix output | out | 1/4" jack | analogue audio | the Mix Out pot sits in the summing amplifier's feedback loop and does not touch the channel outputs (documented: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO3 | Sample input | in | jack | analogue audio, mono; gain stepped 0, 20 or 40 dB plus a level control | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| IO4 | MIDI | in, out | 5-pin DIN | MIDI; a 6N138 opto-isolator on the input | no THRU (documented: [owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13); parts list of the [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO5 | SMPTE | in, out | jacks | time code, encoded and decoded through the Z80 SIO | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO6 | Computer port | in, out | DB-25 | RS-232 (1488 driver, 1489 receiver) in the 1985 manual, used with the debug ROM; E-mu's specification sheet in the same manual calls the computer interface RS-422, and later units are RS-422 | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (later units: [gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| IO7 | Click in | in | not stated | pulses, 24, 48 or 96 to the quarter note | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| IO8 | Pedal ("D/A input"), footswitches 1 and 2 | in | jacks | the pedal's pot read by the scanner's ADC; each footswitch through an inverting transistor | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO12 | Metronome | out | jack | click; on the scanner test disk it beeps for any button without an LED | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| IO9 | Floppy drives, one or two | in, out | built in | 5.25-inch, double-sided double-density | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| IO10 | Hard disk (EII+HD) | in, out | built in, in place of the second floppy | 20 MB; a review mentions 60 MB on later machines | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| IO11 | Mains | in | IEC, with a voltage selector | 115 or 230 V, 150 W at most; the supply and switch moved next to the drives from about serial 400 | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (export supplies failure-prone: [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |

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

Two Z80A computers and a discrete "microcontroller" on the digital board; on the output board each of the eight
channels has a latch, a companding converter, a filter and amplifier, and a switched-capacitor filter. Channel 0 doubles
as the sampling converter.

```mermaid
flowchart LR
  keys([keys, panel, wheels, sliders, pedal]):::ext -.-> scan["scanner Z80A (IC66), 2764, 6116, CTC, PIO, ADC0809"]:::dig
  scan -.->|"PIO port A"| cpu["main Z80A (IC21), 2764 (IC42), 6116, CTC, PIO"]:::dig
  disk([floppy drives]):::ext -.-> sio["Z80 SIO (IC128)"]:::dig -.-> cpu
  smpte([SMPTE]):::ext -.-> sio
  midi([MIDI, RS-232]):::ext -.-> usart["SCN2651 (IC107), 6N138, 1488/1489"]:::dig -.-> cpu
  cpu -.-> seg["74LS670 segment registers"]:::dig -.-> ram["512 KB DRAM, 4164s: digital board + piggyback"]:::dig
  cpu -.-> uc["microcontroller: PROMs, register file, ALU, pipeline"]:::dig
  uc -.-> ram
  ram --> latch["8 × 74HCT374 channel latch"]:::dig --> dac["8 × 6072 companding DAC"]:::conv --> vcf["8 × SSM2045 filter, VCA"]:::ana --> scf["switched-capacitor filter"]:::ana --> out([8 outputs, mix]):::ext
  cpu -.-> cv["CV DAC, 3 sample-and-holds per channel"]:::conv -.-> vcf
  pit["three 8254-2 timers"]:::dig -.-> latch
  i([sample in]):::ext --> pre["gain stages, anti-alias filter"]:::ana --> sar["channel 0 DAC used as SAR ADC"]:::conv -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Parts, board positions and roles are documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); that the 8254 timers pace each channel's sample clock is
inferred from the output board's "Timers" sheet and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)'s channel names.

### Logical: inside the Z80, stock firmware

The split of work is E-mu's ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)). The board ROMs were read ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#e-mus-debug-rom)), but the main program that does most of this work, MIDI included, loads from disk and was not read.

```mermaid
flowchart LR
  s["scanner ROM: keys every 500 µs, velocity, sliders, LEDs, LCD"]:::dig -.-> m["main program, loaded from disk: disks, MIDI, SMPTE, sequencer"]:::dig
  m -.-> v["envelopes, LFO, tracking: CVs every channel"]:::dig
  m -.-> u["microcontroller: start, end, loop points"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sample format | 8 bits, companded; the converter is a 6072, a companding DAC, which gives the apparent 14-bit range. Wikipedia names it DPCM with mu-255 companding | digital, converter | documented (part: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| K2 | Scanner | a complete Z80A computer: CTC channel 0 interrupts every 500 µs to scan the keys, 1 times the sequencer and SMPTE, 2 general timing, 3 the ADC; PIO port B drives the key and button matrix (through 74LS42 decoders, read by a 74C244) and selects the sample input gain; port A talks to the main CPU; LEDs on 74LS174 and 74LS273 latches; the LCD on its bus | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K3 | Keyboard | two contacts per key; the scanner times the gap between them for velocity (0–F on the test disk) | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K4 | Main CPU | disks, I/O, envelopes and keyboard tracking for filter and amplifier, LFOs, sampling, and commands to the microcontroller; CTC channel 0 times the floppies, 1 gives the USART's interrupt vector, 3 a 10 ms housekeeping tick, 2 unused. MIDI, SMPTE and RS-232 all reach this CPU | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K5 | Sound memory | sixteen 32 KB segments (512 KB): four banks of eight 64K × 1 DRAMs on the digital board and four on the piggyback board. Segment 0 is the main CPU's own working memory | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K6 | Microcontroller | E-mu's custom state machine built from logic (sheets for its PROMs, registers, ALU, pipeline and CPU interface), clocked at 10 MHz: the CPU gives it each sound's start, end and loop points and starts it; it then fetches DRAM data for each channel on request. E-mu advises factory service if it fails | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual); [schematics](https://archive.org/details/e-mu_Emulator_II_Schematics)) |
| K7 | Voices | eight; velocity and positional crossfades use two voices for one note | digital | reported ([Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| K8 | Filter and amplifier | one SSM2045 per channel: four-pole low-pass with resonance, and the amplifier. A single DAC is multiplexed to three sample-and-holds per channel: cutoff, Q and gain | analogue | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K9 | Envelopes, LFO | two ADSRs and one LFO per channel, made by the main CPU | digital | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K10 | Sampling | channel 0's DAC is used as a successive-approximation ADC and read back by the CPU, after an anti-aliasing filter and programmable gain; a trimmer (RT1) nulls the offset that would click | converter | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| K11 | Effects | none | — | documented (by absence, [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80A at 4 MHz (20 MHz crystal ÷ 5), with a second Z80A for the panel | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (crystal: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| P2 | Program memory | each CPU has an 8 KB 2764 EPROM and a 2 KB 6116 RAM; the ROMs only scan the panel and read a disk, and the operating system loads from disk into DRAM segment 0 | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| P3 | Sample memory | 512 KB; 1 MB on the EII+ | documented (512 KB: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (EII+: [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| P4 | Sound engine | sample playback, eight channels, no sound chip | documented |
| P5 | Sample rate | 27,777 Hz; the manual prints 27,500 Hz; a pre-release review gave 30 kHz | reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md); [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| P6 | Sample time | 17 seconds | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual), specifications) |
| P7 | Keyboard | 61 keys, C to C, velocity with programmable sensitivity; up to 60 splits | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (aftertouch: [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii)) |
| P8 | Display | LCD with an electroluminescent backlight, fed about 400 V AC | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| P9 | Sequencer | eight tracks; clocked by MIDI, a click or SMPTE | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual); [owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| P10 | Audio | playback range 20 Hz–20 kHz, dynamic range 96 dB (E-mu's figures) | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| P11 | Disks | 5.25" double-sided double-density half-height drives, about 500 KB a disk; one drive standard, a second optional; the two drives are jumpered differently and only drive 1 carries the terminator | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| P12 | Built | about 3,000 in three years | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| P13 | Price | $7,995; the EII+ $9,995; in the UK £7,250 with one drive and £7,500 with two, before VAT | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| P14 | Trimmers | only three: the two wheels (RT6, RT7) and the sample offset (RT1); filters are not trimmed | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |

## Chips

Board positions and parts from the [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)'s text and parts list; I/O addresses from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp).

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A (IC21) | main CPU | — | documented |
| H2 | Z80A (IC66) | scanner: keys, buttons, sliders, wheels, pedal, LEDs, LCD | — | documented |
| H3 | 2764 EPROM (IC42), 6116 RAM (IC59) | main CPU's boot ROM and static RAM; the socket also takes E-mu's debug ROM IP341 | page space `0x00000`, `0x02000` | documented; reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H4 | 2764 EPROM (IC28), 6116 RAM (IC29) | scanner ROM and RAM; the ROM (2.1 and 3.1) also holds a dormant debug monitor ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#e-mus-debug-rom)) | scanner `0x0000`, `0x8000` | documented; reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (the monitor) |
| H5 | Z80 CTC (IC60), Z80 PIO (IC24) | main CPU's timers; the PIO runs the floppy drives and the link to the scanner | I/O `0x28`, `0x30` | documented; reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H6 | Z80 CTC (IC45), Z80 PIO (IC46), ADC0809 (IC27) | the scanner's timers, matrix and link, and eight-input converter for sliders, wheels and pedal | scanner I/O `0x60`, `0x50`, `0x34` | documented; reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H7 | Z80 DMA | moves disk and sample data, with its own segment registers | I/O `0x20` | documented (part); reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H8 | Z80 SIO (IC128) | floppy data, SMPTE encoding and decoding | I/O `0x38` | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H9 | SCN2651 USART (IC107) | serial: MIDI and RS-232; its interrupt vector comes from CTC channel 1. The manual's text also credits it with fast disk transfers and block moves, which reads like the DMA's job. The debug ROM drives it as its terminal (transmit `OUT 0x04`, receive `IN 0x00`, status `IN 0x01`), and the stock boot ROMs initialise it | I/O `0x00`–`0x07` | documented; inferred (the DMA remark); reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (the ROMs' use) |
| H10 | 74LS670 (IC64) | four 4-bit segment registers: DMA low, DMA high, CPU low, CPU high. CPU low must stay 0 | I/O `0x68`–`0x6B` | documented |
| H11 | Three 8254-2 (IC1, IC2, IC3), 10 MHz | output board timers, named for channels 0–2, 3–5 and 6–7 | I/O `0x08`, `0x10`, `0x18` | documented (parts); reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); inferred (the channels' sample clocks) |
| H12 | 74S472 PROMs (IC135, IC137 in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)), 2149 static RAMs | the microcontroller's program and register file; MAME has no dump of the PROMs, owners' dumps of both are public ([R7, R8](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)), not read here | — | documented (parts, sheet names); reported (positions: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); inferred (which does what) |
| H13 | 4164 DRAMs | sound memory, 32 on the digital board and 32 on the piggyback board | segments | documented |
| H14 | 6072, one per channel | companding DAC | — | documented |
| H15 | SSM2045, one per channel | four-pole filter and VCA | — | documented |
| H16 | S3528 | switched-capacitor filters: one per channel output, one at the sample input; LF356 op-amps, DG202 and 13202 analogue switches for the sample-and-holds | — | documented |
| H17 | MC3404 (IC96) | output summing amplifier, with the Mix Out pot in its feedback | — | documented |
| H18 | 6N138, 1488, 1489 | MIDI input isolator; RS-232 driver and receiver | — | documented |

All "documented" rows: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual).

## Memory map

From the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) driver, with E-mu's description of the segment scheme ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0xFFFF` (main CPU) | two 32 KB windows into a 512 KB space of sixteen segments; the low window must stay on segment 0, the program's own; the debug ROM's notes keep users above `0x8000` | documented (service manual); reported (reset behaviour: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A2 | page space `0x00000`–`0x01FFF` | boot ROM, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A3 | page space `0x02000`–`0x027FF` | RAM, 2 KB; the rest of the page space is not mapped by MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A4 | I/O `0x68`–`0x6B` | four segment registers, 4 bits each, in this order: DMA low, DMA high, CPU low, CPU high | documented (service manual) |
| A5 | scanner `0x0000`–`0x1FFF` | scanner ROM, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A6 | scanner `0x8000`–`0x87FF` | scanner RAM, 2 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A7 | scanner I/O `0x38` | key matrix read, row chosen through the PIO | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |

## Sources

E-mu's [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual), [MAME's emu2 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp), reviews and the owner's manual; details in [sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md).
