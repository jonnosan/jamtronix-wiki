# Casio RZ-1: hardware

Connectors from Casio's owner's manual ([typeset copy](https://manuals.fdiskc.com/flat/Casio%20RZ-1%20owners%20Manualpdf.pdf));
chips and addresses from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp), which runs the
real program with sound, and from [R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)'s write-ups; the ROM placement and the MIDI
and SysEx routines were checked in our read of the program (code). Casio's service
manual ([ManualsLib](https://www.manualslib.com/manual/984885/Casio-Rz-1.html)) was not read.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Line out 1–10 | out | jacks | mono unbalanced; 1 kΩ, at most 0.4 V rms | shared pairs: rim and snare, claps and ride, cowbell and crash, samples 1 and 2, samples 3 and 4 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [Vintage Synth Explorer](https://www.vintagesynth.com/casio/rz-1)) |
| IO2 | Left, right (mix) | out | jacks | two mono unbalanced jacks making a stereo pair | documented |
| IO3 | Phones | out | jack | stereo | documented |
| IO4 | Line in / mic | in | jack | mono; 47 kΩ, sensitivity 0.5 mV; for sampling | documented |
| IO5 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI from the CPU's serial port | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| IO6 | MT | in, out | 8-pin DIN, not MIDI wiring | cassette save, verify, load, with motor control | documented; connector reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-mt-jack/)); motor reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| IO7 | Foot switch | in | jack | start/stop | documented |
| IO8 | Sample tone controls | — | rear knobs | one low-pass control for each pair of samples | reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/RZ1.html)) |
| IO9 | Power | in | mains | 17 W | documented; polarity not applicable to mains |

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

Digital up to the converters; the multiplexed outputs, tone controls and mixer are analogue. Line in is sampled by the CPU's own A/D converter.

```mermaid
flowchart LR
  panel([keys, sliders, LCD]):::ext -.-> cpu["µPD7811, 12 MHz; 4 KB ROM inside; 16 KB program ROM; 8 KB battery RAM"]:::dig
  io([MIDI, MT tape, foot switch]):::ext -.-> cpu
  lin([Line in / mic]):::ext --> adc["CPU's A/D converter"]:::conv --> sram["2 x 8 KB sample RAM, battery"]:::dig
  cpu -.-> pgb["µPD934G B: toms, BD, SD, rim, hats"]:::dig
  cpu -.-> pgc["µPD934G C: claps, ride, cowbell, crash, samples"]:::dig
  rom["2 x 32 KB sample ROMs"]:::dig --> pgb
  rom --> pgc
  sram --> pgc
  pgb --> out["outputs, multiplexed pairs, tone controls"]:::ana
  pgc --> out
  out --> jacks([Line out 1-10, L, R, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the µPD934G, stock firmware

A fixed-function percussion generator: four channels, each playing a stretch of its ROM or RAM when triggered, as [MAME's model](https://github.com/mamedev/mame/blob/master/src/devices/sound/upd934g.cpp) has it; accents and mutes are modelled only as volume there. Where the 10-bit DAC sits between it and the outputs is not shown in the sources read.

```mermaid
flowchart LR
  subgraph G["µPD934G (fixed function)"]
    direction LR
    reg["4 channels: start address, trigger, accent or mute"]:::dig -.-> addr["address counter per channel"]:::dig
  end
  cpu["µPD7811 program"]:::dig -.-> reg
  addr -.-> mem["sample ROM or RAM"]:::dig
  mem --> conv["DAC (10-bit, per MAME)"]:::conv
  class G box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Third-party firmware changes the CPU's program, not the µPD934G: pattern switching while playing, a trim for the
sampler's start delay, accent lock, separate MIDI in and out channels, local off, sample reverse, metronome switch
([R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/), reported). Sound-ROM swaps with 27C256 EPROMs change the
twelve built-in sounds ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/), reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Playback | two µPD934G, four channels each; one carries toms, BD, rim/snare and hats (toms 1/2 and tom 3/BD share a channel, switched by the CPU), the other claps/ride, cowbell/crash and the two sample pairs | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| K2 | Samples | 8-bit signed, mono, 20 kHz; 12 sounds and the click in ROM, four user samples of 0.2 s in RAM, linkable to 0.4 or 0.8 s | digital | documented (counts, times, rate); format reported ([R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/)); 12-bit reported by [Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/RZ1.html) |
| K3 | Converter | a 10-bit DAC, EXK-F19Z2064 | converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| K4 | Sampling | the CPU's 8-bit A/D reads line in; about 12 ms of silence is kept before the trigger point | converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-custom-firmware/)) |
| K5 | Tuning, envelopes, effects | none; the samples can't be retuned | — | reported ([Sound On Sound, May 1986](https://www.muzines.co.uk/articles/sampling-perc/1561)) |
| K6 | Dynamics | accent and mute as three levels | digital | documented |
| K7 | Mixer | ten line outs with a slider each, summed to left and right | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC µPD7811G-120, 12 MHz, its 4 KB ROM in use (mode pins set for 7811); the reset vector and start-up are in that ROM (code) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| P2 | Program memory | 4 KB inside the CPU, and a 16 KB mask ROM | reported |
| P3 | RAM | 8 KB data RAM and 2 × 8 KB sample RAM (µPD4364C), battery backed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| P4 | Sound ROM | 2 × 32 KB (HN613256P), about 1.49 s each | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-pcm-sound-rom-hacking/)) |
| P5 | Sequencer | 100 patterns of 1–99 bars, 20 songs of up to 99 steps; 1/96 resolution; tempo 40–250 | documented |
| P6 | Display | 16 characters, one line, backlit (HD44780) | documented; controller reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| P7 | Size, weight | 430 × 292 × 75 mm, 3.7 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | µPD7811G-120 | CPU; MIDI on its serial port; line in on its A/D | internal ROM `0000`–`0FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp)) |
| H2 | Program mask ROM, 16 KB | the rest of the program; MAME names an HN4872128G25, R-Massive a µPD23C128E-031 | `4000`–`7FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)) |
| H3 | µPD4364C | data RAM, battery | `2000`–`3FFF` | reported |
| H4 | µPD934G (C) | percussion generator: claps, ride, cowbell, crash, samples | written at `8000`–`8FFF` | reported |
| H5 | µPD934G (B) | percussion generator: toms, BD, rim, snare, hats | written at `9000`–`9FFF` (reads there return the keys) | reported |
| H6 | 2 × µPD4364C-15L | sample RAM, battery; shared with H4 | `A000`–`BFFF`, `C000`–`DFFF` | reported |
| H7 | 2 × HN613256P (CM5, CM6) | sound ROMs | on the µPD934G buses | reported |
| H8 | EXK-F19Z2064 | 10-bit DAC | — | reported |
| H9 | HD44780 | LCD controller, on CPU port A | — | reported |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) (reported).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`0FFF` | the CPU's internal ROM: reset, start-up at `00C0`, the vector table | reported; contents code |
| A2 | `2000`–`3FFF` | data RAM (battery) | reported |
| A3 | `4000`–`7FFF` | program mask ROM: the application, the MIDI input routine (`6E03`) and the screen texts at `7C14` | reported; placement and contents code |
| A4 | `8000`–`8FFF` | µPD934G C registers, by address bits 8 and up | reported |
| A5 | `9000`–`9FFF` | keypad read; µPD934G B registers on write | reported |
| A6 | `A000`–`BFFF`, `C000`–`DFFF` | sample RAM 1 and 2 | reported |
| A7 | `E000`–`E001` | LEDs | reported |
| A8 | port B | LCD control, percussion generator reset, metronome trigger, power-on mute, the tom and BD channel switches | reported |
| A9 | port C | MIDI, tape in and out, tape motor, sample-RAM switch, foot switch | reported |

## Sources

Casio's owner's manual; the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/rz1.cpp) and [µPD934G device](https://github.com/mamedev/mame/blob/master/src/devices/sound/upd934g.cpp); [R-Massive](https://zine.r-massive.com/casio-rz-1-firmware-hacking/)'s pages. Full list in [sources.md](https://wiki.jamtronix.com/rz-1/sources/index.md).
