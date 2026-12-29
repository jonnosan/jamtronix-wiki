# Arturia MiniBrute 2S: hardware

No schematic or service manual was used: the I/O table is from the user manual, the chips and memory map are read from the firmware image.

## I/O

All rows: documented (the user manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Master (audio out) | out | 1/4" TS | analogue audio, mono unbalanced, line level | 470 Ω |
| IO2 | Headphones | out | 1/4" TRS | analogue audio, mono (headphones) | 2 Ω |
| IO3 | MIDI IN | in | 5-pin DIN | MIDI and MIDI clock | |
| IO4 | MIDI OUT | out | 5-pin DIN | MIDI and MIDI clock | |
| IO5 | USB | in, out | USB-B | USB MIDI | does not power the unit (the documents list other power sources only); no USB audio |
| IO6 | Power DC input | in | DC barrel (12 V) | power | 2 A, centre positive; 2.1 mm inside, 5.5 mm outside |
| IO7 | VCO 1: Pitch, FM, Ultrasaw, PWM, Metal Mod, Sync, Lin FM | in | 7 × 3.5 mm TS | CV (±5 V) and modulation signals | Pitch is 1 V/oct |
| IO8 | VCO 1: Metal In | in | 3.5 mm TS | analogue audio into the wavefolder, mono unbalanced | AC-coupled |
| IO9 | VCO 1: Sawtooth, Square, Triangle, Noise | out | 4 × 3.5 mm TS | analogue audio, mono unbalanced each | |
| IO10 | VCO 2: Pitch 2 | in | 3.5 mm TS | CV (pitch) | |
| IO11 | VCO 2: VCO 2 Out | out | 3.5 mm TS | analogue audio, mono unbalanced | |
| IO12 | EXT IN: Master, Ext | in | 2 × 3.5 mm TS | analogue audio, mono unbalanced each | Master goes to the outputs; Ext through the filter |
| IO13 | Filter: FM, RM, Cutoff | in | 3 × 3.5 mm TS | CV (±5 V) | |
| IO14 | AMP: AM | in | 3.5 mm TS | CV (±5 V) | see the note below |
| IO15 | Inverter: In | in | 3.5 mm TS | CV (±5 V) | |
| IO16 | Inverter: Out | out | 3.5 mm TS | CV (±5 V) | |
| IO17 | ADSR: Trig | in | 3.5 mm TS | gate/trigger (0/5 V) | |
| IO18 | ADSR: Out | out | 3.5 mm TS | CV (±5 V) | |
| IO19 | AD: Trig, Attack, Decay | in | 3 × 3.5 mm TS | gate/trigger (0/5 V) (Trig); CV (±5 V) | |
| IO20 | AD: Out | out | 3.5 mm TS | CV (±5 V) | |
| IO21 | LFO 1, 2: Out 1, Out 2 | out | 2 × 3.5 mm TS | CV (±5 V) | |
| IO22 | VCA: In 1, In 2, CV | in | 3 × 3.5 mm TS | audio or CV, mono unbalanced each (In 1, 2); CV | |
| IO23 | VCA: VCA Out | out | 3.5 mm TS | audio or CV, mono unbalanced | |
| IO24 | Attenuators: In 1, In 2 | in | 2 × 3.5 mm TS | audio or CV, mono unbalanced each | |
| IO25 | Attenuators: Out 1, Out 2 | out | 2 × 3.5 mm TS | audio or CV, mono unbalanced each | |
| IO26 | Sequencer: Clock | in | 3.5 mm TRS | analogue clock (0/5 V) | |
| IO27 | Sequencer: Reset | in | 3.5 mm TS | gate/trigger (0/5 V) | |
| IO28 | Sequencer: Sync | out | 3.5 mm TRS | analogue clock (0/5 V) | a TRS lead also carries start to another Arturia unit |
| IO29 | Sequencer: Run | out | 3.5 mm TS | gate/trigger (0/5 V) | |
| IO30 | MIDI: KBD, Gate, Velo/Mod 1, Press/Mod 2 | out | 4 × 3.5 mm TS | CV (pitch, velocity, pressure) and gate | |

The patch bay has 48 points; the rows above name 46, those the manual's chapter 7 names. It also speaks of
three jacks in the AMP section and of an `Amp` input there, without listing them all.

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

An analogue synth voice with a patch bay; the microcontroller runs the pads, sequencer, MIDI and USB. There is no schematic: the analogue blocks come from the manual, the digital ones from the firmware.

```mermaid
flowchart LR
  midi(["MIDI, USB, clock"]):::ext -.-> cpu["MCU, STM32F103 class"]:::dig
  pads(["pads, knobs"]):::ext -.-> cpu
  sf["serial flash"]:::dig -.-> cpu
  cpu -.-> dac["CV DAC, on SPI1"]:::conv
  dac -.->|"pitch, gate"| vco
  vco["VCO 1, VCO 2, noise"]:::ana --> mix["Osc Mixer"]:::ana
  ext(["EXT IN: Ext"]):::ext --> mix
  mix --> flt["Steiner-Parker filter"]:::ana --> vca["VCA, Master Volume"]:::ana --> out(["Master out, headphones"]):::ext
  vca -->|"Brute Factor feedback"| flt
  mod["envelopes, LFOs, patch bay"]:::ana -.-> vco & flt & vca
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

That SPI1 drives a CV DAC is inferred; gate may be a plain output pin. The envelopes and LFOs are drawn as analogue control blocks, but where they are made has not been traced. EXT IN's `Master` jack goes straight to the outputs.

### Logical: inside the MCU, stock firmware

The microcontroller makes no sound.

```mermaid
flowchart LR
  in(["pads, MIDI, USB, clock"]):::ext -.-> seq["sequencer, arpeggiator"]:::dig
  seq -.-> cv["pitch, gate, velocity, pressure"]:::dig
  cv -.-> o(["to the voice and patch bay"]):::ext
  seq -.-> mo(["MIDI, USB, Sync, Run"]):::ext
  set["settings, pad and pitch calibration"]:::dig -.-> cv
  tab["envelope and LFO tables, use not traced"]:::dig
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
| K1 | VCO 1 | saw with Ultrasaw, square with PWM, triangle with the Metalizer wavefolder | analogue | documented |
| K2 | VCO 2 | second oscillator (sine, sawtooth or square), can serve as a sub-oscillator or LFO | analogue | documented |
| K3 | Mixer | VCO 1's three waves, noise, external input and VCO 2 | analogue | documented |
| K4 | Filter | Steiner-Parker; Brute Factor feeds the audio output back into its input | analogue | documented |
| K5 | Envelopes | one AD and one ADSR, normalled to the voice and on the patch bay | not traced | documented (the blocks) |
| K6 | LFOs | two, six waveforms including random | not traced; the firmware holds LFO tables | documented (the blocks); code (the tables) |
| K7 | VCA | the voice's amplifier, plus a second free VCA on the patch bay | analogue | documented |
| K8 | Effects | none; Brute Factor is the only drive | — | documented |
| K9 | CV and gate | from the sequencer and pads | digital, converter | code (SPI1); inferred (the DAC) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | ARM Cortex-M3, STM32F103xC-class | code / inferred |
| H2 | Program memory | about 135.5 KB of code and constants, linked at `0x08004000`; the records used at `0x0803F000` and `0x0803F800` fit a 256 KB part | code; inferred |
| H3 | RAM | SRAM at `0x20000000`; initial stack pointer `0x2000C000` (≈ 48 KB) | code |
| H4 | Build | release build — no debug symbols, asserts or source paths | code |
| H5 | Image serves | both models; a strap on PC15 is read at start-up (`0x0800B044`) | code |

The MCU family is inferred from the SRAM size and the set of STM32F1 peripheral base addresses referenced by the
code (below); no part number is printed in the image.

## Chips

Peripheral blocks by the base addresses the code references (no part is named in the image).

| ID | Part / block | Role | Address | Tag |
|---|---|---|---|---|
| C1 | USB full-speed device | class-compliant USB-MIDI; product ID `0404` for the 2S, `0405` for the MiniBrute 2 | `0x40005C00` (start-up code `0x0800D104`, `0x0800D1A0`) | code |
| C2 | FLASH interface | writes the calibration, the USB serial text and the update marker | `0x40022000` | code |
| C3 | RCC | clocks | `0x40021000` | code |
| C4 | GPIO ports | panel I/O, CS lines, the model strap | `0x40010800` (A), `0x40010C00` (B), `0x40011000` (C), `0x40011400` (D) | code |
| C5 | USART1 | 5-pin DIN MIDI | `0x40013800` | code |
| C6 | ADC1 / ADC2 / ADC3 with DMA | pads and analogue controls (set-up `0x0800C19C`) | `0x40012400`, `0x40012800`, `0x40013C00` | code |
| C7 | key shift registers | 22 keys in 4 bytes, read over SPI2 (`0x0801BCCC`, `0x0801E678`) | on SPI2 | code |
| C8 | SPI1 | a DMA stream with its chip-select pulses on port B (set-up `0x0801F4B0`); probably the CV DAC | `0x40013000` | code; inferred (the DAC) |
| C9 | SPI2 | serial flash (chip select PA8; ID bytes `62 06 13`) and the panel shift registers | `0x40003800` | code |
| C10 | internal DAC | switched off by the factory test; its use was not traced | `0x40007400` | code |
| C11 | display | four characters of 14 segments with dots, 60 segments; character table `0x08022E6C` | – | code |

## Memory map

Flash, base `0x08004000`; `0x08000000` to `0x08003FFF` is not in the update file.

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0x08004000` | vector table (SP `0x2000C000`, reset `0x0800DD2D`, default handler `0x0800DD75`) | code |
| M2 | `0x08010498` / `0x080102F4` / `0x08010200` | SysEx dispatch / writes / reads | code |
| M3 | `0x0800ED64` / `0x0800E84C` | pattern data read / write | code |
| M4 | `0x08010DBC` | receive state machine (jump table `0x08010DD0`, finalise `0x08010D24`, value table `0x08010D5A`, answer header `0x080115E4`, serialiser `0x08011610`, byte input `0x08011938`) | code |
| M5 | `0x080117B4` / `0x08011784` / `0x08011814` | Identity Reply builder / header / transmit | code |
| M6 | `0x0800FC54` / `0x0800FBEC` | note-in / note priority | code |
| M7 | `0x0800F914` / `0x0801B8F8` | LED or group by id (table from `0x080229E0`) / single LED | code |
| M8 | `0x0800A904` | settings defaults (id = byte offset) | code |
| M9 | `0x08006120` | flash unlock; used by `0x08020908` and `0x0802088C`, which SysEx can reach, and by `0x08020B3C` (power-on only) | code |
| M10 | `0x0800B84C` | `main()`, with the power-on combinations at `0x0800BDD6` | code |
| M11 | `0x08023174` / `0x08023184` / `0x08023194` | step-encoder acceleration tables; the pad curves are computed (`0x0801DFD0`), not stored | code |
| M12 | `0x08025478` | twelve 16-bit values `0x8000·2^(n/12)`; envelope and LFO tables follow | code |
| M13 | `0x080230A8` (demo names `0x08023114`) | label table for the display | code |
| M14 | `0x080229C0` | `Rst ` and `Calb`, shown by the two power-on combinations | code |
| M15 | `0x08025C0C` | USB device descriptor (VID/PID at `0x08025C14`, ID patched at start-up); name template `0x08025C24`; names `0x08022994` (2S), `0x080229AC` (MiniBrute 2) | code |
| M16 | `0x08025DD0` / `0x0802BFFE` | end of content / image checksum | code |

## Sources

No schematic or service manual; addresses are from the firmware image. See [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md).
