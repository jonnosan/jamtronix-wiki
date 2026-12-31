# Boss GT-Pro: hardware

No service notes, schematic or board photo for the GT-PRO was found, so no chip is known. The connectors and figures
are from the [owner's manual](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf) (documented) and the
[Sound On Sound review](https://www.soundonsound.com/reviews/boss-gt-pro) (reported).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT (front and rear) | in | 1/4" jack | guitar, mono unbalanced | 1 MΩ; one input level knob for both (documented) |
| IO2 | PHONES (front) | out | 1/4" jack | stereo, Main and Sub mixed | documented |
| IO3 | DIRECT OUT/TUNER OUT | out | 1/4" jack | mono unbalanced | −10 dBu, 2 kΩ (documented) |
| IO4 | MAIN OUT L (MONO), R | out | 1/4" jacks | two mono jacks making a stereo pair; balanced or not: not stated | −10 or +4 dBu (documented) |
| IO5 | SUB OUT L (MONO), R | out | 1/4" jacks | two mono jacks making a stereo pair | −10 or +4 dBu (documented) |
| IO6 | SUB OUT L, R | out | XLR | mono balanced each, fixed +4 dBu, 600 Ω; GND LIFT switch | documented |
| IO7 | PRE LOOP SEND, RETURN | out; in | 1/4" jacks | mono unbalanced | −10 dBu (documented) |
| IO8 | LOOP 1 and LOOP 2 SEND, RETURN | out; in | 1/4" jacks | mono unbalanced | −10 or +4 dBu (documented) |
| IO9 | AMP CTL 1, AMP CTL 2 | out | 1/4" jacks | switches an amplifier's channel | documented |
| IO10 | EXP PEDAL 1; CTL 1/2; CTL 3/4, EXP PEDAL 2 | in | 1/4" jacks (CTL jacks stereo for two switches) | expression pedals and footswitches | documented |
| IO11 | DIGITAL OUT | out | coaxial | S/PDIF, 44.1 kHz | documented |
| IO12 | USB | in, out | USB device port | audio and MIDI to a computer; whether it can power the unit: no, the unit has a mains supply (inferred) | documented |
| IO13 | MIDI IN, OUT, THRU | in; out; thru | 5-pin DIN | MIDI | documented |
| IO14 | Power | in | mains inlet, type not stated | AC 117, 230 or 240 V by model, 16 W | documented |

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

Analogue at the jacks and in the loops, digital inside. No chip is identified, so the digital side is one box.

```mermaid
flowchart LR
  gin([INPUT]):::ext --> pre["input stage"]:::ana --> adc["24-bit ADC"]:::conv --> dsp["processors: not identified (twin COSM engines)"]:::dig
  dsp --> dac["24-bit DACs"]:::conv --> outs([MAIN, SUB, DIRECT, PHONES]):::ext
  dsp --> dout([DIGITAL OUT]):::ext
  dsp <--> usb([USB audio and MIDI]):::ext
  loops([PRE LOOP, LOOP 1, LOOP 2]):::ext <--> dac
  ctl([panel, pedals, MIDI]):::ext -.-> dsp
  dsp -.-> amp([AMP CTL 1, 2]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

That the loops pass through their own converters is inferred from their places in the effect chain.

### Logical: inside the processors, stock firmware

The program's chain, from the manual: its order is set per patch (FX CHAIN).

```mermaid
flowchart LR
  in["input"]:::dig --> comp["compressor"]:::dig --> od["OD/DS"]:::dig --> wah["wah"]:::dig --> preA["preamp A and B (COSM), speaker"]:::dig --> eq["EQ"]:::dig
  eq --> fx["FX-1, FX-2"]:::dig --> dly["delay"]:::dig --> cho["chorus"]:::dig --> rev["reverb"]:::dig --> out["main, sub"]:::dig
  assign["assigns, pedals, MIDI CCs"]:::dig -.-> preA
  assign -.-> fx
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
| K1 | Preamp | two COSM preamp channels, single, dual mono, dual L/R or switched by picking strength | digital | documented; the modes reported ([Sound On Sound](https://www.soundonsound.com/reviews/boss-gt-pro)) |
| K2 | Effects | compressor, OD/DS, wah, EQ, two FX blocks, delay, chorus, reverb, noise suppressor, loops; order set per patch | digital | documented |
| K3 | Conversion | 24-bit AD (with Boss's AF method) and DA, 44.1 kHz | converter | documented |
| K4 | Loops | pre loop and two loops for outboard effects | analogue jacks | documented |
| K5 | Oscillators, filters as a synth | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi H8S/2312 (HD6412312SVF), big-endian, advanced (24-bit) mode | reported (the image's board photo); code (the vectors: reset to `0x00441C`) |
| P2 | DSP | two Toshiba TC223C080AF, Roland-marked, Boss's twin COSM engines | documented (twin engines); reported (the parts, the board photo) |
| P3 | Patches | 200 user, 200 preset | documented |
| P4 | Converters | AD 24-bit plus AF method; DA 24-bit; 44.1 kHz | documented |
| P5 | Display | 16 × 2 backlit LCD, two-digit seven-segment bank display | documented |
| P6 | Size, power | 2U rack, 4.8 kg, 16 W | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi H8S/2312 | CPU: panel, display, MIDI, USB host side, the DSPs | — | reported (board photo); code |
| H2 | AM29LV800 flash, 1 MB | the program, DSP tables, the USB chip's program | `0x000000` | reported (board photo); code (size) |
| H3 | Toshiba TC223C080AF × 2 | COSM DSPs | registers in the `0x64xxxx`–`0x66xxxx` window | reported (board photo); code (the window) |
| H4 | a USB controller with an 8051-family core | USB audio and MIDI; its program is in the flash at about `0x095BC6` and loaded by the CPU | — | code (8051 code and USB descriptors there); inferred (the loading) |
| H5 | DRAM | work RAM | `0x600000` | code |

## Memory map

From the 1.01 image (code). The SysEx address map, which is the data's map rather than the CPU's, is in
[midi-documented.md](https://wiki.jamtronix.com/gt-pro/midi-documented/index.md#address-map).

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x000000`–`0x0003FF` | vector table, 4 bytes an entry; reset `0x00441C` | code |
| M2 | `0x000000`–`0x07FFFF` | the CPU's program, with a boot block at the start (its texts at `0x1801`–`0x1F05`) | code |
| M3 | `0x080000`–`0x095995` | DSP tables | code; inferred (what they are) |
| M4 | `0x095996`–`0x095BC5` | USB descriptors: Roland's vendor ID `0582`, products `008A` and `0089` | code |
| M5 | `0x095BC6`–about `0x097000` | the USB chip's 8051 program, with its update texts | code |
| M6 | `0x600000` | external DRAM | code |
| M7 | `0x640000`–`0x66FFFF` | memory-mapped peripherals and the DSPs' registers | code |
| M8 | `0xFF0000`–`0xFFFFFF` | the H8S's on-chip RAM and registers | code |

## Sources

The owner's manual and the review; full list in [sources.md](https://wiki.jamtronix.com/gt-pro/sources/index.md).
