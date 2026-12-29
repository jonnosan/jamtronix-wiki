# Clavia Nord Rack 2: hardware

No service manual was found. The sockets are from Clavia's [Nord Lead 2 manual](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads). The chips, clocks and
memory map are for the **Nord Lead 2X**. The memory map and the DSP programs are from a read of the 2X's OS 1.00, and match
[Gearmulator's n2xLib](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib); the chips and clocks are from [The Usual Suspects' Nodal Red 2x notes](https://theusualsuspects.io/technical/nodalred2x), which cite the 2X's schematic,
and [MAME's skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp).
For the Nord Lead 2 and Rack 2 only the DSP type is reported, and the sources disagree on the count; their OS was not read.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Out A, B, C, D | out | 1/4" jacks | four mono line outputs; A and B the stereo pair, A alone for mono | documented; balance not stated |
| IO2 | Headphones | out | 1/4" jack | stereo | documented |
| IO3 | MIDI In, Out | in; out | 5-pin DIN | MIDI | documented; no Thru shown |
| IO4 | Sustain pedal | in | 1/4" jack | footswitch | documented |
| IO5 | Control pedal | in | 1/4" TRS jack | expression pedal with a stereo plug | documented |
| IO6 | PCMCIA card slot (Nord Lead 2, Rack 2) | — | PC card | 64 KB battery-backed SRAM card, formatted by the unit | documented; the 2X has none |
| IO7 | Power | in | not stated | | documented: not stated in the text read |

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

The Nord Lead 2X; all sound is made in the two DSPs, DSP A feeding DSP B, which drives the four outputs. In the code, DSP A runs the voice program and DSP B the output and mixer stage, not voices (code, matches [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)); [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x) describe DSP B as running the other half of the voices as well as the mix (reported), which the read does not confirm.

```mermaid
flowchart LR
  panel([knobs, buttons, LED display]):::ext -.-> mcu["MC68331, about 25.2 MHz"]:::dig
  midi([MIDI In, Out; pedals]):::ext -.-> mcu
  rom["512 KB ROM"]:::dig -.-> mcu
  ram["256 KB RAM"]:::dig -.-> mcu
  eep["64 KB serial EEPROM: patches"]:::dig -.-> mcu
  mcu -.-> dspa["DSP56362 A: voices"]:::dig
  mcu -.-> dspb["DSP56362 B: output, mix"]:::dig
  dspa --> dspb
  dspb --> dac["D/A, 4 channels"]:::conv --> outs([Out A to D]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56362, stock firmware

The voice as Clavia's manual describes it. The 2X read located both DSP programs and their set-up code ([D1](#D1)–[D7](#D7)), but their inner structure, voice by voice, was not mapped.

```mermaid
flowchart LR
  subgraph DSP["DSP program, each slot"]
    direction LR
    osc["osc 1 and 2, sync, FM, noise"]:::dig --> flt["filter: 12 or 24 dB low-pass, band, high, notch; distortion"]:::dig --> amp["amp envelope"]:::dig
    mod["LFO 1, LFO 2 or arpeggiator, mod envelope, velocity morph"]:::dig -.-> osc
    mod -.-> flt
  end
  mcu["68331: parameters over the host ports"]:::dig -.-> DSP
  amp --> out(["Out A to D"]):::ext
  class DSP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Oscillators | two per voice, with sync, FM and noise | digital (DSP) | documented |
| K2 | Filter | multimode with distortion | digital (DSP) | documented |
| K3 | Modulation | two LFOs (LFO 2 doubles as arpeggiator), envelopes, velocity morph | digital (DSP) | documented |
| K4 | Effects | none | — | documented (none offered) |
| K5 | Sample rate | 2X: 98,304 Hz in [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), a measured 98.2 kHz by [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x) | digital | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 2X: Motorola MC68331 (CPU32 core), at 32,768 Hz × 768 (about 25.2 MHz); Nord Lead 2: a 68331 is likely, as on the first Nord Lead, but not confirmed | the CPU32 core: code; the part and clock reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)); the Nord Lead 2 inferred from [Sound On Sound](https://www.soundonsound.com/reviews/clavia-nord-lead-20) on the first Nord Lead |
| P2 | DSP | 2X: two DSP56362; Nord Lead 2: Motorola DSP56002, four by [sequencer.de](https://sequencer.de/syns/clavia/NordLead.html) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [sequencer.de](https://sequencer.de/syns/clavia/NordLead.html)) |
| P3 | Program memory | 2X: 512 KB ROM; Nord Lead 2: one replaceable OS chip | code (2X); documented (Nord Lead 2) |
| P4 | RAM | 2X: 256 KB at `100000` (two RAM chips) | code; the two chips reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| P5 | User memory | 2X: a 64 KB I²C serial EEPROM, driven by bit-banging the 68331's port GP (data on PGP4, clock on PGP5) | the bit-banging and the pins: code; the part and size reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| P6 | Voices | Nord Lead 2: 16; 2X: 20; four slots | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)); reported ([Wikipedia](https://en.wikipedia.org/wiki/Nord_Lead)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68331 | CPU: boot, MIDI on its serial port, panel, keyboard, EEPROM, DSP reset | — | code; matches [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x) (reported) |
| H2 | DSP56362 (U2) | DSP A, which runs the voice program | host port at `200008` (command vector `200009`, transmit `20000C`); both DSPs at `200000` | code; the U number reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H3 | DSP56362 (U3) | DSP B, which runs the output and mixer program and drives the outputs; in the code it makes no voices | host port at `200010` (command vector `200011`, transmit `200014`) | code, matches [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib); the U number and the outputs reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)); The Usual Suspects' view that it also runs voices reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H4 | ROM, 512 KB | program | `000000`–`07FFFF` | code; the map matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp) (reported) |
| H5 | RAM, 2 × 128 KB | working memory and the running OS | `100000`–`13FFFF` | code; the two chips reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H6 | Serial EEPROM, 64 KB, I²C | patches and system settings | port GP bits 4 (PGP4, data) and 5 (PGP5, clock) | the bit-banged I²C on PGP4 and PGP5: code; the part and size reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H7 | 74HC374 latches | keyboard scan | `203000` (chip select 5) | code; the part reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)) |

## Memory map

Nord Lead 2X OS 1.00, from the chip-select set-up and the code that uses each range (code). It matches the chip-select table in [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), which cite the schematic.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`07FFFF` | ROM, 512 KB; the reset vector gives a stack at `140000` and a start address of `0000C2` | code |
| A2 | `100000`–`13FFFF` | RAM, 256 KB (chip selects 8 to 10); the OS runs here from `1000C8`, copied from ROM, with A4 = `110832` ([B3](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#B3)) | code |
| A3 | `200000`–`2007FF` | DSP host ports (chip select 0): `200000` both DSPs at once, `200008` DSP A, `200010` DSP B | code |
| A4 | `202000`–`2027FF` | front panel (chip select 6): button latches at `202000`, `202002`, `202004`, `202006`; LEDs at `202008`, `20200A`, `20200C` | code |
| A5 | `202800`–`202FFF` | front panel, knob read-back (chip select 4) | code; the knob read-back reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A6 | `203000`–`2037FF` | keyboard, through 74HC374 latches (chip select 5) | code |
| A7 | `117C00` | in RAM: a 68-entry command table; entry 63 leads to the bootstrap loader ([U5](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U5)) | code |
| A8 | `FFF700` | the 68331's general-purpose timer module; its pins reset the DSPs and the D/A converter | code |
| A9 | `FFFA00` | the 68331's system integration module | code |
| A10 | `FFFC00`–`FFFC0F` | the 68331's queued serial module: its serial interface is MIDI, data register `FFFC0E` | code |
| A11 | port pins PGP4, PGP5 | I²C bus to the user-memory serial EEPROM, bit-banged ([H6](#H6)) | code |
| A12 | A4 + `19ED` | in RAM: the SysEx device ID compared by the receiver ([midi-documented.md](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md#where-the-unit-differs-from-the-documents)) | code |

### DSP56362 programs

Nord Lead 2X OS 1.00. Both programs were extracted and disassembled.

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Upload | one 68331 routine (`10E7C0`), called once per DSP, sends a program through the host port in the DSP56300 host bootstrap form: a word count, a start address of 0, the words, then a terminator word `FFFFFFFF` | code |
| D2 | DSP A, the voice program | in ROM at `015745`: 844 words, 666 instructions | code |
| D3 | DSP B, the output and mixer program | in ROM at `016479`: 881 words, 688 instructions; it passes and mixes the sound, and makes no voices | code, matches [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) |
| D4 | Shared start | both programs open with the same set-up of the clock (PLL), the audio serial interface (ESAI) and DMA, identical up to word 149, then go their own ways; the code is ordinary DSP56300 (`mac`, `mpy`, `rep`, `movec`) | code |
| D5 | After the boot | a 256-entry table of 24-bit coefficients (ROM `00F841`) and 12 voice-configuration blocks, sent by host command `B6` | code |
| D6 | At run time | the 68331 drives the DSPs with host commands through the command vector register, values `B2`, `B3`, `B7` and `B9`; their meanings were not mapped | code |
| D7 | DSP memory | P:`0` holds the reset jump to P:`80`; P:`00`–`7F` the vector table; P:`80` the main program. The PLL control register X:`FFFFFD` is set to `CD01D3`; DMA channel 5 at X:`FFFFEC`–`EF`; the ESAI at X:`FFFFC2` and X:`FFFFC4` | code |

## Sources

Clavia's manuals for the sockets; a read of the 2X's OS 1.00 for the memory map and the DSP programs ([sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md#firmware-builds-read)); [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp) for the 2X. Full list in [sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md).
