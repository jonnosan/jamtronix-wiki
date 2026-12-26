# BOSS VF-1: hardware

No schematic, service manual or board photograph was available, and no chip has been identified. The specifications
below are BOSS's; the rest is what follows from them and from owners' reports.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | GUITAR (front) | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ, -20 dBm; has priority over INPUT L |
| IO2 | INPUT L (MONO), R | in | 2 × 1/4" | mono (balanced/unbalanced not stated) each | 20 kΩ, -20 or +4 dBm |
| IO3 | OUTPUT L (MONO), R | out | 2 × 1/4" | mono (balanced/unbalanced not stated) each | 1 kΩ, -20 or +4 dBm |
| IO4 | DIGITAL OUTPUT | out | coaxial (connector type not stated) | digital stereo (S/PDIF) | 44.1 kHz |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | EXP PEDAL/CTL 1,2 | in | 1/4" | expression pedal or footswitch | |
| IO8 | AC adaptor | in | not stated | 14 V AC power | BOSS BRC adaptor |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

No unit, schematic or chip identification: the converters and the custom DSP are the maker's description, and the rest is inferred from the panel.

```mermaid
flowchart LR
  g(["GUITAR, INPUT L and R"]):::ext --> pre["input stage, level knob"]:::ana --> ad["A/D, 24-bit"]:::conv --> dsp["custom DSP"]:::dig --> da["D/A, 24-bit"]:::conv --> out["output stage, muting"]:::ana --> o(["OUTPUT L and R"]):::ext
  dsp --> dout(["DIGITAL OUTPUT"]):::ext
  ctl(["panel, pedals, MIDI"]):::ext -.-> cpu["control processor, not identified"]:::dig -.-> dsp
  fl["flash, size inferred"]:::dig -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The program has not been read. A patch is one algorithm, a chain of blocks; this is GUITAR MULTI 1 in the order the [MIDI address map](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) lists it. Some blocks can be moved.

```mermaid
flowchart LR
  in["input"]:::dig --> a["compressor, wah"]:::dig --> b["preamp (COSM), EQ"]:::dig --> c["noise suppressor"]:::dig --> d["modulation"]:::dig --> e["delay, chorus, reverb"]:::dig --> m["master level"]:::dig --> o["D/A, digital out"]:::conv
  as["assigns: pedals, MIDI"]:::dig -.-> a & d & e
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
| BB1 | Sound source | none: it processes its inputs | — | documented |
| BB2 | Algorithms | one a patch, 37 since Speaker Modeling was added; each a chain of switchable blocks | digital, custom DSP | documented |
| BB3 | Amp and speaker modelling | COSM preamp and speaker simulator blocks | digital | documented |
| BB4 | Filters, delay, reverb, modulation | blocks of the algorithm | digital | documented |
| BB5 | Control | panel, expression pedal, footswitches and MIDI through four assigns | digital, processor not identified | documented (the assigns); inferred (a separate processor) |
| BB6 | Conversion | 24-bit A/D and D/A at 44.1 kHz; S/PDIF output only | converter; digital | documented |
| BB7 | Input and output stages | level switch for input and output; muted for a few seconds at power-on | analogue | documented; inferred (the circuit) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Type | 24-bit multiple effects processor with COSM modelling; half-rack (a rack adaptor was an option); made in Japan | documented |
| H2 | Processing | a custom DSP, high-speed in BOSS's words; no part number given anywhere. BOSS's marketing gives 30-bit internal processing | documented |
| H3 | Program | system software in rewritable flash, updated over MIDI (see [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md)); an update carries 15 pieces of 64 KiB, so the flash holds at least 960 KiB, probably 1 MiB | documented (MIDI update); code (the pieces); inferred (the size) |
| H4 | A/D | 24-bit, 64 times oversampling, delta-sigma | documented |
| H5 | D/A | 24-bit, 128 times oversampling, delta-sigma | documented |
| H6 | Sample rate | 44.1 kHz | documented |
| H7 | Memory | 404 patches since 1.10: 202 user (UA, UB) and 202 preset (PA, PB), 101 a bank; 400 (100 a bank) in 1.00 | documented |
| H8 | Algorithms | 36 in 1.00; Speaker Modeling added as the 37th | documented |
| H9 | Inputs | front GUITAR (Hi-Z), 1 MΩ, −20 dBm; rear INPUT L (MONO) and R, 20 kΩ, −20 or +4 dBm. A plug in the front jack cuts off the rear L input; R stays live | documented; reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |
| H10 | Outputs | OUTPUT L (MONO) and R, 1 kΩ, −20 or +4 dBm; one rear LEVEL switch sets the input and output level together | documented |
| H11 | Digital output | coaxial (RCA), S/PDIF to EIAJ CP-1201, 75 Ω; output only, no digital input | documented |
| H12 | Dynamic range | 97 dB or more (IHF-A) | documented |
| H13 | Display | backlit graphic LCD with a level meter; no LEDs | documented |
| H14 | Controls | six buttons, one push-turn encoder (NUMBER/VALUE with EFFECTS/ENTER), and a concentric input-level knob whose push is the power switch (see [menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md)) | documented |
| H15 | MIDI | IN and OUT (no THRU) | documented |
| H16 | Pedal jacks | EXP PEDAL/CTL 1,2: an expression pedal, or one or two footswitches (two with a split cable) | documented |
| H17 | Power | 14 V AC adaptor (BRC-120 / 230 / 240), 800 mA; the same adaptor as the GT-6 and GR-33. After switch-on a protection circuit keeps the output muted for a few seconds | documented; reported ([owners' group thread 977](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/977/)) |
| H18 | Size, weight | 218 × 248 × 44 mm (W × D × H), 1.4 kg | documented |
| H19 | Backup battery | inside, keeping memory; its type is quoted from a BOSS FAQ as CR3232, probably a slip for CR2032 | reported ([owners' group thread 1013](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1013/)); inferred |
| H20 | Construction | one large board with the jacks mounted on it | reported ([owners' group thread 242](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/242/)) |

## Chips

**None identified.** No CPU, DSP, flash, RAM or converter part number appears in any BOSS document, review, owners'
post or listing found. Service documentation is listed by third-party sites but was not obtained, and BOSS does not
supply it to the public [reported].

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | not identified | the custom DSP | not known | documented (that it exists) |
| C2 | not identified | flash memory with the system software | not known | inferred (from the MIDI update) |

## Memory map

**Not known.** The firmware has not been read and no schematic was available. The only addresses known are SysEx
addresses: the user-data map in [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) and the update window `10 00 00 00` …
`10 07 7E 00` in [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md). Neither says where anything sits on the CPU's bus.

Owners' reports bear on the hardware: Roland service treated a failed update (a flash checksum error that no longer
let the unit start its update mode) as a main-board replacement [reported ([owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/))].

## Sources

The owner's manual's specifications and the Speaker Modeling leaflet; BOSS's product page; owners' reports. Details in
[sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md).
