# Behringer REV2496: hardware

From Behringer's schematics (the "Ultraverb Pro" sets, revisions B and D, late 2003) and an owner's photos of a 1.2
unit. No unit examined here.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Analog inputs (XLR) | in | 2 × XLR | mono balanced each | About 22 kΩ, max +16 dBu |
| IO2 | Analog inputs (jack) | in | 2 × 1/4" TRS | mono balanced each | |
| IO3 | Analog outputs (XLR) | out | 2 × XLR | mono balanced each | About 100 Ω, max +16 dBu |
| IO4 | Analog outputs (jack) | out | 2 × 1/4" TRS | mono balanced each | |
| IO5 | AES/EBU in | in | XLR | digital stereo (AES/EBU or S/PDIF) | |
| IO6 | AES/EBU out | out | XLR | digital stereo (AES/EBU or S/PDIF) | |
| IO7 | Optical in | in | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO8 | Optical out | out | TOSLINK | digital stereo (AES/EBU or S/PDIF) | |
| IO9 | WORDCLOCK | in | BNC | clock | High impedance, not terminated |
| IO10 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO11 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO12 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO13 | Mains | in | IEC | mains power | 100–240 V |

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

From Behringer's schematics. Analogue only around the codec; every effect is digital. The clock switching logic between the digital audio chips and the DSP is left out.

```mermaid
flowchart LR
  ain(["analog inputs L, R"]):::ext --> pre["input op-amps"]:::ana --> ad["codec A/D, CS4272"]:::conv --> dsp["DSP, ADSP-21161N"]:::dig
  din(["AES/EBU, optical in"]):::ext --> rx["receiver, CS8416"]:::dig --> dsp
  wc(["WORDCLOCK"]):::ext -.-> pll["PLL, 74HCT4046"]:::dig -.-> dsp
  dsp <--> mem["SDRAM, 1M x 32"]:::dig
  dsp --> da["codec D/A, CS4272"]:::conv --> out["output op-amps, mute"]:::ana --> aout(["analog outputs L, R"]):::ext
  dsp --> tx["transmitter, CS8406"]:::dig --> dout(["AES/EBU, optical out"]):::ext
  ctl(["MIDI, keys, encoders"]):::ext -.-> cpu["controller, TA7S04"]:::dig
  fl["flash, 512 KB"]:::dig -.-> cpu
  cpu <-.-> cram["SDRAM, 1M x 16"]:::dig
  cpu -.-> lcd["LCD, LEDs"]:::dig
  cpu -.->|"boot, parameters"| dsp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The DSP program has not been read. This is the structure the user manual describes: two engines, ten routings, a limiter after each engine.

```mermaid
flowchart LR
  in["analogue or digital input"]:::dig --> r["routing: 6 parallel, 4 serial"]:::dig
  r --> a["engine A: one of 14 algorithms"]:::dig --> la["limiter A"]:::dig --> o["outputs"]:::dig
  r --> b["engine B: one of 14 algorithms"]:::dig --> lb["limiter B"]:::dig --> o
  a -.->|"serial routings"| b
  p["panel, NRPN, tap tempo"]:::dig -.-> a & b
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
| BB1 | Sound source | none: it processes its inputs | digital | documented |
| BB2 | Reverbs | V-Verb, three halls and rooms, plate, ambience, gated, reverse | digital, DSP | documented |
| BB3 | Other effects | delay, crossover delay, chorus/flanger, phaser, tremolo, compressor | digital, DSP | documented |
| BB4 | Routing | six parallel and four serial arrangements of the two engines | digital, DSP | documented |
| BB5 | Limiters | one after each engine, always on | digital, DSP | documented |
| BB6 | Control | the controller reads the panel and MIDI, drives the LCD and boots and steers the DSP | digital, TA7S04 | documented; inferred (the DSP boot); reported |
| BB7 | Conversion | 24-bit stereo codec; 44.1, 48 or 96 kHz internal, or from the digital input or word clock | converter | documented |
| BB8 | Bypass | dry signal through, or outputs muted when the mix is external; no bypass relay is in the chip list | digital; analogue mute | documented; inferred (no relay) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | one Analog Devices **ADSP-21161N** SHARC (32-bit floating point), 100 MHz grade, BGA | documented (schematic); reported (marking `ADSP-21161NKCA-100`, [owner's photos](https://sgerasimuk.blogspot.com/2022/11/behringer-v-verb-pro-rev2496-rev-12.html)) |
| H2 | Controller | **Triscend TA7S04** (the A7S family: an ARM7TDMI core with configurable logic), 208-pin QFP | documented (schematic); reported (marking `TA7S04-60QC`) |
| H3 | Program flash | SST **39SF040**, 512 KB, 5 V, in a DIP-32 socket; a 1.2 unit's carries a paper label "REV2496 Ver1.2" | documented; reported |
| H4 | RAM | three 1M × 16 SDRAMs: two as the DSP's 32-bit bank, one for the controller | documented |
| H5 | Converters | one Cirrus Logic **CS4272** stereo codec, 24-bit, up to 96 kHz | documented (schematic) |
| H6 | Digital I/O | Cirrus **CS8416** receiver (XLR or optical in) and **CS8406** transmitter (XLR and optical out); AES/EBU or S/PDIF chosen in SETUP; BNC word clock in, locked by a 74HCT4046 PLL | documented |
| H7 | Clocks | 24.576 and 22.5792 MHz audio crystals; one 25 MHz oscillator drives both the DSP and the controller | documented |
| H8 | Display | 128 × 64 graphic LCD, two controller halves (left and right); contrast from a 4-bit resistor DAC | documented; reported (controller type, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| H9 | Panel | 12 keys, four push encoders, one large encoder, 32 LEDs, read and driven over one serial chain (three 74HC165, four 74HC595) | documented |
| H10 | MIDI | DIN in (H11L1 opto), out and thru, on the controller's UART | documented; reported (UART, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| H11 | Power | internal switch-mode supply feeding the DSP board on a 7-pin header: ±15 V, +5 V, +3.3 V, and a raw feed for a 7805; LM317 regulators make the DSP and controller core rails | documented; inferred (the core voltages, from the resistor values) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Triscend TA7S04 | controller: panel chain, LCD, MIDI, flash, the DSP's boot and control | — | documented |
| C2 | ADSP-21161N | audio DSP; its boot pins are strapped for booting from the controller over SPI | — | documented (straps); inferred (SPI-slave boot from them); reported ([joelanders/reflecticon](https://github.com/joelanders/reflecticon): the controller boots the DSP over the host link) |
| C3 | SST 39SF040 | program, presets, combinations, settings | flash `0x00000`–`0x7FFFF` (map below) | documented |
| C4 | CS4272, CS8416, CS8406 | audio I/O | — | documented |
| C5 | MCP809 | reset supervisor | — | documented |

The DEQ2496 V1 has the same controller but **two ADSP-21065L** DSPs, so the two units share a firmware platform, not
a board ([deq2496/hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md)) [documented; reported].

## Memory map

Only the flash is mapped: Behringer's MIDI implementation numbers its 256-byte blocks [documented]; the update file
fills the application area up to `0x4DFFF` [code].

| ID | Flash range | Contents | Tag |
|---|---|---|---|
| M1 | `0x00000`–`0x01FFF` | boot loader | documented; code (its strings) |
| M2 | `0x02000`–`0x5BFFF` | application (1.2 fills `0x02000`–`0x4DFFF`), with the DSP's program inside it | documented; code; reported (the DSP program, [joelanders/reflecticon](https://github.com/joelanders/reflecticon)) |
| M3 | `0x5C000`–`0x5FFFF` | combinations | documented |
| M4 | `0x60000`–`0x67FFF` | presets | documented |
| M5 | `0x68000`–`0x69FFF` | temporary buffers | documented; code (two units' reads differ only in `0x68000`–`0x693FF`) |
| M6 | `0x6A000`–`0x7FFFF` | hardware configuration | documented |

## Sources

Behringer's schematic sets "REV2496F Ultraverb Pro" rev B (analog I/O, digital I/O and MIDI, front panel) and
"REV2496 Ultraverb Pro" rev D (codec and clocks, DSP, controller and power), and an owner's teardown photos (details in
[sources.md](https://wiki.jamtronix.com/rev2496/sources/index.md)). There is no service manual.
