# Behringer Modulizer Pro DSP1224P: hardware

No service manual, schematic or board photo was used here. Connectors and specifications are from the
[specification sheet](https://archive.org/details/manualsbase-id-119784); the controller, the DSP and the memory map
are read from the public image (code), whose uploader's note in the Internet Archive's
[firmware collection](https://archive.org/details/vintage-synth-firmware-collection) names the same parts and the
EPROM type.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" TRS | servo-balanced, RF-filtered; 60 kΩ balanced, 30 kΩ unbalanced; −10 dBV to +4 dBu; +16 dBu maximum at +4 | documented |
| IO2 | Outputs L, R | out | XLR and 1/4" TRS | servo-balanced; 60 Ω balanced | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | documented |
| IO4 | Mains | in | IEC socket | 100–120 or 200–240 V AC by model, 15 W maximum | documented |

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

The controller and DSP as read from the code; the converters are not named.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> pre["servo-balanced input"]:::ana --> adc["24-bit sigma-delta ADC"]:::conv
  adc --> dsp["TMS57002 DSP, 46.875 kHz"]:::dig --> dac["24-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  panel([keys, jog wheel, MIDI]):::ext -.-> mcu["8032 controller"]:::dig
  rom["HT27C512 EPROM, 64 KB"]:::dig -.-> mcu
  mcu -.-> dsp
  mcu -.-> ee["1 KB I²C EEPROM"]:::dig
  mcu -.-> led["2½-digit LED display, meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

As the DSP1200P's manual describes its processing (documented for the DSP1200P; inferred here).

```mermaid
flowchart LR
  in["input L, R"]:::conv --> fx["one of 24 effects: variation, edit A–D"]:::dig --> eq["EQ low, EQ high"]:::dig --> mix["mix: internal, or 100 % wet for external"]:::dig --> out["output L, R"]:::conv
  lfo["LFO, or a fixed position by CC"]:::dig -.-> fx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known for this model. The DSP1000P's custom DSP programs suit the same DSP and load path; its 8051 side would need re-basing ([F5](https://wiki.jamtronix.com/dsp1224p/index.md#F5)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Effects | 24, among them phasers, exciter, auto filters, flangers, chorus, stereo imager, 3D, denoiser, ambience, voice canceller, compressor, expander, gate, ring modulator, lo-fi, distortion, guitar amp and speaker, super bass, resonator | digital | documented |
| K2 | Mix | internal (0–100 %) or external (100 % wet, IN/OUT mutes) | digital | documented (DSP1200P); inferred (DSP1224P) |
| K3 | Converters | 24-bit sigma-delta, 64/128× oversampling, 46.875 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | an Intel 8032 (8051 family), 12 MHz by its 31,250-baud set-up; no external RAM | code; reported (the part name) |
| P2 | DSP | a TI TMS57002, a 24-bit DSP: its host protocol and program format | code; documented (24-bit) |
| P3 | Program memory | an HT27C512-70 one-time-programmable EPROM (64 KB), the 32 KB program stored twice, data bits 3 and 4 crossed | code; reported (the chip) |
| P4 | Preset memory | 100 user presets (documented) and the global settings, in a 1 KB I²C EEPROM, the only writable store (code) | documented; code |
| P5 | Display | 2½-digit LED display; eight-segment meters | documented |
| P6 | Audio | 20 Hz–20 kHz +0/−3 dB; noise over 94 dB unweighted; THD 0.0075 % | documented |
| P7 | Size, weight | 1U, 190.5 mm deep; about 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel 8032 | panel, MIDI, presets, DSP loading | internal RAM `0x00`–`0xFF` | code; reported (the name) |
| H2 | TI TMS57002 | the effects | command port EXTMEM `0x20` | code |
| H3 | HT27C512-70 OTP EPROM | the program, twice | CODE `0x0000`–`0x7FFF` | code; reported (the chip) |
| H4 | I²C EEPROM, 1 KB | presets and settings | not in the CPU's address space | code |

## Memory map

The controller's spaces, read from the code. Every `MOVX` reaches I/O, never RAM.

| ID | Space | Range | What | Tag |
|---|---|---|---|---|
| A1 | CODE | `0x0000`–`0x002B` | the 8051 vectors ([J4](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#J4)) | code |
| A2 | CODE | `0x002C`–about `0x6580` | 8051 code and tables; the preset defaults about `0x0B00`–`0x0D90` | code |
| A3 | CODE | `0x244A`–`0x24C1` | the effect table: 24 records of 5 bytes, coefficient image, word count (0 = 256), program | code |
| A7 | CODE | `0x2512`–`0x32DB` | the programs' coefficient images | code |
| A8 | CODE | `0x65D4`–`0x7BFF` | the TMS57002 programs: eight for effects, then three short ones ([DSP programs](#dsp-programs)) | code |
| A4 | CODE | `0x7C00`–`0x7FFF` | tables | code |
| A5 | EXTMEM | `0x20` | the DSP command port; reset writes `0x7F` | code |
| A6 | EEPROM | `0x000`–`0x3FF` | presets and globals | code |

## DSP programs

Loaded by the controller over the host port with the TMS57002's own commands, by the same routines as on the
DSP1000P (from `0x1CA6`): `0x66` loads a program (three-byte words), `0x62` coefficients (four-byte words), `0x6F`
ends a load, `0xEA` and `0xFE` set up writes and reads. The rate and the 256-instruction budget are the DSP1000P's.

The effect table at `0x244A`, read by the loader at `0x24C2`, gives each effect its program. Programs are stored at their real
length after the status words ST0 and ST1, and every word disassembles. What each does is read from the instructions, not heard
on a unit. The effect names are the DSP1200P manual's (documented there; inferred for this unit, and borne out by D2, D6 and D7,
whose twins in the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#dsp-programs) serve effects of the same names).

| ID | At | Instructions | Coefficients | Effects | What it does | Tag |
|---|---|---|---|---|---|---|
| D1 | `0x65D4` | 241 | `0x3191` | 19 Vintager | makes noise and randomly timed clicks, filters them and adds them to the signal | code |
| D2 | `0x68AD` | 252 | `0x3070` | 15 Comp./Limiter, 16 Expander, 18 Ring Modulator, 24 Resonator | a level detector and a polynomial gain curve; an oscillator; two swept delay taps with feedback | code |
| D3 | `0x6BA7` | 122 | `0x2D23` | 22 Guitar Speaker | **a 64-tap FIR filter for each side**, then filters in series; the coefficient image holds three sets of 64 taps, for three speaker types | code |
| D4 | `0x6D1B` | 195 | `0x2A0E` | 21 Guitar Combo | two wave shapers with filters between, then one 64-tap FIR with two sets of taps, whose responses are those of D3's first two | code |
| D5 | `0x6F6A` | 251 | `0x2879` | 20 Tube Distortion, 23 Super Bass | D4's pair of wave shapers, once for each side, without the FIR | code |
| D6 | `0x7261` | 256 | `0x274C` | 10 Stereo Imager, 11 3D Space Maker, 12 Denoiser, 13 Ultra Ambience, 14 Voice Canceler, 17 Noise Gate | 15 delay taps a side, crossover filters and a gate with a hold time | code |
| D7 | `0x7567` | 244 | `0x25A9` | 7 Jetstream Flanger, 8 Spatial Flanger, 9 Ultra Chorus | eight swept voices reading one delay line | code |
| D8 | `0x7849` | 256 | `0x2512` | 1 Ultra Phaser, 2 Spatial Phaser, 3 Harmonic Exciter, 4–6 auto filters | for each side two second-order filters, then **eight all-pass stages sharing one coefficient**, with a mix tap after each | code |
| D9 | `0x7B4F` | 8 | — | — | holds an incoming dump | code |
| D10 | `0x7B70` | 11 | `0x1E26` | — | clears the delay memory | code |
| D11 | `0x7B97` | 33 | — | — | the power-on test of the delay memory ([B2](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#B2)); the loader sends 62 and so runs on into the table behind it, harmlessly | code |

D1, D3, D4, D5 and D8 don't use the delay memory. How much of this unit's firmware the rest of the family shares is in
[the comparison](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md).

## Sources

The specification sheet, the uploader's note, Circuitbenders' account and the image itself. Full list in [sources.md](https://wiki.jamtronix.com/dsp1224p/sources/index.md).
