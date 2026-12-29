# Behringer REV2496: hardware

From Behringer's schematics (the "Ultraverb Pro" sets, revisions B and D, late 2003), an owner's photos of a 1.2
unit and the 1.2 firmware. No unit examined here.

## I/O

All rows: documented (the user manual and the specification sheet), unless a row says otherwise.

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

From Behringer's schematics, with the control links from the 1.2 firmware. Analogue only around the codec; every effect is digital. Clock switching logic is left out.

```mermaid
flowchart LR
  ain(["analogue inputs L, R"]):::ext --> pre["input op-amps"]:::ana --> ad["codec A/D, CS4272"]:::conv --> dsp["DSP, ADSP-21161N"]:::dig
  din(["AES/EBU, optical, word clock in"]):::ext --> rx["receiver CS8416, clock PLL"]:::dig --> dsp
  dsp <--> mem["SDRAM, 1M x 32"]:::dig
  dsp --> da["codec D/A, CS4272"]:::conv --> out["output op-amps, mute"]:::ana --> aout(["analogue outputs L, R"]):::ext
  dsp --> tx["transmitter, CS8406"]:::dig --> dout(["AES/EBU, optical out"]):::ext
  ctl(["MIDI, keys, encoders, LCD, LEDs"]):::ext <-.-> cpu["controller, TA7S04"]:::dig
  fl["flash 512 KB, SDRAM 1M x 16"]:::dig <-.-> cpu
  cpu -.->|"boot, coefficients"| dsp
  cpu -.->|"setup over SPI"| rx & tx & ad
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

Read from the DSP program in the 1.2 firmware (a first pass: the insides of the effects are not yet analysed).

```mermaid
flowchart LR
  in["analogue and digital inputs"]:::dig --> up["2x upsample at 44.1/48"]:::dig --> r["input gain, routing matrix"]:::dig
  r --> a["engine A"]:::dig --> m["mix"]:::dig
  r --> b["engine B"]:::dig --> m
  a -->|"serial routings"| b
  m --> l["peak limiters"]:::dig --> d["dither, noise shaping"]:::dig --> dn["2x downsample at 44.1/48"]:::dig --> o["outputs"]:::dig
  a & b <--> ram["delay memory, half each"]:::dig
  c["controller: algorithm, coefficients"]:::dig -.-> r & a & b & m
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
| BB2 | Sample rate | the effects run at 88.2 or 96 kHz; at 44.1 and 48 kHz the DSP doubles the rate on the way in with a polyphase filter and halves it on the way out | digital, DSP | code; inferred |
| BB3 | Routing | six parallel and four serial arrangements, done as a matrix of gains, not as separate programs | digital, DSP | documented; code |
| BB4 | Engines | two, each running one of 14 algorithms on blocks of 16 samples | digital, DSP | documented; code |
| BB5 | Reverbs | V-Verb has its own routine; the halls, plate, ambience, gated and reverse reverbs share one, with different tables (Cathedral enters it at another point) | digital, DSP | code |
| BB6 | Other effects | one routine for both delays; one each for chorus/flanger, phaser, tremolo and compressor | digital, DSP | code |
| BB7 | Delay memory | the DSP's external SDRAM, half for each engine (about 5 seconds each at 96 kHz, shared by all its delay lines), moved by DMA | digital, DSP | code |
| BB8 | Limiters, dither | two peak limiters in the output stage, then dither and noise shaping to 24, 20 or 16 bits | digital, DSP | documented; code |
| BB9 | Modulation, filters | per algorithm, inside the engine; no separate LFO, filter or envelope chips | digital, DSP | code |
| BB10 | Control | the controller reads the panel and MIDI, drives the LCD, loads the DSP at start-up and computes its coefficients; the DSP smooths changes | digital, TA7S04 | code |
| BB11 | Conversion | 24-bit stereo codec; 44.1, 48 or 96 kHz internal, or from the digital input or word clock | converter | documented |
| BB12 | Bypass | done with gains and the codec's mute; no bypass relay is in the chip list | digital; analogue mute | code; inferred (no relay) |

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
| C1 | Triscend TA7S04 | controller: panel chain, LCD, MIDI, flash, audio chip setup, the DSP's boot and control | its logic registers at `0x10001000` | documented; code |
| C2 | ADSP-21161N | audio DSP, loaded at every start-up by the controller over a serial (SPI) link, then sent coefficients over the same link | — | documented (straps); code |
| C3 | SST 39SF040 | program, presets, combinations, settings | flash `0x00000`–`0x7FFFF` (map below) | documented |
| C4 | CS4272, CS8416, CS8406 | audio I/O, set up by the controller over SPI | — | documented; code; inferred (which select is which) |
| C5 | MCP809 | reset supervisor | — | documented |

The DEQ2496 V1 has the same controller but **two ADSP-21065L** DSPs, so the two units share a firmware platform, not
a board ([deq2496/hardware.md](https://wiki.jamtronix.com/deq2496/hardware/index.md)) [documented; reported].

## Memory map

Flash offsets as in Behringer's MIDI implementation, which numbers the 256-byte blocks [documented]; controller and
DSP addresses from the 1.2 firmware [code].

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | flash `0x00000`–`0x01FFF` | boot loader | documented; code (its strings) |
| M2 | flash `0x02000`–`0x5BFFF` | application (1.2 fills up to `0x4DFFF`): controller code, its data and the DSP programs, encrypted | documented; code |
| M3 | flash `0x5C000`–`0x5FFFF` | combinations | documented |
| M4 | flash `0x60000`–`0x67FFF` | presets | documented |
| M5 | flash `0x68000`–`0x69FFF` | temporary buffers | documented; code (two units' reads differ only in `0x68000`–`0x693FF`) |
| M6 | flash `0x6A000`–`0x7FFFF` | hardware configuration | documented |
| M7 | controller `0xC0000000` | SDRAM: the decrypted application runs from here | code |
| M8 | controller `0xD0000000` | flash | code |
| M9 | controller `0xD1010000`, `0xD1030000` | on-chip registers and SRAM | code |
| M10 | controller `0x10001000` | registers of the configurable logic: panel, LCD, SPI, DSP link | code |
| M11 | DSP program `0x40100` | main program, about 2,750 instructions | code |
| M12 | DSP data `0x50000`–`0x53FFF` | parameters, coefficients, DMA lists | code |
| M13 | DSP external `0x04000000` (1M words) | delay memory | code |

## Sources

Behringer's schematic sets "REV2496F Ultraverb Pro" rev B (analog I/O, digital I/O and MIDI, front panel) and
"REV2496 Ultraverb Pro" rev D (codec and clocks, DSP, controller and power), an owner's teardown photos, and Behringer's 1.2 firmware update,
disassembled (details in [sources.md](https://wiki.jamtronix.com/rev2496/sources/index.md)). There is no service manual.
