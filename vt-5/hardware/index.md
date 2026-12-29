# Fairlight Voicetracker VT-5: hardware

From the June 1986 review in [International Musician & Recording World](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)
and [Greg Holmes's Voicetracker page](https://ghservices.com/gregh/fairligh/voicetra.htm). No service manual,
schematic or board photo was found; the only chips named anywhere are the 68008 CPU and the two PROMs. Whether the
unit is a rack or a desktop box, and its size, are not stated in any source found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio input | in | not stated | mono, microphone or line: a rear switch has two mic and two line settings; level by a thumbwheel, with peak and gate lights | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| IO2 | Audio through outputs | out | not stated | the input passed straight through, for the mixer | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO3 | VCA input | in | not stated | an audio source shaped by the tracked envelope | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO4 | Control outputs: pitch, gate, envelope, brightness, purity | out | not stated | 0 to +5 V each; pitch at 1 V per octave | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO5 | MIDI IN, OUT, THRU | in, out | 5-pin DIN (inferred) | MIDI | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO6 | Footswitches | in | jacks, number not stated | switch; their functions can be assigned | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO7 | Serial port | in, out | not stated | RS-232, set up on the monitor menu; for a computer | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| IO8 | Video output | out | not stated | NTSC or PAL monitor or TV, 320 × 200 | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| IO9 | Synth and headphone output | out | not stated | the built-in synth through its VCA; mono; level by a control on the side panel, which also sets the headphones | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845); mono from [an owner's review on Audiofanzine](https://en.audiofanzine.com/fairlight/VT5/)) |
| IO10 | Power | in | not stated | not stated; a 2012 sale included a transformer | reported ([MATRIXSYNTH](https://www.matrixsynth.com/2012/02/fairlight-voicetracker-vt-5.html)); polarity not stated |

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

Analogue at the input, the control outputs and the synth; the pitch tracking is done by the 68008 (inferred: no other
processor is named, and the software is 68008 assembler). Boxes other than the CPU and PROMs are inferred from the
features.

```mermaid
flowchart LR
  inp([audio input]):::ext --> pre["mic/line stage"]:::ana --> adc["input converter, not identified"]:::conv
  adc -.-> cpu["Motorola 68008, 8 MHz"]:::dig
  prom["2 x 32 KB PROM, rev 8.0"]:::dig -.-> cpu
  panel([button matrix, footswitches]):::ext -.-> cpu
  cpu -.-> midi([MIDI OUT]):::ext
  cpu -.-> dac["CV converter"]:::conv -.-> cv([5 control outputs]):::ext
  cpu -.-> vid["video generator"]:::dig -.-> mon([video out]):::ext
  cpu -.-> syn["synth: 2 DCO, DCF, VCA"]:::ana --> out([synth, headphones]):::ext
  inp --> thru([through outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 68008, stock firmware

The program has not been read; this is what the sources say it does.

```mermaid
flowchart LR
  subgraph CPU["68008 program, as described"]
    direction LR
    zc["zero-crossing autocorrelation"]:::dig -.-> sp["speed: 32, 8 or 2 cycles"]:::dig
    sp -.-> q["semitone quantise, octave shift"]:::dig
    q -.-> h["harmony, up to 7 notes"]:::dig
    zc -.-> tim["amplitude, brightness, purity"]:::dig
  end
  a([input samples]):::ext -.-> zc
  h -.-> m([MIDI, CV, synth]):::ext
  tim -.-> m
  class CPU box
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
| K1 | Pitch detection | autocorrelation of zero crossings (Warrender's US patent 4,429,609, 1984); about 1 ms plus several cycles of the input; one note at a time, no chords | digital, on the 68008 (inferred) | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| K2 | Response speed | slow, medium or fast: 32, 8 or 2 cycles of the input; the reviewer found the lag depended on the pitch | digital | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| K3 | Timbre analysis | dynamics, brightness and purity (breathiness) from the harmonic content, to MIDI and the CV outputs | digital | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| K4 | Harmony | up to seven notes in a chosen scale; six set-ups switched live | digital | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| K5 | Built-in synth | two programmable oscillators (single, PWM, detuned, LFO) and a filter in rev 8.0; the 1986 review heard a fixed basic sound | digital control | code; reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| K6 | Display | the pitch as a scrolling trace against an on-screen keyboard or a number scale, with zoom down to two semitones, level in dB, brightness, purity, pitch error in cents and a visual metronome; up to 48 s held to scroll back | digital, video | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| K7 | Sampling | none: the 48 s held is pitch data, not audio | — | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68008, 8 MHz; the review calls it a 32-bit processor, which fits the 68008's 32-bit registers on an 8-bit bus | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)); the fit inferred; code (68000 code on an 8-bit bus: the two PROMs are not interleaved) |
| P2 | Program memory | two 32 KB PROMs, rev 8.0 | reported (the [collection](https://archive.org/details/vintage-synth-firmware-collection)'s file list) |
| P3 | RAM | not known; at least enough for 48 s of pitch history (inferred) | not known |
| P4 | Display | none on the unit beyond LEDs; a monitor or TV is needed for the full feature set, 320 × 200 | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845), [Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| P5 | Controls | a matrix of buttons for five functions; input switch and thumbwheel; output level | reported ([IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |
| P6 | Form, size | not stated in any source found; the code drives a TV or monitor and a button matrix, so very probably a desktop box; a prototype front plate is reported on one unit | code; inferred (the box); reported ([MATRIXSYNTH](https://www.matrixsynth.com/2012/02/fairlight-voicetracker-vt-5.html)) |
| P7 | Price | US$2495 (1985); about £2,000 (1986) | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm), [IM&RW](https://www.muzines.co.uk/articles/fairlight-voicetracker/6845)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68008, 8 MHz | the CPU: tracking, display, MIDI, panel | — | reported ([Holmes](https://ghservices.com/gregh/fairligh/voicetra.htm)) |
| H2 | PROM "vt5r1 rev 8.0 12-86", 32 KB | program, from `0x0000` | not known | code |
| H3 | PROM "vt5r2 rev 8.0 12-86", 32 KB | program, from `0x8000` | not known | code |
| H5 | Two ACIAs | MIDI, and the serial printer port | `0x78000`, `0x78004` | code |
| H6 | 6845-type video controller | the screen, 16 KB framebuffer | `0x70000` | code |
| H4 | Input converter, CV converter, video generator, synth chips | not identified | — | inferred (the features need them) |

## Memory map

From the rev 8.0 code: one flat 64 KB program, no banking.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x7FFF` | `vt5r1`: vectors, start-up, main program | code |
| A2 | `0x8000`–`0xFFFF` | `vt5r2` | code |
| A3 | `0x10000` up | RAM: stack at `0x12000`, the warm-boot word, the MIDI receive ring `0x10F48`–`0x10FC7` | code |
| A4 | `0x18000`, `0x38000` | the pitch detector | code |
| A5 | `0x40000`, `0x48000`, `0x60000` | the internal synth; the serial baud divisor at `0x60014` | code |
| A6 | `0x50000`, `0x58000` | the panel's button matrix: row read, column select | code |
| A7 | `0x70000`, `0x70002` | the video controller (6845 type) | code |
| A8 | `0x78000`–`0x78002` | the MIDI ACIA (status, data) | code |
| A9 | `0x78004`–`0x78006` | the serial ACIA (status, data) | code |
| A10 | `0x80000` | the framebuffer, 16 KB | code |

## Sources

The review and the owner's page for I/O and features; the collection's file list for the PROMs. Details in
[sources.md](https://wiki.jamtronix.com/vt-5/sources/index.md).
