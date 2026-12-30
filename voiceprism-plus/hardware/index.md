# TC-Helicon VoicePrism Plus: hardware

No schematic or teardown was found. The three processors are identified from their firmware images ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4), code)
and, for the host CPU, the flash at U38 and the FPGA, from the block diagram in TC's upgrade troubleshooting service document ([D5](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#D5), reported); the board
designations U28 and J12 are reported from TC's [VoiceCraft installation guide](https://manualmachine.com/tchelicon/voicecraft/1803709-installation-guide)
and [service bulletins](https://cf3.zzounds.com/media/VC-Ins-man-494bfbc5b73286167a99124537724bad.pdf). The other parts named here are the ones the built-in self test checks,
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
names, the host CPU and the card; the host's links to the ADSP-2181 (a mailbox) and to the card (its host port) are read
from their code; the audio paths through the FPGA are inferred.

```mermaid
flowchart LR
  ins([mic, line, aux]):::ext --> pre["preamps, gain switch"]:::ana --> adc["24-bit A/D"]:::conv
  adc --> fpga["Xilinx FPGA"]:::dig
  fpga --> adsp["ADSP-2181 at U28: IVL voice engine"]:::dig --> fpga
  fpga --> card["VoiceCraft card: DSP56362"]:::dig --> fpga
  card --> dio([AES/EBU, S/PDIF]):::ext
  fpga --> dac["24-bit D/A"]:::conv --> outs([Left, Right, phones]):::ext
  adc --> spdif([S/PDIF out]):::ext
  panel([buttons, knobs, displays, MIDI]):::ext -.-> host["Philips XA host CPU; flash at U38, RAM, EEPROM"]:::dig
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
Which chip runs which block is not published. The ADSP-2181 runs IVL's voice engine, mostly pitch and formant
coefficient tables (code), so harmony there is inferred; the modelling on the card's DSP56362 is inferred from the card
adding it.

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
| K3 | Harmony | up to four voices from the input's pitch, by fixed interval, scale, MIDI notes or chords | digital; IVL's engine on the ADSP-2181 (code), the harmony there inferred | documented (modes) |
| K4 | Voice modelling | vibrato, inflection, glottal, warp and spectral styles on the lead | digital, on the VoiceCraft card's DSP56362 | documented (parameters, SysEx document; the card adds them); code (the DSP) |
| K5 | Dynamics and EQ | compressor, gate, EQ; on the Plus a set for lead and a set for harmony | digital | documented; the doubling reported ([Sound On Sound](https://www.soundonsound.com/reviews/tc-helicon-voiceprism-plus)) |
| K6 | Effects | two blocks: delays, chorus, flanger, reverbs | digital, which chip not known | documented |
| K7 | Demo | PREVIEW plays a demo through the unit; the self test checks an audio ROM, very probably its store | digital | documented; the ROM's role inferred |
| K8 | Filters, oscillators | none: it processes a voice, it makes no sound of its own | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Philips XA, XA-G3 class: 16-bit, big-endian, upward compatible with the 80C51 in source but not in binary, 20-bit (1 MB) program and data spaces; runs the UI, the menus and MIDI under the CMX-RTX kernel; clock not known | code (the opcode match); reported (TC's upgrade troubleshooting service document) |
| P2 | Program memory | flash at U38, erased and rewritten over MIDI; it also holds the user presets and preferences; a bad U38 stops the boot | documented (upgrade guide); reported (U38, TC's upgrade troubleshooting service document) |
| P3 | RAM | RAM and an EEPROM, sizes not stated; both checked by the self test | documented |
| P4 | DSPs | an ADSP-2181 at U28, IVL's voice DSP, running the `vmx306` engine from its own EPROM; a Motorola DSP56362 (DSP56300 family) on the VoiceCraft card, with its own flash | documented (the 2181, by the self test); code (both programs); reported (U28) |
| P5 | Logic | a Xilinx FPGA, part not stated | documented (an FPGA, self test); reported (Xilinx, TC's upgrade troubleshooting service document) |
| P6 | Sample rates | 44.1 kHz on the main unit; 44.1 or 48 kHz on the card's digital I/O | documented |
| P7 | Display | an LCD with four soft knobs below it, a three-digit seven-segment preset display, input meter | documented; reported (four knobs: listing photos, [C3](https://wiki.jamtronix.com/voiceprism-plus/menu-map/index.md#C3)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Philips XA (XA-G3 class) | host CPU: panel, menus, MIDI, loads and controls the card and the voice DSP; programs its own flash | its OS in eight 64 KB banks ([M1](#M1)) | code (the opcode match); reported (TC's block diagram) |
| H2 | Flash at U38 | the host program, the presets and the preferences; erased and written over MIDI, by the host's own routine with the JEDEC (AMD/SST) commands; part and size not known | — | documented; reported (U38); code (the commands) |
| H3 | Xilinx FPGA | part not stated; checked by the self test | — | documented; reported (Xilinx) |
| H4 | ADSP-2181 at U28 | IVL's voice DSP, running `vmx306`; checked by the self test | mailbox at its I/O `0x0`–`0x3` ([M10](#M10)) | documented (the part); code (the program); reported (U28) |
| H5 | Audio ROM | checked by the self test; very probably the demo audio | — | documented; the contents inferred |
| H6 | RAM | checked by the self test | — | documented |
| H7 | EEPROM | checked by the self test; what it holds not stated | — | documented |
| H8 | VoiceCraft card, Motorola DSP56362 | voice modelling and the digital I/O; plugs into the main board at header J12; its software has its own version number | its HDI08 host port, X:`0xFFFFC2`–`0xFFFFC7` ([M7](#M7)) | documented (manual supplement); code (the DSP); reported (J12) |
| H9 | Converters | 24-bit A/D and D/A | — | documented |

## Memory map

From the three images' code ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4)). The host's code addresses are XA addresses,
which equal offsets in its image (far calls land on routine starts at the same offsets), and its RAM addresses are as
the code uses them; the card's are DSP56300 word addresses in its P, X and Y spaces.

### Host OS (Philips XA)

| ID | Region | Contents | Tag |
|---|---|---|---|
| M1 | image = bank × `0x10000` | eight 64 KB banks, which map onto the XA's segmented 20-bit space; code runs at its file offset; the banks are reached through the segment registers `CS` (code-space table reads), `ES` and `SSEL` (data) | code |
| M2 | bank 0 | preset and demo names; at its top, the MIDI receiver's type tables at `0xFFD6` and `0xFFDD` | code |
| M3 | bank 1, `0x10000` | the boot and the banner-print code (`0x1144B`); the MIDI receive state machine `0x14C88` and channel-message dispatch `0x14E2C`; the flash writer at `0x18C32`, with the `A0` program command at `0x18C3E` | code |
| M4 | banks 2–5 | application code with the UI, SysEx, MIDI DUMP and upgrade strings: the SysEx receiver `0x20000`–`0x29000` (classifier `0x203D0`, dispatch `0x204B6`), the flash unlock writes `0x23167`–`0x2326F`, the dump template `0x3E556`; the densest code `0x39000`–`0x4D000`; the SysEx transition table `0x4EB14` and handler table `0x4EB38`; the top menu's strings at `0x500F9` | code |
| M5 | bank 6 | data tables and the credits | code |
| M6 | bank 7 | more code, then `0xFF` fill; a four-byte word `5D B9 0A 54` at `0x7FFFC`, vector- or signature-like, not resolved | code |
| M12 | RAM | MIDI receiver's SysEx state at `0x125A`, `0x125C`, `0x125E` (status, count, buffer); SysEx parser state `0x167`, byte class `0x46C`, flags and values at `0x15C`–`0x166` and `0x46D`, byte accumulators `0x41D`–`0x41F`; size not known | code |

### VoiceCraft card (DSP56362)

| ID | Space | Region | Contents | Tag |
|---|---|---|---|---|
| M7 | X | `0xFFFFC2`–`0xFFFFC7` | the HDI08 host port: `C2` control, `C3` status, `C4` port control, `C6` receive, `C7` transmit | code |
| M8 | P | `0x0`; `0x20000`; `0xD00000`; `0xFF0000` | the loader; the application; the card's flash; the on-chip boot ROM | code |
| M9 | Y | `0xFFFFA1` | an input whose bit 3 picks the normal or an alternate start | code |

### Voice engine (ADSP-2181)

| ID | Space | Region | Contents | Tag |
|---|---|---|---|---|
| M10 | I/O | `0x0`–`0x3` | the mailbox to the host: a four-word burst written and read back; wider I/O addresses are converter registers | code |
| M11 | program memory | from file offset `0x2000` | 24-bit instructions, three big-endian bytes each; the code fits the 16K-word program memory; the bulk of the image, about file `0xFF00`–`0x17500`, is IVL's coefficient tables | code |

## How the processors talk

| ID | Link | Detail | Tag |
|---|---|---|---|
| L1 | host and voice DSP | the four-word mailbox at the ADSP-2181's I/O `0x0`–`0x3`, audio on its serial ports (SPORT TX0/1, RX0/1); the engine is a separate processor, not an overlay the host loads into its own memory; the host's side of the mailbox is not decoded | code (the DSP side); inferred (the model) |
| L2 | host and VoiceCraft card | the host loads, checks and drives the card over the card's HDI08 host port; at boot the card sends a burst of about ten words, its side of the host's VALID VOICECRAFT SOFTWARE check; the commands are in [midi-undocumented.md](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#V1) | code; reported (header J12) |

## Sources

TC's upgrade guide for the parts the self test checks, the manuals for the connectors; full list in [sources.md](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md).
