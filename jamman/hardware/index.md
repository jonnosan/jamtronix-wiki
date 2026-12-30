# Lexicon JamMan: hardware

The connectors and specifications are from the [user guide](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lexicon_jamman_manual.pdf);
the chips from the service manual's diagnostics as [Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)
restates them. No schematic was seen.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | 1/4" jacks | two mono unbalanced inputs; one marked for mono use; −30 dBu minimum; 50 kΩ in stereo, 25 kΩ in mono | documented |
| IO2 | Outputs L, R | out | 1/4" jacks | two mono unbalanced outputs, 60 Ω, −2 dBu nominal; one is marked for mono and headphones; muted at power on and off | documented |
| IO3 | Footswitch: RESET/BYPASS and TAP | in | 1/4" TRS | two momentary switches on tip and ring; a dual footswitch was included | documented |
| IO4 | Footswitch: FUNCTION and SELECT | in | 1/4" TRS | the same, optional | documented |
| IO5 | MIDI In, MIDI Out | in; out | 5-pin DIN | MIDI; Out echoes In except clock | documented |
| IO6 | Power | in | adapter jack | 9 V AC, 1 A, from a Lexicon wall transformer | AC, so no polarity (documented) |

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

Analogue to the converters, digital between them. The converter parts are not known.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> adc["16-bit ADC, 31.25 kHz"]:::conv --> lexi["Lexichip with WCS"]:::dig
  dram["4 ZIP DRAMs U20-U23"]:::dig --> lexi
  lexi --> dac["16-bit DAC"]:::conv --> mix["dry / wet mix, output"]:::ana --> outs([Outputs L, R]):::ext
  ins --> mix
  panel([knobs, keys, footswitches, MIDI]):::ext -.-> z80["Z80; ROM; SRAM"]:::dig
  z80 -.-> lexi
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Lexichip, stock firmware

```mermaid
flowchart LR
  in["input"]:::conv --> rec["record, layer, replace into DRAM"]:::dig --> play["play forward or back; echo with feedback"]:::dig --> out["output"]:::conv
  tempo["tap or MIDI clock"]:::dig -.-> play
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. A 1997 plan by the author is described in [boot-and-firmware.md](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#U2).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Echo | tap-tempo delay, the echo divided by 2, 3 or 4, feedback 1–16 | digital (Lexichip) | documented |
| K2 | Sample | one sample, forward or reverse, started by tap or by the input passing a threshold | digital | documented |
| K3 | Loop | up to eight loops sharing the memory; punch-in or phrased (acts at the loop boundary); layer, replace, mute, fade | digital | documented |
| K4 | Converters | 16-bit linear PCM at 31.25 kHz; wet path 20 Hz–15 kHz | converter | documented |
| K5 | Dry path | analogue, 20 Hz–20 kHz | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Zilog Z80 (Z80 code, interrupt mode 1 set at reset); clock not found | code; reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| P2 | Audio processor | Lexicon Lexichip with a writable control store (WCS); the same processor as Lexicon's reverbs of the time | reported ([diagnostics](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html), [upgrades](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |
| P3 | Audio memory | four ZIP DRAMs: 8 s as shipped, 32 s with four 1 M × 4 parts | documented |
| P4 | Display | one numeric digit pair (0–16) with a decimal point and + and − signs, and mode LEDs | documented |
| P5 | Nonvolatile memory | none | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 | host CPU; runs the diagnostics | — | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| H2 | Lexichip | audio processor; four registers give the Z80 its path to the DRAM over the digital audio bus; it runs its own microcode for the DRAM test | — | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| H3 | DRAM U20–U23 | audio memory, ZIP packages in sockets; 1 M × 4 parts named in the guide (Motorola MCM54400AZ, Hitachi HM514400AZP, NEC 424400, Fujitsu MB814400, Mitsubishi M5M44400L, Micron MT4C4001JZ); the copied diagnostics call the stock parts 4464 type | — | documented (upgrade parts); reported (the rest) |
| H4 | ROM, SRAM, WCS | tested by diagnostics items 5, 2 and 3; parts not named | — | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| H5 | serial chip, 8251-type USART | MIDI in and out | I/O 0xE000 data, 0xE001 control and status | code; inferred (8251-type, from its reset sequence: 00 00 00, 40, then mode 4E and command 27) |

## Memory map

From the one image read (code).

| ID | Range | What | Tag |
|---|---|---|---|
| M1 | 0x0000–0x7FFF | program ROM, 32 KB; the image is used to its last byte | code |
| M2 | 0xE000–0xFFFF | RAM: the MIDI receive ring buffer at 0xE000, parser state at 0xE250–0xE25B (the unit's channel at 0xE25B), the stack from 0xFFFF | code |
| M3 | 0x0038 | the mode-1 interrupt: jumps to 0x0DA8 | code |
| M4 | 0x0066 | the NMI: jumps through a RAM vector at 0xE20F | code |
| M5 | I/O 0xE000, 0xE001 | the USART ([H5](#H5)); the control byte written last is kept at RAM 0xE211 | code |

## Sources

The user guide and the service manual's diagnostics as owners restate them. Full list in [sources.md](https://wiki.jamtronix.com/jamman/sources/index.md).
