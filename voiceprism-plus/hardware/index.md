# TC-Helicon VoicePrism Plus: hardware

No schematic, service manual or teardown was found. The parts named here are the ones the built-in self test checks,
from TC's [VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)
(documented); the connectors are from the [VoicePrism manual](https://web.archive.org/web/20101231163749/http://www.tc-helicon.com/download/manuals/voiceprism/VOICEprism.pdf),
and for the card from the [VoicePrism Plus manual supplement](https://web.archive.org/web/20110617100829/http://www.tc-helicon.com:80/download/manuals/voiceprismplus/VoicePrismPlus_11.pdf)
and the [Sound On Sound review](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIC (front) | in | XLR | mono balanced, microphone | 48 V phantom switchable; MIC ON picks it over Line In (documented) |
| IO2 | Line Input | in | 1/4" TRS | mono balanced | the default input (documented) |
| IO3 | Aux In | in | 1/4" TRS | mono balanced | goes to the effects only, never harmonised (documented) |
| IO4 | In Gain | — | push switch | +4 dBu or −10 dBV for Line and Aux | documented |
| IO5 | Left Out, Right Out | out | 1/4" TRS | two mono balanced jacks making a stereo pair; Left alone for mono | documented |
| IO6 | Digital Output | out | RCA phono (S/PDIF) | S/PDIF, 44.1 kHz; on a Plus it carries the unprocessed converter output | documented |
| IO7 | Footswitch | in | 1/4" jack | one- or three-button footswitch | documented |
| IO8 | MIDI In, Thru, Out | in; thru; out | 5-pin DIN | MIDI; Out carries the dumps | documented |
| IO9 | Headphones (front) | out | 1/4" jack | stereo, with its own level knob | documented |
| IO10 | VoiceCraft card | in; out | XLR (AES/EBU), RCA phono (S/PDIF) | AES/EBU and S/PDIF in and out, 24-bit, 44.1 or 48 kHz; the card's outputs carry the processed sound, with dither to 20, 16 or 8 bits, or off; the sample rate can also follow an external input (EXT) | documented (manual supplement); external sync also reported ([Sound On Sound](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus)) |
| IO11 | Power | in | IEC inlet | mains | documented |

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

Analogue up to the converters (the mic and line preamps), digital after them. The boxes are the parts the self test
names, and the card; how they are wired together is not published, so the links between the digital parts are inferred.

```mermaid
flowchart LR
  ins([mic, line, aux]):::ext --> pre["preamps, gain switch"]:::ana --> adc["24-bit A/D"]:::conv
  adc --> fpga["FPGA"]:::dig
  fpga --> adsp["ADSP-2181"]:::dig --> fpga
  fpga --> card["VoiceCraft card (DSP not named)"]:::dig --> fpga
  card --> dio([AES/EBU, S/PDIF]):::ext
  fpga --> dac["24-bit D/A"]:::conv --> outs([Left, Right, phones]):::ext
  adc --> spdif([S/PDIF out]):::ext
  panel([buttons, knobs, displays, MIDI]):::ext -.-> host["host processor (not named); flash, RAM, EEPROM"]:::dig
  host -.-> fpga
  host -.-> adsp
  host -.-> card
  rom["audio ROM (demo)"]:::dig --> fpga
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSPs, stock firmware

The order of blocks in a preset, from the manual: lead and harmony voices, then dynamics and EQ, then two effects.
Which chip runs which block is not published: harmony on the ADSP-2181 and modelling on the card are inferred (the
card adds the modelling).

```mermaid
flowchart LR
  in["input"]:::dig --> pitch["pitch tracking"]:::dig --> harm["4 harmony voices"]:::dig
  in --> lead["lead voice; modelling on the card"]:::dig
  harm --> dyn["compressor, gate, EQ"]:::dig
  lead --> dyn
  dyn --> fx1["FX1: delay, chorus, flanger, reverb"]:::dig --> fx2["FX2"]:::dig --> mix["mix"]:::dig
  dyn --> mix
  aux["aux in"]:::dig --> fx1
  midi["MIDI notes, chords"]:::dig -.-> harm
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
| K1 | Preamps | mic preamp with phantom power; line and aux inputs with a gain switch | analogue | documented |
| K2 | Conversion | 24-bit A/D and D/A, 44.1 kHz on the main unit; parts not stated | converter | documented |
| K3 | Harmony | up to four voices from the input's pitch, by fixed interval, scale, MIDI notes or chords | digital; on the ADSP-2181, inferred | documented (modes) |
| K4 | Voice modelling | vibrato, inflection, glottal, warp and spectral styles on the lead | digital, on the VoiceCraft card | documented (parameters, SysEx document; the card adds them) |
| K5 | Dynamics and EQ | compressor, gate, EQ; on the Plus a set for lead and a set for harmony | digital | documented; the doubling reported ([Sound On Sound](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus)) |
| K6 | Effects | two blocks: delays, chorus, flanger, reverbs | digital, which chip not known | documented |
| K7 | Demo | PREVIEW plays a demo through the unit; the self test checks an audio ROM, very probably its store | digital | documented; the ROM's role inferred |
| K8 | Filters, oscillators | none: it processes a voice, it makes no sound of its own | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not named in any public source | not known |
| P2 | Program memory | flash, erased and rewritten over MIDI; it also holds the user presets and preferences | documented (upgrade guide) |
| P3 | RAM | RAM and an EEPROM, sizes not stated; both checked by the self test | documented |
| P4 | DSPs | an ADSP-2181 on the main unit; a DSP on the VoiceCraft card, part not named | documented (the 2181, by the self test; the card has software of its own, manual supplement) |
| P5 | Logic | an FPGA, part not stated | documented (self test) |
| P6 | Sample rates | 44.1 kHz on the main unit; 44.1 or 48 kHz on the card's digital I/O | documented |
| P7 | Display | an LCD with three soft knobs below it, a three-digit seven-segment preset display, input meter | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Host processor | panel and MIDI; part not named | — | inferred (role); not known (part) |
| H2 | Flash | the program, the presets and the preferences; erased and written over MIDI | — | documented |
| H3 | FPGA | part not stated; checked by the self test | — | documented |
| H4 | ADSP-2181 | DSP; checked by the self test; harmony on it inferred | — | documented |
| H5 | Audio ROM | checked by the self test; very probably the demo audio | — | documented; the contents inferred |
| H6 | RAM | checked by the self test | — | documented |
| H7 | EEPROM | checked by the self test; what it holds not stated | — | documented |
| H8 | VoiceCraft card | voice modelling and the digital I/O; its software has its own version number | — | documented (manual supplement); its DSP not named |
| H9 | Converters | 24-bit A/D and D/A | — | documented |

## Memory map

Not known: no image was read and no schematic was found.

## Sources

TC's upgrade guide for the parts the self test checks, the manuals for the connectors; full list in [sources.md](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md).
