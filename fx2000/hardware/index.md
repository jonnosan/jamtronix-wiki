# Behringer Virtualizer 3D FX2000: hardware

From the user manual, and from one unit opened unpowered on 24 Dec 2026, a late-production one (board date code 1610,
so 2016). The chips were read from photographs of its board; a few pins were checked with a meter. There is no
schematic or service manual. **This unit is not built like the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)**: it has an ST
ARM controller and a Freescale DSP56300-family DSP, where the DSP2024P has an 8051 and a TI TMS57002, and nothing on
it is socketed. Whether earlier FX2000 production used another design is not known.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUTS 1, 2 | in | XLR and 1/4" TRS for each | mono balanced each (servo-balanced, RF filtered), 80 kΩ | max +15 dBu at +4 dBu, +1 dBV at −10 dBV (documented). INPUT = MONO uses input 1 only (documented) |
| IO2 | OUTPUTS 1, 2 | out | XLR and 1/4" TRS for each | mono balanced each (servo-balanced), 80 Ω | max +15 dBu at +4 dBu, +1 dBV at −10 dBV (documented) |
| IO3 | OPERATING LEVEL | — | rear switch | −10 dBV or +4 dBu; the input meters follow the setting | documented |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI, opto-isolated | the MIDI IN LED by the MIX/BYPASS knob flickers on data (documented) |
| IO5 | MIDI OUT | out | 5-pin DIN | MIDI | documented |
| IO6 | MIDI THRU | thru | 5-pin DIN | MIDI | documented |
| IO7 | Mains | in | IEC socket with fuse holder | mains AC; the fuse holder turned 180° selects 120 V or 230 V (not on 120 V-only export models) | 15 W max; T 100 mA L 250 V fuse at 230 V, T 200 mA H 250 V at 120 V (documented; measured 24 Dec 2026: a 230 V unit's rear label) |

The servo-balanced stages sense an unbalanced plug and make up the 6 dB difference [documented].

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

The input and output stages are analogue; everything between the converters is digital. Chips from the photographs of
one opened unit (measured 24 Dec 2026); the connections between them are inferred from the parts' roles, not traced.

```mermaid
flowchart LR
  i(["inputs 1, 2"]):::ext --> pre["input stages, IC2-IC7 area"]:::ana --> cod["codec, CoolAudio V4220M"]:::conv
  cod --> dsp["DSP, DSPB56364"]:::dig
  dsp <--> mem["DRAM, 2 MB"]:::dig
  dsp --> cod
  cod --> post["output stages"]:::ana --> o(["outputs 1, 2"]):::ext
  ctl(["MIDI board, keys, knobs"]):::ext -.-> cpu["controller, STM32F10x"]:::dig
  cpu -.-> dp["4-character LED display"]:::dig
  cpu -.->|"program, parameters"| dsp
  x25(["X25, empty 10-pin header"]):::ext -.- cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSPB56364, stock firmware

The DSP's program has not been read. What the manual describes is two effect engines: one effect at a time for
algorithms 1–60, and two for the combinations 61–71, which SETUP → CONFIG puts in series either way round or in
parallel, before a shared EQ [documented]. How the engines share the one DSP is not known.

```mermaid
flowchart LR
  in["input: stereo, or input 1 only"]:::dig --> e1["effect 1: modulation or delay"]:::dig
  in --> e2["effect 2: reverb or delay"]:::dig
  e1 -.->|"SER1, SER2: in series"| e2
  e1 --> mix["mix, EQ low and high"]:::dig
  e2 --> mix
  mix --> o["output: 100% wet, or mixed with dry"]:::dig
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
| BB1 | Sound source | none: it processes its inputs, apart from the sampler effect (up to 5 s) | digital, DSP | documented |
| BB2 | Effects | 71 algorithms in eight groups: reverbs, delays, modulation, pitch, dynamics, EQ and filters, amp and lo-fi, vocoder and sampler, combinations | digital, DSP | documented |
| BB3 | Delay memory | a 1M × 16 DRAM beside the DSP, presumably its delay and reverb memory | digital | measured 24 Dec 2026 (the part); inferred (the role) |
| BB4 | Parameters | up to seven per preset: Edit A–F and the mix, plus EQ low and high, each also a controller | digital | documented |
| BB5 | Routing | combinations 61–71 in series (two orders) or parallel, a setting for the whole unit | digital | documented |
| BB6 | Conversion | 24-bit sigma-delta, 64/128 times oversampling, at 46.875 kHz: the same rate as the DSP1000P, DSP2024P and DSP1424P; the codec is a CoolAudio V4220M | converter | documented; measured 24 Dec 2026 (the part) |
| BB7 | Input and output stages | servo-balanced, RF-filtered inputs; servo-balanced outputs; not traced | analogue | documented |
| BB8 | Clock and tempo | none: no MIDI clock, no tap, no BPM parameter; delay times are set in seconds | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controller | an **ST STM32F10x** (ARM Cortex-M3) in a 64-pin LQFP, silkscreen IC13 or IC15; the marking reads STM32F10?, second line R?T6, so probably an **STM32F103RCT6** (256 KB flash, 48 KB RAM) | measured 24 Dec 2026 (STM32F10 and the R…T6 line read); inferred (the full part number) |
| H2 | Audio DSP | a **Freescale DSPB56364AF100**, a 24-bit DSP56300-family audio DSP (100 MHz grade) | measured 24 Dec 2026 (the marking, slightly blurred in the photo) |
| H3 | Delay / work RAM | an **ISSI IS41LV16105C-50TLI**, 1M × 16 (2 MB) DRAM | measured 24 Dec 2026 |
| H4 | Converters | a **CoolAudio V4220M** codec, under the crystal | measured 24 Dec 2026 (blurred); inferred (the role) |
| H5 | Program memory | not seen: no EPROM, socket or parallel flash on the board. The controller's on-chip flash is the likely home | measured 24 Dec 2026; inferred |
| H6 | Display | 4-character, 14-segment alphanumeric LED display; two 8-segment LED input meters; status and group LED chains | documented |
| H7 | Panel | six keys (PRESET, EFFECT, EDIT, STORE, COMPARE, SETUP), four EDIT knobs, the MIX/BYPASS knob (push to bypass), a jog wheel, the POWER switch. The knobs step 1, 2, 5 or 10 by speed | documented |
| H8 | Sample rate | 46.875 kHz | documented |
| H9 | Audio specification | 20 Hz–20 kHz ±3 dB; 91 dB SNR unweighted; THD 0.018% typical; crosstalk below −76 dB | documented |
| H10 | Power | 15 W max; 230 V 50/60 Hz on the unit seen | documented; measured 24 Dec 2026 (the label) |
| H11 | Size and weight | 1U: 44 × 482.6 × 204.4 mm (height, width, depth), about 2 kg | documented |

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | STM32F10x, probably STM32F103RCT6 (IC13 or IC15) | the controller: panel, display, MIDI, presets, presumably loads the DSP | measured 24 Dec 2026 (the part); inferred (the roles) |
| C2 | Freescale DSPB56364AF100 | the audio DSP | measured 24 Dec 2026 |
| C3 | ISSI IS41LV16105C-50TLI | 2 MB DRAM, beside the controller | measured 24 Dec 2026 |
| C4 | CoolAudio V4220M | the codec | measured 24 Dec 2026 (blurred); inferred (the role) |
| C5 | IC14, 8 pins, marking unreadable | unknown: a serial memory (presets, or the DSP's boot program) or part of the supply | measured 24 Dec 2026; inferred (the candidates) |
| C6 | IC11, IC12, not fitted | empty footprints wired in parallel with the DRAM side | measured 24 Dec 2026 |
| C7 | IC2–IC7, 8 pins, not read | in the analogue input and output area: presumably op-amps | measured 24 Dec 2026; inferred (the role) |
| C8 | IC16, a 7805-type regulator bolted to the case | +5 V | measured 24 Dec 2026 (blurred) |
| C9 | Boards | the main board, marked `P0A3P PCB013051REVB_01`; a separate MIDI board with the opto-isolator; the front-panel board (its chips not read, so a memory there is not ruled out) | measured 24 Dec 2026 |
| C10 | X25, an empty 2 × 5 header beside the controller (R86–R88 next to it) | a debug port, the controller's or the DSP's: not settled (below) | measured 24 Dec 2026 |

`P0A3P` is also in the file name of Behringer's 2010 quick start guide, so it looks like Behringer's code for this
design [inferred].

### The X25 header

| ID | Item | Value | Tag |
|---|---|---|---|
| X1 | Grounds | rows 1 and 3 of its left column (seen from inside the case) are ground | measured 24 Dec 2026 (meter, unpowered) |
| X2 | The controller's debug pins | SWDIO PA13 = pin 46, SWCLK PA14 = 49, JTDI PA15 = 50, JTDO PB3 = 55, NJTRST PB4 = 56, NRST = 7, BOOT0 = 60; ground 18, 31, 47, 63; supply 19, 32, 48, 64. The same on the F101RC, F103RC, F105RC and F107RC | documented (ST data sheets, Table 5) |
| X3 | Orientation | pin 63 rings to ground, as the data sheet has it. Seen from the rear panel with the board upright, pin 49 is the bottom leg of the side facing X25, and pin 46 the third from the right along the bottom edge | measured 24 Dec 2026 |
| X4 | X25 to the debug pins | no hole rang through to the controller's debug corner, but the legs are 0.5 mm apart and contact was uncertain, and a series resistor would also hide it: **not settled** | measured 24 Dec 2026 |
| X5 | Against the usual headers | its grounds don't sit where the standard 10-pin ARM Cortex debug header has them; the DSP563xx's usual debug (OnCE/JTAG) header has 14 pins, not 10 | inferred; documented (the DSP56303EVM manual, Table 3-6) |
| X6 | Reset state | in the controller's reset state SWDIO and JTDI are pulled up and SWCLK pulled down, which tells the lines apart on a powered unit | documented (ST) |

## Memory map

The STM32F10x's own fixed map, from ST's documents. Nothing outside the chip is mapped, and no firmware has been
read, so there are no addresses of the FX2000's program.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| M1 | `0x08000000`– | the on-chip flash (256 KB on an STM32F103RC) | documented (ST data sheet) |
| M2 | `0x1FFFF000`– | system memory: ST's factory boot loader, run when BOOT0 is high at reset | documented (ST data sheet, AN2606) |
| M3 | `0x1FFFF800`– | the option bytes, read protection among them | documented (PM0075) |
| M4 | `0x20000000`– | on-chip SRAM (48 KB on an STM32F103RC) | documented (ST data sheet) |
| M5 | `0x40000000`– | the peripherals | documented (ST data sheet) |
| M6 | `0x4002201C` | `FLASH_OBR`: bit 1 set means the flash is read-protected | documented (PM0075) |

## Sources

No schematic or service manual. The user manual for the specifications and panel; ST's data sheets and PM0075 for
the controller; the chips from photographs of one opened unit (details in [sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md)).
