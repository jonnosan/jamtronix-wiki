# Alesis HR-16 and HR-16B: hardware

From Alesis's HR-16/HR-16B service manual 1.00 ([ManualsDir](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html))
unless a row says otherwise; addresses and ROM sizes from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp).

## I/O

All rows: documented (HR-16/HR-16B service manual 1.00), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Output 1, left and right | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | goes through the volume slider; a voice is panned by sending it to left and right separately (documented) |
| IO2 | Output 2, left and right | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | each voice is assigned to output 1 or 2 by one bit of its mix settings (documented) |
| IO3 | MIDI In, MIDI Out | in; out | 5-pin DIN | MIDI from the 8031's own serial port | no Thru socket; MIDI echo instead (reported: [Sound On Sound, Jan 1988](https://www.muzines.co.uk/articles/alesis-hr-16-drum-machine/3449)) |
| IO4 | Tape in, tape out | in; out | 1/8" jacks | cassette data and tape sync; out about 0.5 V of pulses | documented |
| IO5 | Footswitch | in | not stated | not stated | not described in the pages read |
| IO6 | Power | in | not stated | an AC adapter; the reset circuit watches a raw +10 V rail | polarity not stated |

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

Digital from the 8031 to the DAC; the sample-and-hold, output switch and output stages are analogue.

```mermaid
flowchart LR
  panel([buttons, piezo pads, slider]):::ext -.-> cpu["8031, 12 MHz; EPROM U11; battery SRAM U12"]:::dig
  io([MIDI, tape]):::ext -.-> cpu
  cpu -.-> lcd["LCD, 2 x 16"]:::dig
  cpu -.-> asic["DM3AG ASIC, 6 MHz"]:::dig
  rom["2 mask ROMs, sample data"]:::dig --> asic
  asic --> dac["PCM54 16-bit DAC + resistor network = 18 bits"]:::conv
  dac --> sh["sample and hold, 4052 switch"]:::ana
  asic -.-> sh
  sh --> o1["output 1 stage, volume slider"]:::ana --> j1([Output 1 L, R]):::ext
  sh --> o2["output 2 stage"]:::ana --> j2([Output 2 L, R]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DM3AG, stock firmware

The DM3AG is a fixed-function chip; the service manual leaves its inside out. The boxes follow [MAME's model of it](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp), which is unfinished (volume, pan and output 2 are not emulated).

```mermaid
flowchart LR
  subgraph A["DM3AG (fixed function)"]
    direction LR
    cmd["5-byte command: start address, volume, pan, output"]:::dig -.-> ptr["sample address counter, 20 bits"]:::dig
    ptr -.-> rd["reads 8-bit samples; a marker byte shifts the gain, three end the sound"]:::dig
  end
  cpu["8031 program"]:::dig -.-> cmd
  rom["mask ROMs"]:::dig --> rd
  rd --> dac["18-bit word to the DAC"]:::conv
  class A box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Swapping HR-16B sound ROMs into an HR-16 is reported by [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/hr-16); that changes the samples, not the program. [Jacob Vosmaer's switch](https://blog.jacobvosmaer.nl/0016-hr-16-rom-switcher/) puts both models' program and sound images in
double-size EPROMs (a 27C512 for the program, 27C080s for the sounds) and picks one set with their top address line (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Playback | the 8031 writes a command to the DM3AG for each hit; the chip reads samples from the mask ROMs | digital (DM3AG) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp)) |
| K2 | Sample format | 8-bit bytes in ROM; MAME reads a run of marker bytes as a step down in gain, so quiet tails keep their resolution, and three markers end the sound | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp)); "16-bit" sounds reported by [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/hr-16) |
| K3 | Converter | one PCM54 16-bit DAC; resistors R63, R73–R75 add two bits, giving the chip's 18-bit output; trimmed by R90 in the DAC test | converter | documented |
| K4 | Voice separation | sample-and-hold controlled by the DM3AG (SNH0, SNH1, SNHIN), then a 4052 switch to output 1 or 2, left or right | analogue | documented |
| K5 | Outputs | each output a quarter of two op-amp chips (U20, U21): filter, buffer, a little gain | analogue | documented |
| K6 | Filters, envelopes, effects | none beyond the output filters | — | documented (none described) |
| K7 | Dynamics | piezos under the pads, rectified and read by successive approximation with an 8-bit resistor DAC and a comparator on P3.5; the slider on P3.4 | analogue, converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel 8031, 12 MHz crystal (80C31 in MAME) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P2 | Program memory | EPROM U11, 32 KB | documented; the size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P3 | RAM | SRAM U12, 32 KB, battery backed; a 58257 may be fitted | documented; the size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P4 | Sound | DM3AG ASIC, 6 MHz; two 512 KB mask ROMs | documented; ROM sizes reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P5 | Sounds, voices | 49 sounds (sound numbers 0–`30` in the memory map); 16 voices | documented; reported ([Vintage Synth Explorer](https://www.vintagesynth.com/alesis/hr-16)) |
| P6 | Sequencer | 100 patterns, 100 songs of up to 255 steps; 96 clocks a beat; tempo 20–255 | documented |
| P7 | Display | 2 lines of 16 characters (HD44780 in MAME) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel 8031 | CPU; MIDI on its serial port; tape out on P3.2, tape in as an interrupt | — | documented |
| H2 | EPROM (U11) | program; part number 2-19-0256 on the label | program space `0000`–`7FFF` | documented; label and address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H3 | SRAM (U12) | user memory and variables | data space `8000`–`FFFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H4 | Latch U7 | holds the low address byte of the multiplexed bus | — | documented |
| H5 | 74HC138 (U13) | I/O decoding: works when A15 is low and on writes; decodes A8–A10 to strobe the latches | — | documented |
| H6 | Latch U14, buffer U22 | keypad rows out, columns in; U14 also switches the tape input integrator | memory mapped | documented |
| H7 | DM3AG | sample playback ASIC: 8-bit bus to the 8031 with strobe and reset, 20-bit ROM address, 18-bit DAC word | written at data `0002` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H8 | Mask ROMs | samples. HR-16: 2-27-0003, 2-27-0004; HR-16B: 2-27-0007, 2-27-0008 | DM3AG bus; A19 picks the chip | documented; part numbers reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H9 | PCM54 | 16-bit DAC | — | documented |
| H10 | 4052 (U19) | routes the DAC to output 1 or 2, left or right | — | documented |
| H11 | LM339 | comparators: reset, tape threshold, slider and piezo reading | — | documented |
| H12 | LCD module | display | data `0006`–`0007` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) (reported); the service manual gives the decoder but no addresses.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | program `0000`–`7FFF`, mirrored at `8000` | EPROM; its low address lines are reversed, confirmed in the 1.07 image (code, [X1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#X1)). [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) reverses the order of the low eight address lines when loading the image, so the chip is wired with A0–A7 swapped end for end | reported |
| A2 | data `0000` | keypad read | reported |
| A3 | data `0002` | DM3AG command byte | reported |
| A4 | data `0004` | LEDs | reported |
| A5 | data `0006`–`0007` | LCD | reported |
| A6 | data `0008` | keypad row | reported |
| A7 | data `8000`–`FFFF` | battery SRAM; the dump starts at `8200` (N5 in [midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#conventions)) | reported; the dump start documented |

[MAME's](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) I/O addresses use the low address bits, while the service manual decodes A8–A10; one of the two simplifies, and
which is not settled here (inferred).

## Sources

The service manual's sections 3 to 7 (control, DM3AG, analogue, testing, updates); the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) and [sound device](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp). Full list in [sources.md](https://wiki.jamtronix.com/hr-16/sources/index.md).
