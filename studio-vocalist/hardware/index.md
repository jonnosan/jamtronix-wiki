# DigiTech Studio Vocalist: hardware

From DigiTech's [1997 product page](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm)
(documented), the [Sound On Sound review of August 1995](https://www.soundonsound.com/node/4925530) (reported) and the
note that accompanies the public EPROM image in the
[firmware collection](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)
(reported). No schematic or service manual was found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mic inputs 1 and 2 | in | XLR balanced and 1/4" unbalanced | mono balanced (XLR) or mono unbalanced (jack) | 48 V phantom power; documented |
| IO2 | Line input | in | XLR balanced and 1/4" unbalanced | mono | level reference switchable, +4 dBu or −10 dBV; documented |
| IO3 | Harmony outputs 1–4 | out | XLR balanced and 1/4" unbalanced | mono, one voice each | can be set up as a stereo mix (voices 1 and 2 as right and left); documented; reported (the labels) |
| IO4 | Dry output | out | XLR balanced and 1/4" unbalanced | mono | documented |
| IO5 | Aux send and return | out; in | 1/4" | mono unbalanced | for a compressor, EQ or enhancer in the vocal path; documented |
| IO6 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | reported ([Sound On Sound](https://www.soundonsound.com/node/4925530)) |
| IO7 | Footswitch | in | not stated | steps the song list | documented |
| IO8 | Digital I/O | in; out | option card | AES/EBU and S/PDIF | an optional plug-in module; documented (the option); its connectors not stated |
| IO9 | Mains | in | not stated | internal power supply | voltage and polarity not stated; documented (internal supply) |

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

Analogue preamps and outputs around 18-bit sigma-delta conversion in and 16-bit out (documented); the chips between
are not named in any source found, so the processor is one box.

```mermaid
flowchart LR
  mic([2 mics, line in]):::ext --> pre["mic preamps, phantom power"]:::ana
  pre --> adc["18-bit sigma-delta ADC, 48 kHz"]:::conv
  adc --> dsp["processor(s) not identified: harmony and pitch engine"]:::dig
  eprom["NM27C010 EPROM, 128 KB, v1.02"]:::dig -.-> dsp
  panel([4x20 LCD, 8 soft keys, wheel, 1-octave keyboard]):::ext -.-> dsp
  midi([MIDI In, Out, Thru; footswitch]):::ext -.-> dsp
  dio([digital I/O card, optional]):::ext --> dsp
  dsp --> dac["16-bit DAC"]:::conv
  dac --> outs["4 harmony outs, dry out"]:::ana
  outs --> jacks([XLR and jack outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the processor, stock firmware

```mermaid
flowchart LR
  voice([sung note]):::ext --> track["pitch tracking"]:::dig
  keys([keyboard, MIDI notes]):::ext -.-> mode["harmony type: scalic, chordal, chromatic, vocoder, pitch correct"]:::dig
  track --> mode
  mode --> shift["four pitch-shifted voices, humanised: detune, vibrato, scoop, timing"]:::dig
  shift --> mix["harmony and dry mix"]:::dig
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
| K1 | Harmony | up to four voices, each pitch-shifted to an interval set by a scalic (key), chordal (chord root and type) or chromatic rule; humanised per voice by detune, vibrato, scoop and timing | digital; the processor not named | documented |
| K2 | Pitch correction | the sung note is moved to the note held on the keyboard or sent by MIDI; with no note held, the voice passes unchanged | digital | documented (the feature); reported ([Sound On Sound](https://www.soundonsound.com/node/4925530), the behaviour) |
| K3 | Vocoder | the voice is shifted to the notes played, MIDI-controlled | digital | documented |
| K4 | Song list | a stored list of chord or key changes stepped by the footswitch | digital | documented |
| K5 | Effects | none besides the humanising parameters; the aux loop takes an outboard processor | — | documented (the aux loop); inferred (none built in) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | an Intel 8051-family microcontroller; reset at `0x0000` is `LJMP 0x002E` | code |
| P2 | Program memory | NM27C010 EPROM, 128 KB (v1.02) | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)) |
| P3 | DSP | not identified; separate from the host, and its program is not in the host EPROM; IVL's harmony engine (inferred from the EPROM's IVL label) | code (not in the image); inferred |
| P4 | Conversion | 48 kHz; ADC 18-bit sigma-delta, 128x oversampling; DAC 16-bit | documented |
| P5 | Dynamic range, THD | more than 90 dB A-weighted (92 dB typical); under 0.02% | documented |
| P6 | Programs | 198: 99 user and 99 factory | documented |
| P7 | Panel | 4-line, 20-character LCD; data wheel with acceleration; 8 soft keys; 2 paging keys; one-octave keyboard | documented |
| P8 | Case | 2U, 3.5 × 19 × 6.5 in, 3.5 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NM27C010 | program EPROM, labelled with IVL, 1995 and version 1.02; the host's code, banked | CODE `0x0000`–`0xFFFF` | reported (the [collection's note](https://archive.org/download/vintage-synth-firmware-collection/digitech_studio_vocalist.zip/digitech_studio_vocalist.txt)); code |
| H2 | 8051-family host CPU | panel, display, MIDI, SysEx | — | code |
| H3 | Bank latch | selects the EPROM window seen at CODE `0x8000`–`0xFFFF` | XDATA `0x9008` | code |
| H4 | DSP, RAM | not named; the DSP's program is elsewhere | not known | not known |

## Memory map

From the v1.02 code. The EPROM is 128 KB; the 8051 sees 64 KB of it at once.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | CODE `0x0000`–`0x7FFF` | EPROM `0x00000`–`0x07FFF`, fixed: reset, interrupts, MIDI, the SysEx receiver, the bank routines | code |
| A2 | CODE `0x8000`–`0xFFFF` | one of three windows, EPROM `0x08000`, `0x10000` or `0x18000`, chosen by writing 4, 5 or 6 to the latch | code; inferred (the bit meanings) |
| A3 | EPROM `0x08000` window | main program, dispatch and display (inferred from its strings) | inferred |
| A4 | EPROM `0x10000` window | MIDI, the menus and SysEx texts (inferred from its strings) | inferred |
| A5 | EPROM `0x18000` window | harmony, scale and chord tables (inferred from its strings) | inferred |
| A6 | XDATA `0x9008` | the bank latch; a copy is kept in internal RAM `0x17` | code |
| A7 | XDATA `0x9009`, `0x9800`, `0xA000`, `0xA800` | other latches: LEDs and strobes, footswitch and analogue inputs | code |
| A8 | XDATA `0x064A`–`0x0650` | the SysEx device setting and the header template `00 00 10 00 24` | code |
| A9 | XDATA `0x7800`–`0x7BFF` | MIDI receive ring | code |

## Sources

DigiTech's product page, a review and the dump's note. Full list in [sources.md](https://wiki.jamtronix.com/studio-vocalist/sources/index.md).
