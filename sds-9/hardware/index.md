# Simmons SDS 9: hardware

From an [owner's redrawn schematic set](https://archive.org/details/sm_SDS9-schematics) (2004–2006: power supply,
computer, pad inputs, input multiplexer, two CV demultiplexers, MIDI, each voice, outputs), which this page tags
reported, and the [user guide](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) and reviews (documented and
reported). Simmons's own service schematics cover only the power supply, by the set's introduction (reported). The
addresses come from reading that set's decoder; the program's use of them is tagged code (main program 6.0, read off
line; the image itself could not be re-checked byte by byte for this page).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Trigger inputs, channels 1–5 (bass, snare, three toms) | in | 1/4" jacks; snare a stereo jack | pad piezos; the snare's stereo lead carries head and rim, a mono lead loses the rim | documented |
| IO2 | Individual outputs | out | 1/4" jacks | mono, one per drum; the snare's is a stereo jack: snare and rim apart, or mixed on a mono lead | documented |
| IO3 | Mix output | out | 1/4" jack | mono mix of all five drums, by the individual level controls and the mix level | documented |
| IO4 | Stereo output | out | 1/4" stereo jack | a stereo mix | documented |
| IO5 | Headphones | out | 1/4" stereo jack | 600 Ω phones recommended | documented |
| IO6 | Foot Select | in | 1/4" jack | footswitch, wired as the kit select button | documented |
| IO7 | MIDI IN, OUT | in; out | 5-pin DIN | MIDI, on the 8031's serial port at 31,250 baud | documented; reported (the 8031); code (the baud rate, [B3](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#B3)) |
| IO8 | Tape In, Out | in; out | jacks | cassette dump of kits and settings; tape in joins MIDI in at the serial port's receive pin, gated off by a latch bit ([A6](#A6)), and tape out is a filtered copy of MIDI out | documented; reported (the circuit: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| IO9 | Trigger inputs for sequencers | in | not stated | for non-MIDI drum programmers | reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| IO10 | Mains | in | three-core lead | 240, 220, 115 or 100 V as labelled; earthed | documented |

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

The computer and converters are digital; the toms, filters, envelopes and mixing are analogue. From the
[owner's schematic](https://archive.org/details/sm_SDS9-schematics) (reported).

```mermaid
flowchart LR
  pads([5 pads, 7 knobs]):::ext --> adc["4067 mux, ZN427 ADC"]:::conv -.-> cpu["8031, 12 MHz; 27128; 6116"]:::dig
  panel([buttons, display, MIDI, tape]):::ext -.-> cpu
  cpu -.-> dac["ZN428 DAC, 4051 demuxes, S&H"]:::conv
  dac -.-> toms["3 analogue tom voices"]:::ana
  dac --> bass["bass: software audio, filter"]:::ana
  cpu -.-> snare["snare and rim: counters, sound EPROMs, DAC0800"]:::conv
  toms --> mix["outputs and mixing"]:::ana
  bass --> mix
  snare --> mix
  mix --> outs([outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 8031, stock firmware

From the guide and reviews (documented and reported); the MIDI note path to the bass audio output at `0x4006` is code read against the schematic.

```mermaid
flowchart LR
  hit([pad hit level]):::ext -.-> kit["kit: per-drum parameters"]:::dig
  kit -.-> cv["control voltages: pitch, sweep, decay, balance"]:::dig
  kit -.-> trig["trigger pulses, 2-skin switch"]:::dig
  kit --> bass["bass thump and click samples to the DAC"]:::conv
  kit -.-> echo["echo: retriggers at lower levels"]:::dig
  kit -.-> midi["MIDI notes out"]:::dig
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
| K1 | Bass drum | "thump" and "click" with amount, pitch and length; produced by the CPU through the DAC, then a filter | digital, the 8031 and ZN428 | documented; reported (the path: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K2 | Snare, rim, cross-stick | 8-bit samples from EPROM played by a voltage-controlled clock and counters into a DAC0800; filter pitch, resonance and sweep, sample pitch and bend, decay, snare/rim balance; two rim sounds, A and B, picked by a PROM Select control. [Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359) puts A and B on one rim EPROM; the schematic draws the rim player with two sockets, IC29 and IC30, the rim-select line choosing between them | analogue clock and envelope, 8-bit converter | documented (the controls); reported (one EPROM: the review; two: the [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K3 | Toms | analogue: filter pitch and sweep, tone pitch, bend, decay, noise/tone balance, click; a second, unrelated tone for a double-headed sound; Copy Tom copies the high tom to the others at lower pitches | analogue | documented; reported (a CEM3394 on each tom voice, the high tom's at IC36: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K4 | Echo | repeats retrigger the drum at falling levels, counted from the last hit, so they stay in time | the 8031 | reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| K5 | Noise | a transistor noise source into an LM301 | analogue | reported |
| K6 | Clock | a 555 at about 1 kHz: the CPU's external interrupt 0, and a sawtooth used by the envelopes | analogue | reported; code (the handler, [I2](#I2)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel 8031, 12 MHz crystal | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| P2 | Program memory | 27128 EPROM, 16 KB | reported |
| P3 | RAM | 6116, 2 KB, backed by a 3.6 V battery | reported |
| P4 | Sound EPROMs | snare and rim: 2764 or 27128 (8 or 16 KB) by a switch, behind a hatch on top of the unit | documented; reported (the parts) |
| P5 | Kits | 20 factory (banks A–D × 5) and 20 user | documented |
| P6 | Display | one 7-segment digit for the kit, LEDs for bank and mode | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8031 (IC46) | CPU; serial port for MIDI | — | reported |
| H2 | 27128 (IC47) | program EPROM | program space | reported |
| H3 | 6116 (IC48) | battery-backed RAM; its select is held off while the supply fails (IC62) | `0xE000`–`0xFFFF` | reported |
| H4 | 74LS373 (IC57) | address latch | — | reported |
| H5 | 74LS138 (IC70) | address decoder on A13–A15, always enabled, for program and data space alike | eight 8 KB blocks ([Memory map](#memory-map)) | reported |
| H6 | 8255 (IC45) | port A the LEDs for each channel's programme (D9–D19) and the prog and midi mode LEDs (D2, D3), port B the 7-segment display, port C the buttons (five function keys, MODE, BANK SELECT, KIT SELECT and the footswitch) | `0x8000`–`0x8003` | reported |
| H7 | 74LS374 (IC59) | output latch: LEDs D20–D23 (marked not fitted on the schematic), 2-skin on/off, bass trigger, tape disable; the play and bank A–D LEDs hang on the 8031's port 1 | `0xA000` (write) | reported |
| H8 | 4067 (IC50), 74LS175 (IC51), ZN427 (IC54) | input multiplexer, its address latch, 8-bit ADC: six hit levels and seven knobs; the ADC's end-of-conversion goes to P3.3 | `0x6000`–`0x600F` | reported |
| H9 | ZN428 (IC60), 74LS374 (IC58), 74LS156 (IC61), 4051 × 5 (IC64–IC68) | 8-bit DAC and the demultiplexers that hold its outputs as control voltages, trigger pulses and the bass audio | `0x4000`–`0x4027` (write) | reported |
| H10 | 4024, 4040, 2764/27128 (IC25), DAC0800 (IC26) | snare voice; the rim voice the same, with two sound EPROMs (IC29, IC30) and a DAC0800 (IC31); each restarts from the 8031's P3.4 (snare) and P3.5 (rim) | — | reported |

## Memory map

Read off the [owner's schematic](https://archive.org/details/sm_SDS9-schematics)'s decoder (reported): a 74LS138 on A13–A15 with its enables tied active, so every 8 KB block is
selected whether the 8031 is fetching code or running `MOVX`. Code space and data space share the decode; the
EPROM answers only to `/PSEN`, the rest only to `/RD` and `/WR`.

| ID | Range | Device | How it is used | Tag |
|---|---|---|---|---|
| A1 | `0x0000`–`0x3FFF` | 27128 program EPROM (blocks 0 and 1) | the program; output enable on `/PSEN` | reported |
| A2 | `0x4000`–`0x5FFF`, write | ZN428 DAC and five 4051 demultiplexers | a write latches the low six address bits into a 74LS374 (IC58) and the data byte into the ZN428: bits 0–2 pick the 4051 output, bits 3–5 pick the 4051 through a 74LS156 (0 to 3 for IC64 to IC67, 4 for IC68). The 40 outputs are `0x4000`–`0x4027` ([A7](#A7)) | reported; code (the program uses `0x4000` and writes `0x4006`) |
| A3 | `0x6000`–`0x7FFF` | 4067 input multiplexer, 74LS175 (IC51), ZN427 ADC | any access latches A0–A3 as the 4067 channel; a write starts a conversion; a read returns the last result. Channels: 0 bass hit, 1 snare hit, 2 rim hit, 3 high, 4 medium and 5 low tom hits, 6–12 the seven programme knobs, 13–15 unused (15 is tied to ground) | reported; code (the program reads `0x6000`–`0x600F`, `0x600F` most often) |
| A4 | `0x8000`–`0x9FFF` | 8255 (IC45) on A0–A1 | `0x8000` port A: the six channel programme LEDs and the prog and midi LEDs; `0x8001` port B: the 7-segment digit; `0x8002` port C: the eight buttons and the footswitch; `0x8003` the control register | reported; code (the program uses `0x8000`–`0x8002`, and writes `0x8002`, the button port, often: an open question, [Q4](https://wiki.jamtronix.com/sds-9/boot-and-firmware/index.md#Q4)) |
| A5 | `0xA000`–`0xBFFF`, write | 74LS374 (IC59) output latch | see [A6](#A6) | reported; code (the program writes `0xA000`) |
| A6 | `0xA000` bits | IC59's outputs | bits 0–3: LEDs D20–D23, drawn as not fitted; bit 4: 2-skin on/off for the toms; bit 5: the bass-trigger LED (D18); bit 6: tape disable (blocks tape in from the receive pin); bit 7: unused | reported |
| A7 | `0x4000`–`0x4007` | the first demultiplexer (IC64) | `0x4000` bass switch; `0x4001` snare trigger pulse; `0x4002` rim trigger pulse; `0x4003`, `0x4004`, `0x4005` high, medium and low tom trigger pulses; `0x4006` the **bass audio**; `0x4007` a control voltage to IC11. `0x4008`–`0x4027` (IC65 to IC68) hold the voices' other control voltages, among them each drum's decay | reported |
| A8 | `0xC000`–`0xDFFF` | nothing | the decoder's output 6 is not connected | reported |
| A9 | `0xE000`–`0xFFFF` | 6116 battery RAM, 2 KB | mirrored four times (only A0–A10 reach it); the program's variables at `0xE293`, `0xE29A`, `0xE2A1` and in `0xE47x`–`0xE50x` are RAM, not I/O | reported; code (the addresses used) |

### Ports and interrupts

| ID | Pin or vector | Use | Tag |
|---|---|---|---|
| I1 | P1.0–P1.2 | address a 4051 (IC19) on the pad inputs' peak-hold stages, by the drawing a discharge of the selected channel's held level (inferred); the program writes P1 keeping the top five bits | reported; code (the masked write) |
| I2 | P1.3–P1.7 | the play LED and the bank A–D LEDs | reported |
| I3 | P3.0, P3.1 | serial receive (MIDI in, or tape in when not disabled) and transmit (MIDI out and tape out) | reported |
| I4 | P3.2, external interrupt 0 (`0x0003` → `0x1034`) | the 555's 1 kHz clock | reported (the wire); code (the vector) |
| I5 | P3.3, external interrupt 1 (`0x0013`) | the ADC's end of conversion; the vector is empty, so the program presumably polls the pin | reported (the wire); code (the empty vector); inferred (polling) |
| I6 | P3.4, P3.5 | snare reset and rim reset: they restart the sample players | reported |
| I7 | timer 0 (`0x000B` → `0x0625`) | an internal tick, timer 0 in mode 2 | code |
| I8 | timer 1 (`0x001B`), serial (`0x0023` → `0x3571`) | timer 1 is the baud generator, with no handler; the serial handler is the MIDI input and output | code |

## Sources

An owner's redrawn schematic set, the user guide and reviews. Full list in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md).
