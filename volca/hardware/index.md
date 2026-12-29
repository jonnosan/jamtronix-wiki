# Korg volca bass and volca beats: hardware

The CPU, memory map and peripheral addresses are read from the two firmware images, which have the same shape.
The part number, the unpopulated MIDI OUT and the sync input circuit are from the volca bass service manual; no
beats service manual was found.

## I/O

### volca bass

All rows: documented (volca bass owner's manual, specifications and panel), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker. Both channels carry the same signal, so a balanced input (tip minus ring) nearly cancels it: use a mono plug there (measured 12 Dec 2026) |
| IO2 | MIDI IN | in | not stated | MIDI | |
| IO3 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO4 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO5 | DC 9V | in | DC barrel (9 V) | power | centre positive; optional adaptor |

### volca beats

All rows: documented (volca beats owner's manual, specifications and panel), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO6 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker |
| IO7 | MIDI IN | in | 5-pin DIN | MIDI | connector seen on a unit (measured 26 Dec 2026) |
| IO8 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO9 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO10 | DC 9V | in | DC barrel (9 V) | power | centre positive (symbol on the case, measured 26 Dec 2026); optional adaptor |

### volca fm

All rows: documented (volca fm owner's manual, specifications and panel), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO11 | Headphone | out | 3.5 mm TRS | analogue audio, stereo; balanced or not: not stated | the only audio output; mutes the speaker |
| IO12 | MIDI IN | in | not stated | MIDI | |
| IO13 | SYNC IN | in | 3.5 mm TS | analogue clock pulse | 20 V max |
| IO14 | SYNC OUT | out | 3.5 mm TS | analogue clock pulse | 5 V, 15 ms |
| IO15 | DC 9V | in | DC barrel (9 V) | power | centre positive; optional adaptor |

The volca fm has its own page, [volca-fm.md](https://wiki.jamtronix.com/volca/volca-fm/index.md). All three also run on six AA cells.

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

The three models are drawn one after another. Only the bass and beats firmware has been read; no beats or fm schematic was found.

### Physical: chips and sockets (volca bass)

An analogue voice; the microcontroller sequences it. Exactly how the microcontroller's pitch and gate reach the voice is not traced here.

```mermaid
flowchart LR
  midi(["MIDI IN"]):::ext -.-> cpu["MCU, XV09211"]:::dig
  sync(["SYNC IN"]):::ext -.-> cmp["comparator"]:::ana -.-> cpu
  tc["touch controller"]:::dig -.-> cpu
  cpu -.-> so(["SYNC OUT"]):::ext
  cpu -.->|"pitch, gate"| vco["3 VCOs"]:::ana
  vco --> vcf["VCF"]:::ana --> vca["VCA"]:::ana --> amp["output amps, VOLUME"]:::ana --> out(["headphones, speaker"]):::ext
  mod["EG, LFO"]:::ana -.-> vco & vcf & vca
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The EG and LFO are drawn as analogue control blocks: inferred.

### Physical: chips and sockets (volca beats)

Kick, snare, toms and hats are analogue circuits; clap, claves, agogo and crash are samples played digitally.

```mermaid
flowchart LR
  midi(["MIDI IN"]):::ext -.-> cpu["MCU, marking not read"]:::dig
  panel(["keys, knobs, SYNC IN"]):::ext -.-> cpu
  fl["flash: samples"]:::dig -.-> cpu
  cpu -.->|"triggers"| av["kick, snare, toms, hats"]:::ana
  cpu -->|"4 PCM parts"| da["D/A, not identified"]:::conv
  av --> mix["mix, output amps"]:::ana --> out(["headphones, speaker"]):::ext
  da --> mix
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

That the sample data is in the second flash bank is reported; that the microcontroller plays it through a converter is inferred.

### Physical: chips and sockets (volca fm)

Digital up to the converter. From a published J-Link session and the manual.

```mermaid
flowchart LR
  midi(["MIDI IN, keys, SYNC IN"]):::ext -.-> cpu["MB9BF164L, Cortex-M4F"]:::dig
  cpu --> da["D/A, not identified"]:::conv --> amp["output amps"]:::ana --> out(["headphones, speaker"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the volca bass MCU, stock firmware

The microcontroller makes no sound.

```mermaid
flowchart LR
  in(["touch keys, MIDI, SYNC"]):::ext -.-> seq["3-part step sequencer: notes, slide"]:::dig
  mem["8 pattern memories"]:::dig -.- seq
  seq -.-> v(["pitch, gate to the voice"]):::ext
  seq -.-> so(["SYNC OUT, unpopulated MIDI OUT"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the volca beats MCU, stock firmware

```mermaid
flowchart LR
  in(["keys, MIDI, SYNC"]):::ext -.-> seq["10-part step sequencer, stutter"]:::dig
  seq -.-> trig(["triggers to analogue parts"]):::ext
  seq -.-> pcm["4 PCM players: speed, motion"]:::dig --> da(["to the D/A"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the volca fm CPU, stock firmware

```mermaid
flowchart LR
  in(["MIDI, keys, SYNC"]):::ext -.-> x["program not read: 3 voices of 6-operator FM, sequencer, arpeggiator, chorus"]:::dig --> da(["to the D/A"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Published by others, none read or tried here (all reported).

```mermaid
flowchart LR
  b["bass: REWORKD, C patches to 1.02"]:::dig -.-> bm(["bass MCU"]):::ext
  v["bass: step velocity on MIDI OUT, legato fix"]:::dig -.-> bm
  r["beats: BEATROOTS, PCM parts become synth voices"]:::dig --> tm(["beats D/A"]):::ext
  u["fm: 1.08 and 1.09: velocity, chorus and program CCs"]:::dig --> fm(["fm D/A"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Sources: [REWORKD](https://github.com/labestiaroot/vbassreworkd), [mpasserini/volca-bass-custom-firmware](https://github.com/mpasserini/volca-bass-custom-firmware), [pauloricca/beatroots](https://github.com/pauloricca/beatroots), [unofficial fm 1.08/1.09](https://altstrument.org/firmware/korg-volca-fm/pajen-volca-fm).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | volca bass oscillators | three VCOs, sawtooth or square | analogue | documented |
| K2 | volca bass filter, amplifier | 12 dB per octave low-pass VCF, then a VCA | analogue | documented |
| K3 | volca bass EG and LFO | one of each | not traced | documented (the blocks); inferred (analogue) |
| K4 | volca beats analogue parts | kick, snare, two toms, two hats | analogue | documented |
| K5 | volca beats PCM parts | clap, claves, agogo, crash, with variable playback speed | digital, MCU; converter | documented; inferred (the path) |
| K6 | volca fm voice | three voices of six-operator FM with envelopes and an LFO | digital, CPU | documented (the engine); reported (the CPU) |
| K7 | Effects, drive | bass and beats: none but the beats' stutter, which is retriggering. fm: chorus | digital (stutter); chorus not traced | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU core | ARM Cortex-M3, Thumb-2 | code |
| H2 | Microcontroller | bass: Korg house-marked `XV09211YNPV25U` (about 100 pins), 10.000 MHz crystal. [REWORKD](https://github.com/labestiaroot/vbassreworkd) names it a Toshiba TMPM330 | documented (service manual); reported |
| H3 | Program memory | flash at `0x0`. Bass application 65,536 bytes; beats 32,768 bytes | code |
| H4 | RAM | 8 KB at `0x20000000`; initial stack pointer `0x20002000` | code |
| H5 | Build | release builds: no symbols, asserts or source paths | code |
| H6 | MIDI | MIDI IN fitted. Bass: a MIDI OUT footprint with the transmit line routed to the MCU, unpopulated. Beats: a transmit pad on the board | documented (bass service manual); [reported](http://blog.utopianlabs.com/2013/09/korg-volca-beats-midi-out/) (beats) |
| H7 | Display | LEDs: a 7-segment display and 16 step LEDs. No framebuffer | documented |

## Chips

| ID | Part / block | Role | Tag |
|---|---|---|---|
| C1 | MIDI UART | base `0x40020000`; transmit data register `0x400200c4`; receive by interrupt into a 256-byte ring | code |
| C2 | NVIC | `0xE000E100` | code |
| C3 | SYNC IN comparator | the jack feeds a transistor comparator that gives the MCU a digital edge, not an audio ADC. This is why the update audio is read as edge timing | documented (bass service manual) |
| C4 | Touch controller (bass) | a separate controller for the touch keyboard. The application image carries an 8 KB programming image for it at `0xE000` and a routine that clocks it into the chip. [REWORKD](https://github.com/labestiaroot/vbassreworkd) identifies a PSoC 1 on I2C | code; reported |

## Memory map

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x0` | vector table: stack `0x20002000`, reset `0x10d` on both models | code |
| M2 | bass `0xAF48` | the eight factory patterns, 256 bytes each | code |
| M3 | bass `0xE000` | touch-controller programming image | code |
| M4 | bass flash `0x10000` up | append journal: pattern pages and the global-settings page | code |
| M5 | beats flash `0x8000`–`0xFFFF` | append journal, 128 pages | code |
| M6 | beats flash `0x10000` up | second bank: factory patterns (found through a pointer at `0x10010`); not part of the system update | code |
| M7 | bass RAM `0x200012b4` | eight pattern memories, 256 bytes each; working pattern at `0x20001ab4`; sequencer run state at `0x200008bc` | code |
| M8 | beats RAM `0x20000000` | the 512-byte working pattern; eight memories at `0x200005f8`, 512 bytes each | code |
| M9 | `0x40020000` | MIDI UART | code |

Key routines, for anyone reading the same builds:

All rows: code.

| ID | Routine | bass 1.02 | beats 1.04 |
|---|---|---|---|
| R1 | MIDI transmit enqueue | `0x00001bcc` | `0x00004654` |
| R2 | MIDI receive parser | `0x00001df8` | `0x0000488c` |
| R3 | SysEx reply header | `0x00001c66` | `0x000046f0` |
| R4 | Pattern address for memory n | `0x00006680` | `0x00002ed8` |
| R5 | Update receiver | `0x0000369c` | — |
| R6 | SYNC edge interrupts | `0x0000266c`, `0x000026cc` | — |
| R7 | SYNC self-test | `0x000097cc` | — |

## Sources

The two firmware images and the volca bass service manual. See [sources.md](https://wiki.jamtronix.com/volca/sources/index.md).
