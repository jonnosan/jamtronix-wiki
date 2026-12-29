# Access Virus: hardware

No service manual or schematic was found. Chips and the memory map are from [MAME's skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)
(not working, no sound), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) and [The Usual Suspects' notes on Osirus](https://theusualsuspects.io/technical/osirus-c);
the sockets from Access's manuals ([Virus C](https://www.virus.info/download/170), [Rack XL](https://www.virus.info/download/175)).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUT 1 L, OUT 1 R/MONO | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair; R alone gives mono | documented; balance not stated |
| IO2 | OUT 2 L, R; OUT 3 L, R | out | 1/4" jacks | further stereo pairs, each part routable | three stereo pairs in all on A, B and C (reported: [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| IO3 | INPUT L, R | in | 1/4" jacks | external audio into the filters, vocoder and effects | two inputs (reported: [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)); documented |
| IO4 | MIDI In, Out | in; out | 5-pin DIN | MIDI | a soft thru can echo In to Out (documented); a Thru socket not stated |
| IO5 | Power | in | adapter jack | from the supplied mains adapter | voltage and polarity not stated (documented) |
| IO6 | Headphones | out | not stated | | not stated (documented) |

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

All sound is made in the DSP; only the converters and output stages are analogue. Converter parts are not named in the sources.

```mermaid
flowchart LR
  panel([knobs, buttons, LCD]):::ext -.-> mcu["8051-family MCU: SAB 80C535 (A, B), SAF 80C515 (C)"]:::dig
  midi([MIDI In, Out]):::ext -.-> mcu
  flash["512 KB flash, AM29F040"]:::dig -.-> mcu
  sram["128 KB battery SRAM"]:::dig -.-> mcu
  mcu -.-> dsp["DSP56303 (A), 56311 (B), 56362 (C)"]:::dig
  dram["3 SRAM chips: 128 K words"]:::dig --> dsp
  ins([INPUT L, R]):::ext --> adc["A/D"]:::conv --> dsp
  dsp --> dac["D/A, three stereo pairs"]:::conv --> outs([OUT 1 to 3]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56300, stock firmware

The voice structure as Access's manuals describe it; how it maps onto DSP code is not published.

```mermaid
flowchart LR
  subgraph DSP["DSP program"]
    direction LR
    osc["2 oscillators + sub (B, C: a third), noise, ring mod"]:::dig --> flt["2 filters, saturation between"]:::dig --> amp["amp and pan"]:::dig --> fx["chorus, phaser, delay or reverb, vocoder, EQ (C)"]:::dig
    lfo["3 LFOs, 2 envelopes, mod matrix"]:::dig -.-> osc
    lfo -.-> flt
  end
  in(["external input"]):::ext --> flt
  mcu["8051: parameters over the host port"]:::dig -.-> DSP
  fx --> out(["outputs"]):::ext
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
| K1 | Oscillators | two per voice with sub-oscillator, plus a third simple oscillator from OS 4 on B and on C; wavetable-like spectral waves | digital (DSP) | documented; the B's third oscillator reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| K2 | Filters | two multimode filters, serial or parallel, with saturation | digital (DSP) | documented |
| K3 | Envelopes, LFOs | two envelopes, three LFOs, a modulation matrix | digital (DSP) | documented |
| K4 | Effects | chorus, phaser, delay or reverb, vocoder, distortion; three-band EQ on C | digital (DSP) | documented; EQ reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| K5 | Converters | not named | converter | — |
| K6 | Analogue path | output and input buffers only | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 8051-family: SAB 80C535-N at 12 MHz (A, B, Rack, Classic), SAF 80C515-L24N at 24 MHz (C, Rack XL) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); code (8051 code in the Virus C flash) |
| P2 | DSP | Motorola DSP56303 at 66 MHz (A), DSP56311 (B, clock illegible in MAME's photo; 100 MHz by The Usual Suspects), Freescale DSP56362 at 120 MHz (C) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| P3 | Program memory | 512 KB flash (AM29F040-120PC), banked into the 8051's upper 32 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| P4 | RAM | 128 KB battery-backed SRAM for the 8051; three SRAM chips giving the DSP 128 K words at `0x20000`, shared by P, X and Y | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| P5 | Clock, rate | one 12 MHz crystal on A, B and C; sample rate 12 MHz / 256 = 46,875 Hz | reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| P6 | Voices | about 12 (A), 24 (B), 32 (C), depending on load; 16 multi parts | reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| P7 | Display | character LCD on an HD44780 controller, LEDs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | SAB 80C535-N / SAF 80C515-L24N | CPU: panel, MIDI, presets, flash, DSP boot | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| H2 | DSP56303 / DSP56311 / DSP56362 | sound; host port (HI08 or HDI08) to the 8051 | 8051 data `0400`–`0407` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); code (the Virus C's DSP program uses the DSP side of the host port, [D3](#D3)) |
| H3 | AM29F040-120PC | 512 KB flash: 8051 code, DSP code, presets | 8051 program `0000`–`7FFF` fixed, `8000`–`FFFF` banked | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); whether socketed not stated |
| H4 | SRAM, 128 KB, battery | 8051 working memory and user presets | 8051 data `8000`–`FFFF`, banked | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| H5 | SRAM, three chips | DSP external memory | DSP `20000`–`3FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |
| H6 | HD44780 | LCD controller | not stated | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) and [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) (both reported); neither has a schematic, so the maps come from reading the code.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | 8051 program `0000`–`7FFF` | flash bank 0, always (except while the flash is being written) | reported |
| A2 | 8051 program `8000`–`FFFF` | any 32 KB flash bank; the top four bits of port P5 pick it. A bank-switch routine takes A with offset = (A AND `F0`) shifted left 11 | reported; code (Virus C: the bank setter writes the high four bits of SFR `0xF8`, port P5) |
| A3 | 8051 data `0000`–`7FFF` | RAM; the DSP host port at `0400`–`0407` | reported |
| A4 | 8051 data `8000`–`FFFF` | banked battery RAM | reported |
| A5 | DSP P, X, Y `20000`–`3FFFF` | one shared external SRAM | reported |
| A6 | DSP internal | P `000000`–`001FFF`, X and Y `000000`–`003FFF`; the C enlarges internal P RAM | reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)) |

## The DSP program (Virus C 6.6)

Read from the DSP56362 program in the Virus C flash ([R1](https://wiki.jamtronix.com/virus/sources/index.md#R1)), rebuilt from its boot stream and disassembled
as DSP56300 code: about 10,200 instructions in 318 routines. Addresses are DSP word addresses.

| ID | Part | Where and how | Tag |
|---|---|---|---|
| D1 | Start | the boot stream's jump lands at P:`0DA6`, which sets the clock (PLL), bus control, operating mode and address-attribute registers, then jumps to the engine at P:`2C1A9`; that sets the interrupt mask and circular buffers, locks its busiest code into the instruction cache, and starts the audio port | code |
| D2 | Engine | the synthesis code sits at P:`28000`–`2C000` | code |
| D3 | Host port (HDI08), the DSP side of the link to the 8051 | set up at P:`280E3` (HPCR X:`FFFFC4`, HCR X:`FFFFC2`); words from the 8051 read at HORX X:`FFFFC6`, words to it written at HOTX X:`FFFFC7` | code |
| D4 | Audio port (ESAI) to the converters | set up at P:`2C1C0`, registers X:`FFFFB4`–`FFFFBF` | code |
| D5 | Against the TI's engine ([virus-ti](https://wiki.jamtronix.com/virus-ti/hardware/index.md#memory-map)) | one DSP lineage, rebuilt for the TI: the same start-up steps (the TI's clock set faster, PLL `B40082` against `B4006B`) and the same host-port setup and registers; but the classic runs its whole engine from internal program memory (318 routines, hot code locked in the cache), while the TI runs a small internal start (88 routines) and most of its engine (296 of 384 routines) from external SRAM at P:`40000`–`6F8BC`, about 17% more code | code |

What each routine does in the sound was not read.

## Sources

No schematic or service manual; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) and [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c) for the chips, Access's manuals for the sockets. Full list in [sources.md](https://wiki.jamtronix.com/virus/sources/index.md).
