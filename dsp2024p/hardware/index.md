# Behringer DSP2024P: hardware

From the firmware (the version 1.01 program EPROM) and the board photos in the dump. There is no schematic; chip
roles come from how the firmware drives them and from the photos. The DSP2024P shares its design with the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/hardware/index.md); differences are noted.

## I/O

All rows: reported ([Sound On Sound](https://www.soundonsound.com/reviews/behringer-virtualizer-pro): "MIDI In, Out and Thru", balanced jacks and XLRs), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio inputs | in | balanced 1/4" jacks and XLR | stereo, balanced or unbalanced; a −10 dBV / +4 dBu button for each channel | reported ([Sound On Sound](https://www.soundonsound.com/reviews/behringer-virtualizer-pro)) |
| IO2 | Audio outputs | out | balanced 1/4" jacks and XLR | stereo, balanced or unbalanced; a −10 dBV / +4 dBu button for each channel | reported ([Sound On Sound](https://www.soundonsound.com/reviews/behringer-virtualizer-pro)) |
| IO3 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO4 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO5 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO6 | Power | in | not stated | mains, to a built-in supply | reported ([Sound On Sound](https://www.soundonsound.com/reviews/behringer-virtualizer-pro)) |

Any other sockets: not stated in the documents used here.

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

The DSP makes the effects; the CPU loads and steers it. The chips are from board photos and the code. The analogue circuits and the converters have not been identified or traced.

```mermaid
flowchart LR
  i(["audio inputs"]):::ext --> pre["input stage, not traced"]:::ana --> ad["A/D, not identified"]:::conv --> dsp["DSP, TMS57002"]:::dig
  dsp <--> mem["delay DRAM, 4 Mbit"]:::dig
  dsp --> da["D/A, not identified"]:::conv --> out["output stage, not traced"]:::ana --> o(["audio outputs"]):::ext
  ctl(["MIDI, keys, 6 encoders"]):::ext -.-> cpu["CPU, 8032 class"]:::dig
  rom["program EPROM, 128 KB"]:::dig -.-> cpu
  ee["EEPROM, 1 KB"]:::dig -.-> cpu
  cpu -.-> dp["4-character display"]:::dig
  cpu -.->|"program, coefficients"| dsp
  dsp -.->|"values read back"| cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The unit has two effect engines, set in series or parallel. How the two share the one DSP was not traced, so the diagram shows the settings the panel offers [documented, from the FX2000 sibling's manual; inferred]. The programs are listed under [DSP programs](#dsp-programs).

```mermaid
flowchart LR
  in["input: stereo or mono"]:::dig --> e1["engine 1 effect"]:::dig --> mix["dry and wet mix"]:::dig
  in --> e2["engine 2 effect"]:::dig --> mix
  e1 -.->|"series"| e2
  mix --> o["output: internal or external mix"]:::dig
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
| BB1 | Sound source | none: it processes its inputs, apart from the sampler effect | digital, DSP | code |
| BB2 | Effects | 71, on 25 effect programs | digital, DSP | code |
| BB3 | Delay memory | 4 Mbit DRAM, cleared by a small program between effects | digital | reported (the part); code |
| BB4 | Parameters | the CPU turns panel and MIDI values into coefficients and writes them to the running program | digital, CPU | code |
| BB5 | Routing | the two engines in series, either way round, or in parallel | digital | code (the labels); documented (the meaning) |
| BB6 | Conversion | the DSP runs at 46.875 kHz; the converter chips are not identified | converter | code (the rate); inferred |
| BB7 | Input and output stages | not traced | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host processor | an 8051-family MCU, **8032-class**, a Philips part | code (the 8051 code and SFR use); reported (the Philips PLCC, from the dump's CPU photo) |
| H2 | Audio DSP | a **Texas Instruments TMS57002** (`TMS57002DPHA`) | reported (the dump's DSP photo) |
| H3 | Program memory | a **128 KB EPROM, Holtek HT27C010**, socketed; two 64 KB banks: 8051 code in bank 0, data in bank 1 | code; reported (the part) |
| H4 | Delay / work RAM | a **Hitachi HM514400** 4 Mbit DRAM | reported (the dump's photo) |
| H5 | CPU RAM | 256 bytes on-chip (8032-class); every `MOVX` is memory-mapped I/O, not a RAM | code |
| H6 | Non-volatile store | a 1 KB I²C serial EEPROM on port pins P3.4 (data) and P3.5 (clock), written 16 bytes at a time, as on the DSP1000P | code; inferred (that it is a 24C08 type) |
| H7 | Display | a **4-character alphanumeric display**, multiplexed by the CPU: XDATA `0x30` and `0x31`, with the columns on port P1; its buffer is internal RAM `0x45`–`0x4C` | code |
| H8 | Panel input | six keys and six rotary encoders (the wheel, EDIT 1–4 and mix), polled through XDATA `0x32` and `0x33`; the encoders step faster when turned faster | code; inferred (which encoder is which) |
| H9 | MIDI | DIN in/out/thru on the MCU's UART; received on the serial interrupt into a 32-byte buffer | code |

Unlike the DSP1000P's 2½-digit numeric readout, the DSP2024P has a **4-character alphanumeric** display: the
menu labels (`CHAN`, `OMNI`, `MONO`, `EXTN`, …) are stored as plain 4-byte strings in the ROM.

## The data-line scramble

The EPROM's **data lines D3 and D4 are crossed** between the chip and the CPU, exactly as on the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/hardware/index.md): every byte read straight off the chip has bits 3 and 4 exchanged, and
swapping them back gives plain 8051 code. Before the swap was known the image disassembled to only ~19 functions;
after it, bank 0 gives 258. The address lines are not crossed. This is a board-level wiring choice shared across
the Virtualizer family [code].

## Chips

| ID | Part | Role | Tag |
|---|---|---|---|
| C1 | Philips 8051-family MCU (8032-class) | the host: panel, MIDI, DSP and store control | code; reported (the maker) |
| C2 | Holtek HT27C010 (128 KB EPROM) | the program, two 8051 banks | code; reported |
| C3 | TI TMS57002 | the audio DSP | reported |
| C4 | Hitachi HM514400 (4 Mbit DRAM) | delay / work memory for the DSP | reported |

## Memory map

| ID | Space | Address | Contents | Tag |
|---|---|---|---|---|
| M1 | code | `0x0000`–`0xFFFF`, two banks | **port pin P3.2 selects the bank.** Bank 0 holds all the 8051 code (about 46 KB) and its tables; the reset vector jumps to `0x0044`, which selects bank 0, and on to the initialiser at `0x179D`. Bank 1 is read one byte at a time by the routine at `0x032E` and holds only data. `0x0000`–`0x03FF` is the same in both, so interrupts work in either | code |
| M2 | internal RAM | `0x00`–`0xFF` | the only CPU RAM: stack near `0xCE`, the display buffer at `0x45`–`0x4C`, the level ladders at `0x41` and `0x43`, bit-addressable flags, working buffers | code |
| M3 | external (MOVX) | XDATA `0x20` | the DSP host-port command register (written `0x7f` at init) | code |
| M4 | external (MOVX) | XDATA `0x30`–`0x33` | the display (`0x30`, `0x31`) and the keys and encoders (`0x32`, `0x33`) | code |
| M5 | I²C | `0x000`–`0x3FF` | the 1 KB EEPROM: 100 presets and the settings ([file-formats.md](https://wiki.jamtronix.com/dsp2024p/file-formats/index.md)) | code |

The MCU sets port P2 = `0x80` at init (A15 high), selecting the external peripherals — the same arrangement as
the DSP1000P [code].

## Interrupts

| ID | Vector | Handler | Tag |
|---|---|---|---|
| I1 | reset (`0x0000`) | through `0x0044` to the initialiser at `0x179D`: stack, ports, DSP start and delay-memory test, then the main loop at `0x0426` | code |
| I2 | serial / UART (`0x0023`) | MIDI receive and transmit | code |
| I3 | timer 0 | the 1 ms tick: display multiplex, keys and encoders (`0x0049`). Timer 1 makes the MIDI baud rate; no other timer is used | code |

## Bank 1

| ID | Range in bank 1 | Contents | Tag |
|---|---|---|---|
| B1 | `0x0000`–`0x03FF` | the copy of bank 0's first 1 KB: the vectors and interrupt routines | code |
| B2 | `0x0400`–`0x0BCF` | two preset tables of 100 records of 10 bytes: the factory bank at `0x0400`, the user bank's defaults at `0x07E8` | code |
| B3 | `0x0BD0`–`0x5F49` | tables of 16-bit parameter values | code |
| B4 | `0x5F4A`–`0x8DF3` | 26 DSP coefficient images | code |
| B5 | `0x8DF4`–`0xB189` | floating-point tables and DSP setup lists; not mapped in detail | code |
| B6 | `0xB18A`–`0xFBFF` | 28 DSP programs, one after the other | code |
| B7 | `0xFC00`–`0xFFFF` | a table of 2 to the power *n*/256, used to turn decibels into gains | code |

## DSP programs

The TMS57002 is loaded as on the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#dsp-programs), at the same 46.875 kHz. A table at
`0x2CFC` gives each of the 71 effects its loader and parameter routines (30 bytes an effect). Programs are stored at their
real length, up to 256 words. The effect names are the unit's own four-letter labels, written out as in the FX2000
manual, whose list has the same order [code; inferred (the full names)].

| ID | Start in bank 1 | Words | Effects | Tag |
|---|---|---|---|---|
| X1 | `0xF855` | 253 | 1 Cathedral, 4 Room | code |
| X2 | `0xF555` | 254 | 2 Gold Plate, 9 Ambience, 11 Gated, 12 Reverse | code |
| X3 | `0xF252` | 255 | 3 Small Hall, 5 Concert, 6 Studio | code |
| X4 | `0xEF4C` | 256 | 7 Stage, 8 Spring | code |
| X5 | `0xEC4F` | 253 | 10 Early Reflections, 33 Gate, 36 Denoiser, 42 Stereo Imager, 59 Voice Canceler | code |
| X6 | `0xE9A9` | 224 | 13 Stereo Delay, 14 Tape Echo, 15 Ping Pong, 57 Sampler | code |
| X7 | `0xE6A9` | 254 | 16–18 choruses, 20–22 flangers | code |
| X8 | `0xE3BB` | 248 | 19 Ultra Chorus | code |
| X9 | `0xE0D6` | 245 | 23–25 phasers (two coefficient images) | code |
| X10 | `0xDDDF` | 251 | 26 Leslie | code |
| X11 | `0xDADF` | 254 | 27 Pitch Shifter, 70 Pitch & Delay | code |
| X12 | `0xD7D9` | 256 | 28 Vibrato, 29 Tremolo, 30 Panning, 47 Parametric EQ, 48 Graphic EQ, 68, 69 and 71 (chorus, flanger or tremolo & delay) | code |
| X13 | `0xD4D6` | 255 | 31 Compressor, 32 Expander, 54 Ring Modulator, 60 Resonator | code |
| X14 | `0xD1D3` | 255 | 34 Analog Compressor, 35 Ultramizer, 37 De-Esser | code |
| X15 | `0xB18A` | 253 | 38 Wave Designer | code |
| X16 | `0xCED9` | 252 | 39 Exciter, 40 Enhancer, 45 Auto Filter, 46 LFO Filter | code |
| X17 | `0xCBD3` | 256 | 41 Ultra Bass | code |
| X18 | `0xC95D` | 208 | 43 Ultra Wide, 44 Binauralizer | code |
| X19 | `0xC693` | 236 | 49 Vocal Distortion, 50 Tube Distortion | code |
| X20 | `0xC38D` | 256 | 51 Guitar Amp, 52 Tri Fuzz, 53 Speaker Simulator | code |
| X21 | `0xC096` | 251 | 55 LoFi, 56 Vinylizer | code |
| X22 | `0xBD99` | 253 | 58 Vocoder | code |
| X23 | `0xBA93` | 256 | 61 Chorus, 62 Flanger, 64 Pitch, 65 Delay, each with reverb | code |
| X24 | `0xB78D` | 256 | 63 Leslie & Reverb, 66 Tremolo & Reverb | code |
| X25 | `0xB487` | 256 | 67 Phaser & Reverb | code |
| X26 | `0xFB97` | 33 | power-on test of the delay memory | code |
| X27 | `0xFB70` | 11 | clears the delay memory between effects | code |
| X28 | `0xFB52` | 8 | holds an incoming dump | code |

X5, X8, X13 and X21 are nearly whole programs of the [DSP1224P Modulizer Pro](https://wiki.jamtronix.com/dsp1224p/index.md) [code]. What the
programs share with the rest of the family is in [the comparison](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md).

## Sources

No schematic or service manual. The MCU facts are from the firmware; the chip identities are from the board
photos in the community dump (details in [sources.md](https://wiki.jamtronix.com/dsp2024p/sources/index.md)).
