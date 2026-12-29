# Roland S-220, MKS-100 and S-10: hardware

The connections and specifications are from Roland's owner's manuals. The chips and the processor's external
memory map are those of [MAME's driver for the family](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp),
a skeleton written from the boards that runs no code yet; none were checked here. No service notes were found.

## I/O

S-220 unless a row says otherwise.

All rows: documented (the owner's manuals), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LINE input | in | jack, front | mono unbalanced (inferred); line level, about −20 dB | sampling input; when both inputs are plugged in, only LINE is used (documented) |
| IO2 | MIC input | in | jack, front | mono unbalanced (inferred); microphone level, about −50 dB | sampling input |
| IO3 | START | in | jack, front | footswitch (DP-2) | the pedal plays the trigger and arpeggio functions, and stands in for the START key when sampling (documented) |
| IO4 | PHONES | out | jack, front | stereo | |
| IO5 | OUTPUT 1–4 | out | jack, rear | mono unbalanced each (not stated; inferred) | four outputs; structures and voices routed by the Multi and Separate functions (documented) |
| IO6 | MIDI IN, OUT, THRU | in, out | 5-pin DIN, rear | MIDI | OUT carries only the unit's own messages, not IN (documented) |
| IO7 | Disk drive | in, out | built in, front | 2.8-inch Quick Disk, both sides | Fujitsu Quick Disk controller ([H5](#H5)) |
| IO8 | Mains | in | power cord | AC; 21 W | internal supply, so no DC polarity applies |

The MKS-100 has one output jack and the S-10 a keyboard with a bender (documented: the MKS-100 and S-10 manuals);
neither has the S-220's four-output section ([H9](#H9)).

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

Analogue input stage and outputs, digital between them. The converters' parts are not named in any source found;
the review gives a 16-bit output converter (reported: [Music Technology](https://www.muzines.co.uk/articles/roland-s220-sampler/2117)).

```mermaid
flowchart LR
  in([LINE, MIC]):::ext --> lim["input amp, limiter"]:::ana --> adc["A/D, 12-bit"]:::conv --> sa["RF5C36 sampler chip"]:::dig
  midi([MIDI, panel, LCD]):::ext -.-> cpu["SAB8032A, 12 MHz; 64 KB ROM; 8 KB battery RAM"]:::dig
  qd([Quick Disk]):::ext -.-> qdc["MB87013 + MB89251A"]:::dig -.-> cpu
  cpu -.-> sa
  sa --> ram["sample RAM, 4 banks"]:::dig
  ram --> sa
  sa --> dac["D/A"]:::conv --> vca["BU3905 + 4 VCAs"]:::ana --> out([OUTPUT 1-4]):::ext
  cpu -.-> vca
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the RF5C36, stock firmware

The chip's insides are not published. The blocks are the wave parameters Roland documents for each bank ([midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md#wave-parameter-block-00-0b-00)):
playback with two loop sections, a four-stage envelope and vibrato; there is no filter parameter.

```mermaid
flowchart LR
  subgraph SA["RF5C36, as the program uses it"]
    direction LR
    w["12-bit playback: start, end, two loops, scan mode"]:::dig --> a["amplitude"]:::dig
    eg["4-rate envelope, velocity"]:::dig -.-> a
    vib["vibrato LFO, auto bend"]:::dig -.-> w
  end
  a --> o([to the D/A]):::ext
  class SA box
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
| K1 | Sampling | 12-bit, 30 or 15 kHz per bank; a limiter switch on the input; auto-loop for sounds longer than 0.8 s | analogue input, converter, then digital | documented |
| K2 | Playback | 16 voices (8 on the MKS-100 and S-10); four banks combined into eleven structures (single, joined, split) | digital, RF5C36 | documented; reported (the chip: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| K3 | Envelope | four rates, three levels, velocity sensitivity, per bank | digital | documented |
| K4 | Modulation | vibrato with delay, auto bend, pitch bend, arpeggiator, detune, delay, velocity mix and switch | digital (program) | documented |
| K5 | Filter | none: no filter parameter exists; the wave-modify menu offers a digital filter that rewrites the sample | — | documented |
| K6 | Outputs | four outputs, each with its level, set by the program through a four-channel VCA and the BU3905 output control | analogue, CVs from the CPU | documented (outputs); reported (the circuit: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Siemens SAB8032A (8051 family, no internal ROM) at 12 MHz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)); code (8051 code from address 0) |
| P2 | Program memory | one 64 KB ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| P3 | Sample memory | four banks of 32,768 twelve-bit words | documented (the bank size in the SysEx map) |
| P4 | Sampling | 12-bit, 30 kHz or 15 kHz; about 4.4 s at 30 kHz and 8.8 s at 15 kHz in all | documented (rates); reported (times: [Music Technology](https://www.muzines.co.uk/articles/roland-s220-sampler/2117)) |
| P5 | Voices | 16 (S-220), 8 (MKS-100, S-10) | documented |
| P6 | Display | 16 characters by 2 lines, backlit LCD, contrast knob at the rear (S-220); one line on the S-10 | documented; reported (the S-10's: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| P7 | Disk | 2.8-inch Quick Disk (QD-10) | documented |
| P8 | Controls | alpha dial, volume and recording-level knobs, eleven structure keys and nineteen function keys | documented |
| P9 | Power | 21 W | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Siemens SAB8032A | main CPU, 12 MHz crystal | program space `0000`–`FFFF` from H2 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H2 | 64 KB ROM | program; IC25 on the S-220, IC26 on the S-10 and MKS-100 | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H3 | Roland RF5C36 | sampler chip (26.88 MHz), interrupts the CPU | external `E000`–`FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H4 | Toshiba TC5564PL-20 | 8 KB static RAM, battery-backed | external `6000`–`7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H5 | Fujitsu MB87013 | Quick Disk interface | external `4000`–`4003` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H6 | Fujitsu MB89251A | serial controller (8251 type, 6.5 MHz) feeding the Quick Disk interface | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H7 | Roland MB62H195 | I/O gate array: LCD and, on the S-10, a serial A/D for the bender | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H8 | HD44780 | LCD controller; LCD unit LDS7A1681A on the S-220, LM16155C on the S-10 | external `8000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H9 | Rohm BU3905 | output control for the four outputs (S-220 only), fed by the sampler chip | external `0000`–`000F` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| H10 | MB63H149, µPD7001 | keyboard scan and A/D (S-10 only) | external `5000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |

## Memory map

The 8032's external data space on the S-220, as MAME's driver decodes it from the boards; each range repeats
through its block. The program space is the 64 KB ROM.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`3FFF` | output control (BU3905), written | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A2 | `4000`–`4FFF` | Quick Disk interface | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A3 | `5000`–`5FFF` | LED latch 1 (S-220); keyboard scan (S-10) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A4 | `6000`–`7FFF` | battery RAM, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A5 | `8000`–`8FFF` | LCD controller | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A6 | `9000`–`9FFF` | VCA control voltages (S-220); LED data (S-10, MKS-100) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A7 | `A000`–`AFFF` | panel switch scan | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A8 | `C000`–`CFFF` | LED latch 2 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |
| A9 | `E000`–`FFFF` | RF5C36 sampler chip | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)) |

MAME wires the 8251-type serial chip to the Quick Disk, so MIDI is presumably on the 8032's own serial port
(inferred).

## Sources

The owner's manuals for connections and specifications; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)
for chips and addresses. Details in [sources.md](https://wiki.jamtronix.com/s-220/sources/index.md).
