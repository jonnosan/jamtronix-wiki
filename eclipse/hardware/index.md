# Eventide Eclipse: hardware

From Eventide's [Eclipse user manual](https://s3.amazonaws.com/com.eventide.downloads/Product+Manuals/EclipseUserManual.pdf)
(documented) and its release notes. An owner's [Internet Archive item](https://archive.org/details/eventide-eclipse-full-data)
holds the main and front-panel schematics (`Eclipse-MainSchematics.pdf`, `Eclipse-FrontPanelSchematics.pdf`) and a
Motorola DSP56300 family manual; they were not read here, so no chip below the panel is named.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Analog inputs A, B | in | XLR and 1/4" combined | mono balanced each (jack: balanced or unbalanced) | full scale +26 dBu, over 20 kΩ; a guitar can go in with gain; documented |
| IO2 | Analog outputs A, B | out | XLR | mono balanced each | full scale +26 dBu, under 50 Ω; a relay links input to output XLRs when bypassed by relay or powered off; documented |
| IO3 | Analog outputs A, B | out | 1/4" TRS | mono balanced each; 6 dB down unbalanced | muted in relay bypass; documented |
| IO4 | AES/EBU in, out | in; out | XLR | stereo digital | output always on, professional or consumer status bits; documented |
| IO5 | S/PDIF in, out | in; out | RCA | stereo digital | documented |
| IO6 | Optical in, out | in; out | Toslink | stereo S/PDIF or 8-channel ADAT (two channels processed) | documented |
| IO7 | Word clock in, out | in; out | BNC | word clock | input unterminated as shipped; jumper JP1101 behind the connector adds 75 Ω; documented |
| IO8 | Serial port | in/out | DE-9 | RS-232, wired as a modem (DCE); pins 2 RXD, 3 TXD, 5 ground are enough | for transfers and the software update; documented |
| IO9 | MIDI In | in (and out to a pedal board) | 7-pin DIN | MIDI; pins 6 and 7 carry power from IO10 | a 5-pin cable works as a plain MIDI In; documented |
| IO10 | Remote Power In | in | not stated | power for a pedal board, passed to MIDI In pins 6 and 7 | voltage and polarity not stated; documented |
| IO11 | MIDI Out, Thru | out | 5-pin DIN | MIDI | documented |
| IO12 | Pedal 1, 2 | in | 1/4" TRS | 0–5 V on the tip; +5 V on the ring; sleeve ground | pedals, switches (tip, ring or both) or control voltages; up to 2 pedals or 6 switches; documented |
| IO13 | Memory card | in/out | CompactFlash slot | programs, setups; software update | FAT; FAT32 from 4.01; documented |
| IO14 | Mains | in | IEC | 100–125 V or 220–240 V AC, 25 W | documented |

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

Balanced analogue stages around 24-bit converters at up to 96 kHz; digital receivers and transmitters; an FPGA (its
version is on the Version page); the DSP and host as one box each, since the schematics were not read (documented
except where marked).

```mermaid
flowchart LR
  ain([analog in A, B]):::ext --> adc["24-bit ADC"]:::conv
  din([AES, S/PDIF, optical, ADAT]):::ext --> dio["digital receivers"]:::dig
  adc --> fpga["FPGA: routing, levels (inferred)"]:::dig
  dio --> fpga
  fpga --> dsp["DSP, likely DSP56300 family (inferred)"]:::dig
  host["host CPU, not identified"]:::dig -.-> dsp
  panel([display, keys, knob, card, serial, MIDI, pedals]):::ext -.-> host
  dsp --> fpga
  fpga --> dac["24-bit DAC"]:::conv
  dac --> aout([analog out, relay bypass]):::ext
  fpga --> dout([digital outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

```mermaid
flowchart LR
  inp([summed analog and digital input]):::ext --> fxa["effects block A: one algorithm"]:::dig
  inp --> fxb["effects block B: one algorithm"]:::dig
  fxa --> route["routing: series, parallel, dual mono, crossfade"]:::dig
  fxb --> route
  mod["modulation block: LFOs, envelopes, ADSRs, external controllers"]:::dig -.-> fxa
  mod -.-> fxb
  tempo["system tempo: tap, MIDI clock, pedal"]:::dig -.-> mod
  route --> mix["wet/dry, output levels"]:::dig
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
| K1 | Input sum | analog and digital inputs are summed before the DSP | digital | documented |
| K2 | Effects blocks | two, each running one of the core algorithms; a program is one or two blocks with their routing | DSP | documented |
| K3 | Pitch shifting | pitch-shift algorithms including Micro pitch; no formant-corrected shifting | DSP | documented (the algorithms); reported ([Eventide's forum](https://www.eventideaudio.com/?p=189237), no formant correction) |
| K4 | Delay memory | 20 seconds per effects block | DSP's memory | documented ([Eventide's product page](https://www.eventideaudio.com/rackmount/eclipsev4/)) |
| K5 | Modulation block | LFOs, envelope followers and ADSRs that can be patched to any parameter, beside the algorithms' own | DSP or host, not stated | documented |
| K6 | Bypass | relay (analog XLRs joined, jacks muted), DSP bypass, or mute | relay; digital | documented |
| K7 | Filter, drive, amplifier | none as hardware; amp and distortion are algorithms (presets 850–866 in 4.01) | DSP | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Host CPU | none: the DSP56307 runs the panel, MIDI and serial as well as the audio | reported (the schematic, U701); code |
| P2 | DSP | Motorola DSP56307 (DSP56300 family), the only processor | reported (the schematic, U701); code (the program is DSP56300 code) |
| P3 | FPGA | Xilinx Spartan-XL XCS10XL-4TQG144, configured serially at start-up from an 11,970-byte bitstream (`pratfpga.bin`, which fits the part); its version is shown on the Version page | reported (the schematic); inferred (the size); documented (the page) |
| P4 | Sample rates | 44.1, 48, 88.2, 96 kHz or external; some programs are disabled at the higher rates | documented |
| P5 | Converters | 24-bit; dynamic range over 100 dB in, over 110 dB out; THD+N under 0.002% | documented |
| P6 | Programs | factory 100–499 (more from 800 in 4.01), internal 0–99, card 500–999; about 100 algorithms | documented |
| P7 | Internal memory | battery-backed, checksummed at power-on | documented |
| P8 | Panel | two-line display with four soft keys; keypad with increment and decrement; knob; PROGRAM, HOT KEYS, LEVELS, SETUP, PARAMETER, TAP, BYPASS keys; meter, overload, rate and source, BUSY and EDITED LEDs | documented |
| P9 | Size, weight | 1U, 19 × 12.5 in deep; 5.5 kg | documented |
| P10 | Converters, card, flash | an AK4393 codec; a CompactFlash slot; a parallel flash with write-protect and programming lines | reported (the schematic) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola DSP56307 (U701) | the only processor: audio, panel, MIDI, serial | its peripherals at X:`0xFFFF90` and up | reported (the schematic); code |
| H2 | Xilinx Spartan-XL XCS10XL-4TQG144 | glue; version reported on screen | configured from the flash at `0x01000` | reported (the schematic) |
| H3 | AK4393 codec; parallel flash; battery-backed RAM | converters; program store; user memory | flash map in [U7](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#U7) | reported (the schematic); documented (the battery memory) |

## Memory map

From the V4.01 code. The DSP's peripheral register names come from the DSP56300 family's standard map (inferred).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | P:`0x000000`–`0x0000FF` | the interrupt vectors, two words each; unused ones jump to one common handler | code |
| A2 | P: the rest, to about `0x041FF5` | the system program: 279,563 words in all, code nearly throughout | code |
| A3 | Y:`0x07743A`, Y:`0x077417` | the received-SysEx handler tables (`00`–`1B`, `1C`–`22`), filled at start-up | code |
| A4 | X:`0xFFFF90`–`0xFFFF9F` | the SCI: MIDI and the RS-232 port | code (the access); inferred (the name) |
| A5 | X:`0xFFFFA0`–`0xFFFFAF`, X:`0xFFFFB0`–`0xFFFFBF` | ESSI1 and ESSI0: serial audio to the codec and the digital I/O | inferred (the family's map) |
| A6 | X:`0xFFFFC9` | a port of board control lines (FPGA reset, flash write-protect and others) | code (the address); inferred (the lines) |
| A7 | X:`0xFFFFF6`–`0xFFFFFF` | core and bus configuration | code; inferred (the names) |

## Sources

Eventide's user manual and release notes; the owner's archive item for what exists. Full list in [sources.md](https://wiki.jamtronix.com/eclipse/sources/index.md).
