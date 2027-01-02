# Behringer DEQ1024: hardware

One unit was opened on 2 Jan 2027 and both boards photographed. The chips below were read directly off the parts
(the controller's label was lifted to read its marking). The unit has two boards: a **UI / fader board** behind the
front panel, and a **main I/O + processing board** (marked `P0220 / PCB025830 REV G`) behind the rear panel; a
20-way ribbon joins them. Part details come from the chip makers' documents.

## I/O

All rows: documented (the user manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Analogue inputs L, R (XLR) | in | 2 × XLR | mono balanced each | about 22 kΩ; MAX LEVEL switch +12 or +22 dBu |
| IO2 | Analogue inputs L, R (jack) | in | 2 × 1/4" TRS | mono balanced each | the same channels as the XLRs |
| IO3 | Analogue outputs L, R (XLR) | out | 2 × XLR | mono balanced each | about 100 Ω; MAX LEVEL switch +12 or +22 dBu |
| IO4 | Analogue outputs L, R (jack) | out | 2 × 1/4" TRS | mono balanced each | the same channels as the XLRs |
| IO5 | Digital in AES/EBU | in | XLR | stereo AES/EBU | 110 Ω, transformer-balanced |
| IO6 | Digital in S/PDIF | in | RCA | stereo S/PDIF | not usable with the AES/EBU input at once |
| IO7 | Digital out AES/EBU | out | XLR | stereo AES/EBU | 110 Ω, transformer-balanced |
| IO8 | Digital out S/PDIF | out | RCA | stereo S/PDIF | |
| IO9 | Mains | in | IEC | mains power | 85–250 V auto-ranging, about 10 W |

There is **no MIDI port and no data port**: the only digital connections are the AES/EBU and S/PDIF audio ports
[documented]. Audio is 44.1, 48 or 96 kHz; a relay gives a hard bypass when the power is off [documented].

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

The board is analogue around the converters and digital from there in. The DSP, the digital receiver and the
controller were read on the unit; the codec, the digital-out transmitter and the exact signal routing are inferred.

```mermaid
flowchart LR
  ai(["analogue in"]):::ext --> ab["input buffers, level switch"]:::ana --> ad["codec A/D, CS4271?"]:::conv --> dsp["DSP, DSP56364"]:::dig
  di(["AES/EBU, S/PDIF in"]):::ext --> rx["digital receiver, CS8416"]:::dig --> dsp
  dsp --> da["codec D/A, CS4271?"]:::conv --> ob["output buffers"]:::ana --> rl["bypass relay"]:::ana --> ao(["analogue out"]):::ext
  dsp --> tx["digital transmitter"]:::dig --> do(["AES/EBU, S/PDIF out"]):::ext
  ai -->|"hard bypass"| rl
  mcu["controller, PIC18LF6621"]:::dig -.->|"boots + controls"| dsp
  mcu -.-> rx
  panel(["faders, switches, LEDs"]):::ext -.-> mcu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The program has not been read. This is what the manual describes: one curve, shared by both channels, with the
dynamics and filters around it.

```mermaid
flowchart LR
  in["input"]:::dig --> lc["low / high cut"]:::dig --> eq["31-band graphic EQ, one curve"]:::dig --> dyn["gate, limiter"]:::dig --> img["stereo image, gain"]:::dig --> o["output"]:::dig
  fb["feedback destroyer"]:::dig -.->|"notches"| eq
  pn["pink-noise generator"]:::dig -.-> o
  ui["faders, switches"]:::dig -.-> eq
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
| BB1 | Sound source | none for the music path; a built-in pink-noise generator | digital, DSP | documented |
| BB2 | Equaliser | 31 ISO 1/3-octave bands on one curve, shared by both channels; a TRUE CURVE mode corrects band interaction | digital, DSP | documented |
| BB3 | Feedback destroyer | up to 10 automatic notch filters per channel; not available at 96 kHz | digital, DSP | documented |
| BB4 | Dynamics | a gate and a limiter, with low- and high-cut filters | digital, DSP | documented |
| BB5 | Bypass | a relay joins input to output on BYPASS and on power failure | analogue | documented; inferred (the wiring) |
| BB6 | Conversion | 24-bit, 96 kHz; analogue ADC/DAC by a codec, digital in by a receiver | converter | documented; inferred (which chips) |
| BB7 | Processor | one DSP56364 for audio, loaded and controlled by a PIC18 controller | digital | measured 2 Jan 2027 |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controller | Microchip **PIC18LF6621-I/PT**, marked `MICROCHIP / PIC18LF6621 -I/PT / 0627400`: 8-bit PIC18, 64 KB flash, 3936 bytes RAM, 1024 bytes data EEPROM, 64-lead TQFP; `LF` = wide-/low-voltage part | measured 2 Jan 2027 (the marking); documented ([PIC18F6621 family datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/39609b.pdf): what the part is) |
| H2 | DSP | Freescale/Motorola **DSP56364**, marked `DSPB56364AF100 / J25D / QCC1130`: a 24-bit DSP563xx part, 100 MHz, in a TQFP; ROM-less for the application, loaded at reset by the controller | measured 2 Jan 2027 (the marking); documented ([DSP56364 product page](https://www.nxp.com/products/DSP56364): the family and what the part number means) |
| H3 | Program memory | the controller's internal flash holds the PIC application and the DSP boot image; the DSP has no on-chip program flash and runs from its internal RAM after the load | measured 2 Jan 2027 (no separate boot chip seen); documented (the DSP is ROM-less); inferred (the DSP image is in the PIC flash) |
| H4 | Converters | 24-bit, 96 kHz; an analogue ADC/DAC codec (a Cirrus Logic CS4271 was glimpsed, not confirmed) and a digital-out transmitter | documented (24-bit / 96 kHz); reported (the CS4271 glimpse); inferred (the transmitter) |
| H5 | Digital receiver | Cirrus Logic **CS8416**, read off a 28-lead part by the DSP: a digital audio interface receiver (S/PDIF and AES3 in, up to 192 kHz) | measured 2 Jan 2027 |
| H6 | Audio I/O | two balanced inputs and two outputs, each a combined XLR and ¼" TRS jack; AES/EBU and S/PDIF digital in and out; rear MAX LEVEL switches +12 / +22 dBu | documented |
| H7 | Bypass | relay hard bypass, on BYPASS and when the power fails | documented |
| H8 | Display and panel | 31 × 45 mm faders each with an LED, a 12-LED input/output meter, status LEDs; no alphanumeric screen | documented |
| H9 | Controls | 31 faders and the section switches and knobs (see [menu-map.md](https://wiki.jamtronix.com/deq1024/menu-map/index.md)); POWER / STANDBY | documented |
| H10 | MIDI | none | documented |
| H11 | Power | internal mains supply, 85–250 V auto-ranging, about 10 W, fuse T 1 A H | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | IC9: PIC18LF6621 | controller: boots and controls the DSP, scans the faders and switches, drives the LEDs | — | measured 2 Jan 2027 |
| C2 | DSP56364 | the audio DSP; ROM-less, loaded by the controller | — | measured 2 Jan 2027 |
| C3 | CS8416 | digital audio interface receiver (S/PDIF, AES3 in) | — | measured 2 Jan 2027 |
| C4 | codec (CS4271?) | analogue ADC and DAC; glimpsed in the analogue section, not confirmed | — | reported (the glimpse); inferred (that a codec must exist) |
| C5 | digital transmitter | the AES/EBU and S/PDIF outputs need a transmitter (a CS8406-class part); not located | — | inferred |
| C6 | Cypress CY22xxx | a clock / PLL for the sample clocks | — | measured 2 Jan 2027 |
| C7 | a 74-series CMOS logic SOIC near the DSP | glue logic on the DSP bus | — | measured 2 Jan 2027 |
| C8 | small Microchip SSOP parts by the controller | support logic (fader / switch scan, LED drive); not identified | — | measured 2 Jan 2027 |

No serial flash or EPROM is present by the DSP, and the one 8-pin part near it is in the power section, not memory
[measured 2 Jan 2027]: the DSP has no boot chip of its own. The codec, the transmitter and the exact signal routing
were not confirmed on the unit.

## Memory map

No firmware has been read and no schematic found, so only the processors' own, fixed maps are known, and nothing
outside the chips is mapped. No hex addresses are given here because none has been verified on this unit.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | PIC18LF6621 program flash | 64 KB: the PIC application (V1.7a) and, inferred, the DSP boot image | measured 2 Jan 2027 (the part and its size); inferred (the DSP image is here) |
| A2 | PIC18LF6621 data EEPROM | 1 KB: the unit's stored settings are the likely user of it | documented (the part has 1 KB EEPROM); inferred (what it holds) |
| A3 | DSP56364 internal memory | the DSP563xx Harvard spaces (separate program, X- and Y-data), on-chip RAM, with the peripheral registers at the top of X-data; loaded at reset | documented ([DSP56364 product page](https://www.nxp.com/products/DSP56364) and the DSP563xx family manual); not mapped to addresses here |
| A4 | board-external | not known: no firmware read, no schematic | — |

## Sources

The chip markings read off one unit (2 Jan 2027), the [PIC18F6621 family datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/39609b.pdf),
the [DSP56364 product page](https://www.nxp.com/products/DSP56364), Cirrus Logic's CS8416 and CS4271 datasheets, and
Behringer's user manual ([sources.md](https://wiki.jamtronix.com/deq1024/sources/index.md)).
