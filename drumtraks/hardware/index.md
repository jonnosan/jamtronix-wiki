# Drumtraks: hardware

From Sequential's Model 400 Drumtraks preliminary service data TN400-0, December 1983
([polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-service-manual.pdf)), and the specifications in the operation manual
([polynominal.com](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)), unless a row says otherwise. Both scans were read by OCR. Rows tagged code come from one read of the OS
EPROM, whose version is unverified ([R1](https://wiki.jamtronix.com/drumtraks/sources/index.md#R1)).

## I/O

All rows: documented (the service data and the operation manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio out | out | 1/4" TRS jack | mono, on both tip and ring so stereo headphones work; 1 kΩ, DC-coupled | the mix, after MASTER VOLUME |
| IO2 | Channel outputs CH1–CH6 | out | 1/4" jack | mono unbalanced, 1 kΩ, AC-coupled (10 µF) | one per channel, shared by its instruments |
| IO3 | MET | out | 1/4" jack | metronome pulse, DC-coupled, while playing | |
| IO4 | CASSETTE out | out | 1/4" jack | cassette data or clock, AC-coupled, 5 V p-p | |
| IO5 | CLOCK out | out | 1/4" jack | 24 (square) or 48 (pulse) a quarter note, DC-coupled, 5 V p-p | |
| IO6 | CASS/CLK in | in | 1/4" jack | cassette data or clock, 24/48/96 a quarter note; rising edge, 1.5 V | |
| IO7 | RUN/STOP, NEXT/REPEAT footswitches | in | 1/4" jack | normally open, closing tip to sleeve | |
| IO8 | MIDI In, Out | in; out | 5-pin DIN | MIDI; In is not grounded to the chassis, Out is | |
| IO9 | Mains | in | cable | 110–125 V or 220–240 V AC | slow-blow fuse 1/2 A or 1/4 A |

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

Each channel has its own clock, counter, ROM and converter; the Z80 sets their volumes and tunings through one shared control-voltage converter.

```mermaid
flowchart LR
  panel([keys, knobs, footswitches]):::ext -.-> cpu["Z80A, 4 MHz; 2764 EPROM; 8 KB battery RAM"]:::dig
  midi([MIDI, clock, tape]):::ext -.-> cpu
  cpu -.-> cvdac["8-bit CV converter, sample-and-holds"]:::conv
  cvdac -.-> vco["channel clock (VCO): tuning"]:::ana
  cpu -.-> trig["trigger latches"]:::dig
  trig -.-> ctr["12-bit counter, sound ROMs"]:::dig
  vco -.-> ctr
  ctr --> dac["8-bit converter per channel; volume CV as reference"]:::conv
  cvdac -.-> dac
  dac --> vcf["channels 1, 3: filter with its own envelope"]:::ana --> mix["summing amplifier, master volume"]:::ana --> out([audio out, CH1-6]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Channels 2, 4, 5 and 6 go to the mixer without a filter.

### Logical: inside the Z80, stock firmware

The program makes no sound except the metronome; it schedules hits and refreshes the control voltages between interrupts.

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    seq["patterns and songs, 96 steps a whole note (24 a quarter)"]:::dig -.-> hit["trigger, instrument select, volume and pitch CVs"]:::dig
    midi["MIDI handler on NMI"]:::dig -.-> seq
    bg["background: CV refresh, LEDs, knob reading, keys"]:::dig
  end
  tim(["8253 tempo counter or external clock"]):::ext -.-> seq
  hit -.-> ch["six channels"]:::conv
  class CPU box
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
| K1 | Channel 1, bass | ROM, counter, converter, then a low-pass filter whose range follows the tuning CV and an envelope started by a counter bit early in the sound | digital, converter, analogue | documented |
| K2 | Channel 2, snare and rim | both short sounds in one ROM, chosen by its top address bit; the simplest channel | digital, converter | documented |
| K3 | Channel 3, toms 1 and 2 | like channel 1 | digital, converter, analogue | documented |
| K4 | Channel 4, crash and ride | the longest sounds: four ROMs, read in turn by a shift register clocked when the counter wraps | digital, converter | documented |
| K5 | Channel 5, closed and open hi-hat | ROM, counter, converter | digital, converter | documented |
| K6 | Channel 6, claps, tambourine, cowbell, cabasa | two ROMs; one select line picks the sound within both, another picks the ROM | digital, converter | documented |
| K7 | Tuning | each channel's clock is a voltage-controlled oscillator; a lower CV gives a higher pitch; 16 steps per instrument | analogue | documented |
| K8 | Volume | each channel's 8-bit converter is multiplied by its volume CV; final volume 0–255 from knob, accent, song changes and MIDI velocity | converter | documented |
| K9 | Who cuts whom | one instrument per channel at a time | digital | documented |
| K10 | Knob reading | the two per-instrument knobs share a VCO; the 8253's third counter counts 2 MHz pulses during its period | analogue, digital | documented |
| K11 | Metronome | a one-shot; accented by bypassing a 10 kΩ resistor on the first beat | analogue | documented |
| K12 | LFO, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80A, 4 MHz, from an 8 MHz crystal | documented |
| P2 | Program memory | one 2764 EPROM (8 KB), U206 | documented |
| P3 | RAM | four 2 KB battery-backed RAMs, selected only while power is on; lithium cell of 2.9 V, ten-year life | documented |
| P4 | Sound engine | six channels of sample ROM, counter and 8-bit converter; no sound chip | documented |
| P5 | Sounds | 13: bass, snare, rim, tom 1, tom 2, crash, ride, closed and open hi-hat, claps, tambourine, cowbell, cabasa; 8-bit samples | documented; 8-bit reported ([Wikipedia](https://en.wikipedia.org/wiki/Drumtraks)) |
| P6 | Memory | 3,289 notes; patterns 00–98 of up to 100 measures; songs 00–98 of up to 100 steps; 99 is always empty | documented |
| P7 | Tempo | 40–250 beats a minute; 100 at power-up | documented |
| P8 | Display | four eight-segment LED digits | documented |
| P9 | Size | 543 × 254 × 102 mm | documented |
| P10 | Built | about 8,000 | reported ([Wikipedia](https://en.wikipedia.org/wiki/Drumtraks)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A | CPU | — | documented |
| H2 | 2764 (U206) | program | `0x0000`–`0x1FFF` | documented; the range inferred from four 2 KB decoder outputs, and code (the image runs from `0x0000`) |
| H3 | four 2 KB RAMs | battery-backed program memory | `0x2000`–`0x3FFF` | code (the stack at `0x21FC`; the dump sends `0x2200`–`0x3FFF`) |
| H4 | UART (U202), a 6800-family part | MIDI, 500 kHz clock divided by 16; a received byte raises NMI | top of memory, decoded from A0 and A13–A15 | documented; the part number not given (an MC6850-type inferred) |
| H5 | 8253 (U211) | tempo base (4.8 kHz), tempo divider, knob converter | I/O port | documented |
| H6 | U215, U214 | memory and I/O decoders | — | documented |
| H7 | U226 | 8-bit converter for volume and tuning CVs | I/O | documented |
| H8 | U228, U232 | sample-and-hold demultiplexers: six volume CVs, the tuning CVs | — | documented |
| H9 | U217, U219 | trigger latches A and B | I/O | documented |
| H10 | U216 | miscellaneous output: external clock, knob select, NMI clear, clock out, metronome | I/O | documented |
| H11 | U224 | miscellaneous input: cassette and footswitches | I/O | documented |
| H12 | U204 | power detect: about 1 s reset at power-on, RAM blocked when off | — | documented |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | program EPROM | documented (decoder); code (reset at `0x0000`, 91 functions, about 79 % of the image disassembled as code) |
| A2 | `0x2000`–`0x21FF` | not in the dump; working variables: the MIDI receive ring at `0x2080`, the transmit ring at `0x20C0`, the stack below `0x21FC`, the basic channel at `0x21FD` | code |
| A3 | `0x2200`–`0x2391` | song and pattern pointer tables (dump offsets `0x000`–`0x191`) | documented (offsets); code (the dump starts at `0x2200`) |
| A4 | `0x2392`–`0x3FFF` | songs from the bottom, patterns from the top, free space between | documented |
| A5 | top of memory | the UART: control written at `0xC000` and transmit at `0xC001`; status read at `0xE000` and receive at `0xE001` | documented; the addresses code |
| A6 | `0x1D00`–`0x1FFF` | tables: the MIDI note-to-drum table near `0x1F00`, and data the read takes for envelope or level tables | code; the latter's use inferred |

The dump's first song pointer is fixed at `0x2392` and songs and patterns fill `0x2392`–`0x3FFF` (documented); the
program sends and receives the dump as RAM `0x2200`–`0x3FFF`, 7,680 bytes (code).

## Interrupts

| ID | Source | Entry | What it does | Tag |
|---|---|---|---|---|
| N1 | `INT`, clocked by the tempo counter | `0x0038` (`RST 38`; the reset routine sets interrupt mode 1) | the tempo tick; the read finds a large handler that also drives port `0xF4` | documented (source); code (entry, mode) |
| N2 | `NMI`, from the UART when a byte arrives | `0x0066` | MIDI receive | documented; the handler not described by the read |
| N3 | — | — | received bytes go through a ring at `0x2080`; a routine at `0x0D87` takes them out and skips real-time bytes (`F8` and up); sent bytes queue in a ring at `0x20C0` | code |

## I/O ports

From the code: the ports the program writes and what it writes. Which latch of the service data each one is has not been
matched.

| ID | Port | Use | Tag |
|---|---|---|---|
| Q1 | `0xF4` | the busiest port; taken for the panel, LED and key multiplex | code (busiest); role inferred |
| Q2 | `0xF8` | written `0x18` and `0x38`. The read takes it for MIDI UART control, but the service data maps the UART into memory ([H4](#H4)), so its role is open | code (values); role not known |
| Q3 | `0xFC`–`0xFE` | the 8253's three counters | code; the 8253 is I/O mapped (documented, [H5](#H5)) |
| Q4 | `0xFF` | written `0x54` at reset, which is an 8253 mode word (counter 1, low byte only, mode 2) | code (value); meaning inferred |
| Q5 | `0xE4` | written `0x0F` as the first thing at reset | code |
| Q6 | `0x20`, `0x40`, `0xE0`, `0xE8`, `0xEC`, `0xF0` | output latches | code; which is which not known |

## Sources

Sequential's service data TN400-0 (theory of operation, MIDI, power supply, channels) and the operation manual's
specifications and MIDI implementation. Full list in [sources.md](https://wiki.jamtronix.com/drumtraks/sources/index.md).
