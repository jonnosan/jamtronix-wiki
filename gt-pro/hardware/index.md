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
| P1 | CPU | not identified | not known |
| P2 | DSP | not identified; Boss calls it twin COSM engines | documented (the description) |
| P3 | Patches | 200 user, 200 preset | documented |
| P4 | Converters | AD 24-bit plus AF method; DA 24-bit; 44.1 kHz | documented |
| P5 | Display | 16 × 2 backlit LCD, two-digit seven-segment bank display | documented |
| P6 | Size, power | 2U rack, 4.8 kg, 16 W | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | CPU, DSPs, USB, memory | — | not known |

## Memory map

Not known for the processors. The SysEx address map, which is the data's map rather than the CPU's, is in
[midi-documented.md](https://wiki.jamtronix.com/gt-pro/midi-documented/index.md#address-map).

## Sources

The owner's manual and the review; full list in [sources.md](https://wiki.jamtronix.com/gt-pro/sources/index.md).
