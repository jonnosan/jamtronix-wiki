# Strymon BigSky: hardware

No unit has been opened and no service document, schematic or board photo has been found. This page is the
maker's specifications.

## I/O

All rows: documented (BigSky user manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | LEFT IN | in | 1/4" | mono (balanced/unbalanced not stated) | Use for mono. 1 MΩ, max +8 dBu |
| IO2 | RIGHT IN | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ, max +8 dBu |
| IO3 | LEFT OUT | out | 1/4" | mono (balanced/unbalanced not stated) | Use alone for mono out. 100 Ω |
| IO4 | RIGHT OUT | out | 1/4" | mono (balanced/unbalanced not stated) | 100 Ω |
| IO5 | EXP | in | 1/4" TRS | expression pedal or footswitch | Tap or MultiSwitch |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO7 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO8 | 9VDC | in | DC barrel (9 V) | DC power | Centre negative, at least 300 mA |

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

The dry signal stays analogue; the reverb is made in one SHARC between the converters. The digital parts are as read on a board (measured 31 Dec 2026); the order of the analogue stages is inferred.

```mermaid
flowchart LR
  i(["LEFT IN, RIGHT IN"]):::ext --> pre["input buffers"]:::ana --> ad["A/D, 24-bit 96 kHz"]:::conv --> dsp["SHARC DSP"]:::dig --> da["D/A, 24-bit 96 kHz"]:::conv --> sum["mix, boost, output"]:::ana --> o(["LEFT OUT, RIGHT OUT"]):::ext
  pre -->|"dry"| sum
  ctl(["knobs, footswitches, EXP, MIDI"]):::ext -.-> dsp
  ctl -.->|"bypass"| rel["true-bypass relays"]:::ana
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the SHARC, stock firmware

The program has not been read, so the reverb is one box. The controls around it are the manual's; where each acts is inferred.

```mermaid
flowchart LR
  in["input"]:::dig --> pd["pre-delay, up to 1.5 s"]:::dig --> rv["one of 12 reverb machines, program not read"]:::dig --> t["tone and level controls"]:::dig --> o["wet, to the D/A"]:::conv
  m["MOD, expression, MIDI"]:::dig -.-> rv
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
| BB2 | Dry path | never converted; relay true bypass or analogue buffered bypass, with trails only in buffered | analogue | documented |
| BB3 | Reverb | 12 machines with pre-delay, decay and modulation | digital, SHARC | documented (the controls); inferred (the chip that runs each) |
| BB4 | Filters | tone controls; a CAB FILTER switch gives a speaker-like response, made in a part not stated | not known | documented |
| BB5 | Envelopes, LFO, drive | not described as separate blocks; each machine's program is unread | digital | inferred |
| BB6 | Mix and boost | dry and wet summed, with up to 3 dB of analogue boost or cut; a KILL setting mutes the dry signal | analogue | documented (the boost and the dry path); inferred (the summing) |
| BB7 | Conversion | 24-bit, 96 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | DSP | an Analog Devices **SHARC ADSP-21369** (marked ADSP-21369 KSWZ-5A, a 208-lead LQFP; the 2136x family), quoted by Strymon as 366 MHz and 2.4 GFLOPS peak ([product page](https://www.strymon.net/product/bigsky/), [Strymon: DSP anyway](https://www.strymon.net/dsp-anyway/)) | measured 31 Dec 2026 (the part); documented (speed) |
| H2 | Converters | 24-bit, 96 kHz A/D and D/A | documented |
| H3 | Dry path | analogue, never converted; global choice of relay true bypass or analogue buffered bypass | documented |
| H4 | Audio I/O | two high-impedance inputs (1 MΩ), two outputs (100 Ω), maximum input +8 dBu, S/N 115 dB | documented |
| H5 | Other jacks | EXP (TRS: expression pedal or footswitch), MIDI IN and OUT (5-pin DIN), CAB FILTER switch | documented |
| H6 | Power | 9 V DC centre negative, at least 300 mA | documented |
| H7 | Platform | the TimeLine and Mobius are built on the same SHARC platform and share the updater, the boot-loader protocol and the preset message format | reported (Strymon support pages); code ([strymon/spl](https://github.com/strymon/spl)) |
| H8 | Not the MX | the BigSky MX (2023) replaced the SHARC with an 800 MHz tri-core ARM processor ([Guitar World](https://www.guitarworld.com/news/strymon-bigsky-mx-reverb-pedal)); nothing on this page applies to it | reported |

## Chips

As read on one board, Damage Control X110-0020 Rev F (measured 31 Dec 2026).

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| CH1 | Analog Devices ADSP-21369KSWZ-5A, 208-lead LQFP | the SHARC DSP: the whole program, audio and control ([H1](#H1)); reset is pin 202 | — | measured 31 Dec 2026 |
| CH2 | Alliance AS4C16M16SA-6TCN SDRAM, 256 Mbit (16 M × 16), U12 | working memory the program runs from after boot; holds no firmware | — | measured 31 Dec 2026; inferred (its use) |
| CH3 | 8-pin SOIC at U4, beside the DSP, part not read | very likely the SPI boot flash that holds the firmware banks: the ADSP-2136x has no flash of its own and usually boots from SPI | — | measured 31 Dec 2026 (position); inferred (role) |
| CH4 | 6N138 optocoupler, U6 | MIDI IN | — | measured 31 Dec 2026 |
| CH5 | AD5207 digital potentiometers, U22, U23 | analogue side, under digital control | — | measured 31 Dec 2026; inferred (use) |
| CH6 | unpopulated 14-pin 0.1-inch header, H1/S1, beside the DSP | the Analog Devices JTAG emulator header (its layout) | — | measured 31 Dec 2026 (header); inferred (JTAG) |

## Memory map

Not known: no image has been unpacked.

## Sources

The product page, Strymon's DSP article and the user manual's specifications page; see [sources.md](https://wiki.jamtronix.com/bigsky/sources/index.md).
