# Oberheim Matrix-1000: hardware

The connectors are from Oberheim's owner's manual (documented). No service manual was used. Chips and addresses come
from others' readings of the 1.11 program and the schematics, and from two emulators: the
[ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000) documentation, the
[MTRX-1K](https://github.com/gprmusicproject/mtrx-1k) emulator and [gligli/m1k-emu](https://github.com/gligli/m1k-emu)
(all reported). [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm) redrew the schematics, published on
[untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio Output | out | 1/4" jack | mono unbalanced | line level; the only audio output (documented) |
| IO2 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | Out can echo In (Extended Function 2) (documented) |
| IO3 | Mains | in | IEC-style receptacle | 95–120 or 200–230 V AC, 50–60 Hz, 55 W | voltage switch under the unit; fuses 500 mA or 250 mA fast (documented) |
| IO4 | Volume | — | knob | | front panel (documented) |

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

Digital control, analogue voices: the 6809 sets each voice's DCO pitch through timer chips and every other control
voltage through one DAC and sample-and-holds (reported).

```mermaid
flowchart LR
  midi([MIDI In]):::ext -.-> acia["MC68B50 ACIA"]:::dig
  acia -.-> cpu["6809, 2 MHz; 32 KB EPROM; 32 KB battery RAM; 64 KB patch EPROM"]:::dig
  panel([keypad, LEDs]):::ext -.-> cpu
  cpu -.-> tmr["4 x 82C54 DCO timers"]:::dig
  cpu -.-> dac["12-bit DAC"]:::conv
  dac -.-> sh["4051/4053 multiplexers, sample-and-holds"]:::ana
  tmr -.-> v["6 x CEM3396 voice chips"]:::ana
  sh -.-> v
  v --> sum["summing, VCA, volume"]:::ana --> out([Audio Output]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 6809, stock firmware

The voices are analogue; the 6809's program makes every modulation (reported:
[Tauntek code notes](http://www.tauntek.com/codeinfo.txt), [ugufru](https://github.com/ugufru/oberheim-matrix-1000)).

```mermaid
flowchart LR
  rx["MIDI ring, parser"]:::dig -.-> patch["patch, matrix buses"]:::dig
  patch -.-> build["update stack builder"]:::dig
  mods["3 envelopes, 2 LFOs, 2 ramps, tracking, portamento"]:::dig -.-> stack
  build -.-> stack["per-voice update stack, about 50 Hz"]:::dig
  stack -.-> pitch["DCO timer counts"]:::dig
  stack -.-> cv["CV values to the DAC"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[GliGli's 1.16](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html) and
[Tauntek's 1.20](http://www.tauntek.com/Matrix1000Firmware.htm) keep the same blocks; they change how the update stack
is rebuilt and add a unison detune offset per voice (reported).

```mermaid
flowchart LR
  rx["MIDI parser"]:::dig -.-> patch["patch"]:::dig
  patch -.-> part["partial stack rebuild (1.20) or last-of-burst (1.16)"]:::dig
  cc94["CC 94 detune"]:::dig -.-> stack
  part -.-> stack["per-voice update stack"]:::dig
  stack -.-> out["timers, DAC"]:::dig
  rx -.-> disp["value on display (1.20)"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Oscillators | two DCOs a voice inside the CEM3396; pitch from a timer counter per DCO, waveshape (saw to triangle) and pulse width by CV | analogue, clocked by digital timers | documented (the patch fields); reported, the chips ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| K2 | Filter | 4-pole low-pass in the CEM3396, cutoff, resonance and FM by CV | analogue | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| K3 | Amplifiers | two VCAs a voice | analogue | documented |
| K4 | Envelopes, LFOs, ramps, tracking, portamento | computed by the 6809 for each voice and written as CVs | digital (6809) | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| K5 | Modulation matrix | ten buses of source, amount, destination, built into the update stack | digital (6809) | documented (buses); reported (mechanism) |
| K6 | CV path | one DAC, written as two bytes, steered by multiplexers into 64 sample-and-holds (8 per voice and 16 for balance and resonance) | converter, analogue | reported ([gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| K7 | Calibration | a comparator on the voice output read through the ACIA's CTS input, timed by the system timer | analogue, digital | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm), [ugufru](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/autotune-selftest.md)) |
| K8 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 6809, 2 MHz E clock from an 8 MHz crystal; soldered in | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/)) |
| P2 | Program memory | 32 KB EPROM (27C256), socketed | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html)) |
| P3 | RAM | 32 KB, battery backed | reported ([gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| P4 | Sound engine | six analogue voices, one CEM3396 each; 1000 patches, 200 writable | documented (voices, patches); reported (chip) |
| P5 | Display, panel | 3-digit LED display with dots; Select, Bank Lock, Enter, +, −, keys 0–9; mode LEDs | documented |
| P6 | Size | 1U, 4.2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 6809 | CPU | — | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H2 | 27C256 (U804) | system program | 8000–FFFF | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H3 | 27C512 | factory patches | 2000–3FFF window, page by 1D80 | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H4 | 43256 SRAM | patches 000–199, work RAM | see A7–A8 | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| H5 | 4 × 82C54 | twelve DCO clocks | 0000, 0400, 0800, 0C00 | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H6 | 82C54 | system tick (IRQ from counter 2), calibration timing (counter 1) | 1600 | reported ([gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| H7 | MC68B50 ACIA (U809) | MIDI, 8N1 ÷16 from a 500 kHz clock; FIRQ | 1406–1407 | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H8 | DAC (AM6012 or DAC312, 12 bit) | all CVs | 1000–13FF | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| H9 | 6 × CEM3396 | voices | — | reported ([ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |

## Memory map

From others' code readings of 1.11 and from [MTRX-1K](https://github.com/gprmusicproject/mtrx-1k) (reported). Where the
two differ it is said.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | 0000–0FFF | four DCO timer chips, registers +0 to +3 each, write-only | reported |
| A2 | 1000–13FF | DAC and sample-and-hold selection: each write latches the channel, even bytes the high half, odd the low | reported ([gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| A3 | 1400–15FF | ACIA, status 1406, data 1407 | reported |
| A4 | 1600–17FF | system timer | reported |
| A5 | 1800–1BFF | keys: 1800 bits 0–7 keys 0–7; 1801 bits 8, 9, ENTER, −, +, Bank Lock, Select | reported ([gligli/m1k-emu](https://github.com/gligli/m1k-emu)) |
| A6 | 1C00–1FFF | output latches: 1D00 voice control (mute, sync), 1D80 bank latch, LED and display latches | reported |
| A7 | 2000–3FFF | patch EPROM page, chosen by 1D80 bits 0–2 | reported |
| A8 | 4000–7FFF | battery RAM: [MTRX-1K](https://github.com/gprmusicproject/mtrx-1k/blob/main/source/matrixLib/matrixHardware.cpp) puts a fixed 8 KB at 4000 and a page chosen by the bank latch at 6000; [ugufru](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/hardware/memory-map.md) places RAM at 6000 in four pages and an empty expansion EPROM socket at 4000 | reported; the two readings differ |
| A9 | 8000–FFFF | system EPROM; vectors at FFF0 | reported |
| A10 | 6000 + n×300 | six voice blocks built at reset | reported ([ugufru, boot](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/boot-init.md)) |
| A11 | `0x7237` | the edit buffer, where opcode 0D loads a patch; a matrix bus written by 0B lands at offset 60 hex + bus × 3 | code |
| A12 | `0x74A5`, `0x752A`, `0x752D` | SysEx receive and edit flags; `0x752D` is the edit state set by opcode 08 | code; the roles inferred |
| A13 | `0x79F9` | RAM vector for the IRQ code, set at init | code |
| A14 | `0x7AD7` | the current patch base, bank × 100 | code |

## Sources

The owner's manual for the connectors; others' code readings and emulators for everything else. Full list in
[sources.md](https://wiki.jamtronix.com/matrix-1000/sources/index.md).
