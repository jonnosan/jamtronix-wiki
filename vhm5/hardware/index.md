# DigiTech VHM5 Vocalist: hardware

From DigiTech's [owner's manual](https://web.archive.org/web/20050129122848/http://digitech.com/ftp_mirror/PDFs/Discontinued%20Products/Manuals/VHM5.pdf)
(documented), the [Sound On Sound review of October 1991](https://www.muzines.co.uk/articles/digitech-vhm5/7504)
(reported) and the note that accompanies the public ROM images in the
[firmware collection](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)
(reported). No schematic or service manual was found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mic In | in | XLR | mono balanced, about 2.2 kΩ, with a preamp | level switch +4 dB or −10 dB, shared with Line In; documented |
| IO2 | Line In | in | 1/4" jack | mono unbalanced, about 24 kΩ | documented |
| IO3 | Left Out | out | 1/4" jack | mono unbalanced line: the voice with harmonies 1 and 2; everything when Right Out is empty | documented |
| IO4 | Right Out | out | 1/4" jack | mono unbalanced line: the voice with harmonies 3 and 4 | documented |
| IO5 | Line Out | out | 1/4" jack | mono unbalanced: the dry input only, not set by the panel faders | documented |
| IO6 | Headphones | out | 1/4" stereo jack | stereo (two channels on one jack): voice and all four harmonies | documented |
| IO7 | Footswitch | in | not stated | DigiTech FS 300, three switches: program or song-list up and down, bypass | documented |
| IO8 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | documented |
| IO9 | Power | in | not stated | DigiTech's own AC adaptor only; voltage and polarity not stated | documented |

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

Analogue in and out around 16-bit conversion at 31.25 kHz, with 24-bit processing between (documented). The DSP is
custom and microcoded (inferred from two microcode PROMs); the host CPU is not named in any source found.

```mermaid
flowchart LR
  ins([Mic In, Line In]):::ext --> pre["mic preamp, level switch"]:::ana
  pre --> adc["16-bit ADC, 31.25 kHz"]:::conv
  adc --> dsp["microcoded DSP, 24-bit"]:::dig
  ucode["2 × CY7C281 microcode PROMs, U24 and U25"]:::dig -.-> dsp
  cpu["host CPU, not identified; 27C512 program EPROM"]:::dig -.-> dsp
  panel([LCD, keys, keyboard, faders]):::ext -.-> cpu
  midi([MIDI In, Out, Thru; footswitch]):::ext -.-> cpu
  dsp --> dac["16-bit DAC"]:::conv
  dac --> outs["output mix by faders"]:::ana
  outs --> jacks([Left, Right, phones]):::ext
  pre --> dry([Line Out, dry]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

```mermaid
flowchart LR
  voice([sung note]):::ext --> track["pitch tracking; Signal Lock LED"]:::dig
  keys([keyboard, MIDI notes, chords]):::ext -.-> rule["harmony rule: scalic, chordal, vocoder, pitch correct"]:::dig
  track --> rule
  rule --> shift["up to four shifted voices: detune, vibrato, random pitch, portamento"]:::dig
  synth["cue synth"]:::dig --> mix["voice and harmony mix"]:::dig
  shift --> mix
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
| K1 | Scalic harmony | each harmony a set number of scale steps from the sung note, in a key and one of the scale types | digital, the DSP | documented |
| K2 | Chordal harmony | harmonies taken from the tones of a chord type and root, up to four voices above or below | digital | documented |
| K3 | Vocoder | the voice is shifted to the notes played, one or more voices | digital | documented |
| K4 | Pitch correction | automatic: to the nearest scale tone; manual: to the note held, the voice unchanged when none is held; portamento attack and release apply in this mode only | digital | documented |
| K5 | Humanising | per-harmony detune in cents, vibrato speed, depth and delay, random pitch, portamento | digital | documented |
| K6 | Cue synth | an internal synth sounds the keyboard's notes for a starting pitch, or plays voice and harmonies to preview a program | digital | documented |
| K7 | Gate and sibilance | a harmony gate threshold mutes harmonies under a level; an "ess" sensitivity setting decides when sibilants are treated as unpitched | digital | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | an 8052-class 8051: Timer 2 is the MIDI baud clock (31,250 baud, serial mode 1) | code |
| P2 | Program memory | 27C512 EPROM, 64 KB (v1.02 or v1.09), the whole code space, unbanked | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)); code (the map) |
| P3 | DSP | custom, microcoded, from two CY7C281 PROMs (1 KB each, fast, 24-pin) | reported (the PROMs); inferred (custom) |
| P4 | Conversion | 16-bit linear at 31.25 kHz; 24-bit processing | documented |
| P5 | Bandwidth | 30 Hz–12 kHz processed; 30 Hz–30 kHz dry | documented |
| P6 | Noise, distortion | S/N over 88 dB A-weighted; THD under 0.03% | documented |
| P7 | Levels | input +12 dBm or −8 dBm maximum by the switch; output +8 dBm (five-part harmony), +3 dBm (pitch correction) | documented |
| P8 | Programs | 128 editable and 128 factory, four variations each; 128 song lists of 32 steps | documented |
| P9 | Panel | 2 × 20-character backlit LCD; 12-note keyboard with key LEDs; four variation buttons with LEDs; cross-shaped Parameter pad; Program, Utility, Store and Harmony Mute buttons; input, effect and voice level controls; level and Signal Lock LEDs | documented |
| P10 | Form | desktop, smaller than a magazine page | documented (the manual calls it a table-top package); reported ([Sound On Sound](https://www.muzines.co.uk/articles/digitech-vhm5/7504), the size) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 27C512 | program EPROM, labelled "VHM5 Ver 1.02" with IVL and 1991, or "VHM5V1.09" | not known | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_vhm-5.zip/digitech_vhm5.txt)) |
| H2 | CY7C281 (U24) | DSP microcode ROM A, 1 KB, labelled 1.00A | DSP's own bus | reported |
| H3 | CY7C281 (U25) | DSP microcode ROM B, 1 KB, labelled 1.00B | DSP's own bus | reported |
| H4 | CPU | an 8052-class 8051, part not named | — | code |
| H5 | RAM, converters | not named in any source found | not known | not known |

## Memory map

From the code of v1.02. The 8051 has separate code, internal RAM and external RAM spaces.

| ID | Space | Range | Contents | Tag |
|---|---|---|---|---|
| A1 | code | `0x0000`–`0xFFFF` | the EPROM, unbanked; reset at `0x2421` | code |
| A2 | internal RAM | `0xC0`–`0xFF` | the 64-byte MIDI receive ring | code |
| A3 | external | `0x2000`, `0x3000`, `0x7000` | hardware latches set at start-up | code |
| A4 | external | `0x4000` | read by the key scan | code |
| A5 | external | `0xD9FC`, `0xDA7C` | dump blocks of 256 and 16 bytes (very probably the custom scales and chords: inferred) | code |
| A6 | external | `0xEB50`, `0xEB51` | the device number and the two program-change channels | code |
| A7 | external | `0xEB56`, `0xEB78`, `0xEBA5` | the program record's three blocks | code |
| A8 | external | `0xECBF` | the location SysEx commands `00` and `01` write | code |

## Sources

DigiTech's owner's manual, a review and the dump's note. Full list in [sources.md](https://wiki.jamtronix.com/vhm5/sources/index.md).
