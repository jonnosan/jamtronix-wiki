# Korg electribe 2: hardware

All chip facts here are other people's; we have not opened a unit. Korg's 2.02 image was checked only for its header, first words and strings; the first words are ARM code, as an ARM926 would run ([boot-and-firmware.md](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#B6)).

## I/O

All rows: documented (electribe Owner's Manual, D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio Out L, R | out | 2 × 1/4" TS | analogue audio, mono each; balanced or not: not stated | L alone gives a mono mix |
| IO2 | Audio In | in | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | |
| IO3 | Headphones | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | |
| IO4 | MIDI IN | in | 3.5 mm TRS | MIDI | supplied cable to 5-pin DIN |
| IO5 | MIDI OUT | out | 3.5 mm TRS | MIDI | supplied cable to 5-pin DIN |
| IO6 | Sync In | in | 3.5 mm TRS | analogue clock pulse (or audio) | |
| IO7 | Sync Out | out | 3.5 mm TRS | analogue clock pulse | 5 V, 15 ms |
| IO8 | USB | in, out | USB micro-B | USB MIDI | does not power the unit (the documents list other power sources only); no USB audio described |
| IO9 | SD card | in, out | SD / SDHC slot | memory card | SDHC up to 32 GB |
| IO10 | DC 9V | in | DC barrel (9 V) | power | centre positive; supplied adaptor |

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

Analogue only at the sockets and converters; synthesis and effects are digital. We have opened no unit: the two processors are reported by others, and the converters and every link between chips are **inferred**.

```mermaid
flowchart LR
  ain(["Audio In"]):::ext --> ad["A/D, part not known"]:::conv --> dsp["Blackfin ADSP-BF523"]:::dig
  dsp --> da["D/A, part not known"]:::conv --> amp["output stages"]:::ana --> out(["Line out, headphones"]):::ext
  dsp <--> mem["DSP memory"]:::dig
  io(["pads, knobs, MIDI, USB, sync"]):::ext -.-> cpu["TI AM1802, ARM926"]:::dig
  sd(["SD card"]):::ext -.- cpu
  cpu -.-> dsp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound engine, stock firmware

As Korg's manuals describe one part. That the Blackfin runs it, and the ARM chip the sequencer, is inferred; the stock program has not been disassembled by us.

```mermaid
flowchart LR
  osc["oscillator or sample, or Audio In"]:::dig --> f["filter: LPF, HPF, BPF"]:::dig --> a["amp, level, pan"]:::dig --> ifx["insert effect"]:::dig --> mix["mix of 16 parts"]:::dig
  ifx -->|"MFX Send on"| mfx["master effect"]:::dig --> o["output"]:::dig
  mix --> o
  seq["sequencer, motion, groove"]:::dig -.-> osc
  mod["mod: EG or LFO"]:::dig -.-> osc & f & a & ifx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Whether a part sent to the master effect also stays in the dry mix is not drawn from a source.

### Logical: modified firmware

Three are published ([boot-and-firmware.md](https://wiki.jamtronix.com/electribe-2/boot-and-firmware/index.md#alternative-firmware-and-tools)); we have read none of them. [Hacktribe](https://github.com/bangcorrupt/hacktribe) patches the sampler's firmware and adds to sampling, oscillators and effects in the same chain (reported). [BLECH](https://github.com/KuhlerBuhler/kuhlers-gelumpe) adds a plugin system (reported). [Freetribe](https://github.com/bangcorrupt/freetribe) replaces the firmware, so its sound path is whatever its application builds:

```mermaid
flowchart LR
  app["Freetribe application"]:::dig -.-> dsp["DSP module loaded on the Blackfin"]:::dig --> o["output"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Sound source | built-in waveforms and samples by OSC type; Audio In can be a part's source; the sampler adds user samples | digital | documented |
| BD2 | Filter | low, high and band pass types with resonance and envelope amount | digital | documented |
| BD3 | Envelope and LFO | amp EG; a mod type routes an envelope or LFO to pitch, oscillator edit, filter, level, pan or insert effect | digital | documented |
| BD4 | Effects | one insert effect per part, one master effect per pattern | digital | documented |
| BD5 | Which chip | the Blackfin makes the sound | digital, ADSP-BF523 | inferred |
| BD6 | Conversion | parts not identified | converter | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Main CPU | Texas Instruments AM1802 (ARM926EJ-S) | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H2 | DSP | Analog Devices Blackfin ADSP-BF523 | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |
| H3 | Voices, parts | 24 voices, 16 parts, 250 patterns | documented |
| H4 | Storage | SD/SDHC card for patterns, audio export and updates | documented |
| H5 | Audio | stereo out (two 1/4" jacks, mono on L alone), headphones, an audio input | documented |
| H6 | Sync | SYNC IN / OUT (3.5 mm, 5 V pulses, 1 or 2 steps per pulse) | documented |
| H7 | Power | 9 V DC or six AA cells | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| P1 | TI AM1802 | main CPU | on-chip RAM at `0x80000000` (the secondary boot loader runs there); DDR at `0xC0000000` (the application) | reported ([Hacktribe Debrick](https://github.com/bangcorrupt/hacktribe/wiki/Debrick)) |
| P2 | ADSP-BF523 | DSP | — | reported ([bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)) |

## Memory map

No map of our own. The open replacement firmware [bangcorrupt/freetribe](https://github.com/bangcorrupt/freetribe)
and the [Hacktribe wiki](https://github.com/bangcorrupt/hacktribe/wiki) carry the board support and memory layout;
the secondary boot loader runs in on-chip RAM at `0x80000000` and the application in DDR at `0xC0000000`, where JTAG recovery loads it (reported).

## Sources

No schematic or service manual is public that we found. The facts are from the projects linked above
([sources.md](https://wiki.jamtronix.com/electribe-2/sources/index.md)).
