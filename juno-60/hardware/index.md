# Roland Juno-60: hardware

From Roland's **JUNO-60 Service Notes** (10 Apr 1983) and the **owner's manual** (documented), with the CPU board
model of [MAME's Juno-6 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp), a skeleton that
makes no sound (reported). No unit was examined.

## I/O

All rows: documented (owner's manual, specifications and remote controls page), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 1/4" jacks | listed as mono and stereo outputs; the chorus is best heard in stereo | level switch L −30 dBm, M −15 dBm, H 0 dBm |
| IO2 | PHONES | out | 1/4" jack | stereo | |
| IO3 | VCF CONTROL | in | 1/4" jack | expression pedal (FV-200): raises the cutoff | |
| IO4 | PEDAL HOLD | in | 1/4" jack | footswitch (DP-2): hold on while pressed, with the panel HOLD off | |
| IO5 | PATCH SHIFT | in | 1/4" jack | footswitch (DP-2): steps through the eight patches of the current bank; a bare plug left in it puts the panel CPU in test mode ([K2](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#K2)) | the test use: documented (service notes) |
| IO6 | ARPEGGIO CLOCK IN | in | 1/4" jack | one arpeggio step per pulse of +2.5 V or more; the RATE knob is then ignored | |
| IO7 | SAVE, LOAD | out; in | 1/4" jacks | tape interface: tones to and from a cassette recorder ([F2](https://wiki.jamtronix.com/juno-60/file-formats/index.md#F4)) | |
| IO8 | DCB | in, out | 14-pin connector | Roland's Digital Communication Bus: 31,250 bit/s asynchronous serial, key codes only on this model ([N1](https://wiki.jamtronix.com/juno-60/midi-documented/index.md#N1)); pin 4 is ground | the 14 pins: reported ([Kenton Pro-DCB Mk3](https://kentonuk.com/product/pro-dcb-mk3/)); pin 4 and the bit rate: documented (service notes) |
| IO9 | MEMORY PROTECT | — | switch, rear | gates writes to the patch RAM | |
| IO10 | TUNE | — | knob, rear | ±50 cents | |
| IO11 | Mains | in | cable | AC, 30 W | |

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

Two 8049 microcontrollers with mask ROMs set up an analogue six-voice synthesizer: one assigns keys and clocks the
DCOs, the other reads the panel, holds the patches and runs the tape interface (documented: service notes).

```mermaid
flowchart LR
  kb([keyboard, DCB]):::ext -.-> a["CPU board IC56: µPD8049C, key assigner"]:::dig
  a -.-> pit["two 8253 counters"]:::dig
  a -.-> dac["D/A, key CVs"]:::conv
  pan([panel pots, switches]):::ext -.-> b["Panel board B IC14: µPD8049C-028"]:::dig
  b -.-> ram["1 KB battery RAM"]:::dig
  b -.-> cv["R-2R DAC, S/H: knob CVs"]:::conv
  pit -.-> dco["6 DCOs"]:::ana
  dac -.-> dco
  dco --> vcf["IR3109 VCF, BA662 VCA x6"]:::ana
  cv -.-> vcf
  vcf --> ch["chorus: MN3009 BBD"]:::ana
  ch --> o([OUTPUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the two 8049s, stock firmware

The programs have not been read; this is the division of work the service notes describe (documented).

```mermaid
flowchart LR
  scan["key scan, DCB key codes"]:::dig -.-> asg["assign 6 voices, arpeggio"]:::dig
  asg -.-> div["divisors to the 8253s"]:::dig
  asg -.-> kcv["key CVs, gates"]:::conv
  pots["pot scan, SAR A/D"]:::dig -.-> patch["patch RAM, edit flag"]:::dig
  patch -.-> out["knob CVs, 14 switch bits"]:::conv
  patch -.-> tape["tape save, verify, load"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The [Tubbutec Juno-66](https://tubbutec.de/juno-66/) replaces the CPU board's original processor with its own:
MIDI in and out, extra play modes, portamento, a sequencer, two more filter LFOs and a second filter envelope; the DCB
stops working while it is fitted, and patches still save (reported).

```mermaid
flowchart LR
  midi([MIDI in, out]):::ext -.-> j["Juno-66 in the CPU's socket"]:::dig
  kb([keyboard]):::ext -.-> j
  j -.-> pit["8253 counters"]:::dig
  j -.-> dac["D/A, key CVs"]:::conv
  pit -.-> dco["6 DCOs"]:::ana
  dac -.-> dco
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

All rows: documented (service notes and owner's manual), unless a row says otherwise.

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | DCOs | a master oscillator of about 1.9 MHz (1 to 3.5 MHz with bend, LFO and tune) clocks two 8253 counters loaded with a divisor for each key; each voice's counter output resets a ramp whose charging current follows a key CV, so the level stays even; pulse and sub are made from it | analogue, digital counters | documented |
| K2 | HPF | one for all voices, not voltage controlled: set by its knob | analogue | documented |
| K3 | VCF | one IR3109 a voice, low-pass with resonance up to self-oscillation | analogue | documented |
| K4 | VCA | one BA662 a voice, driven by the envelope or the gate | analogue | documented |
| K5 | Envelope, LFO | one ADSR, used by VCF and VCA (and PWM); one LFO with delay and manual trigger | analogue | documented |
| K6 | Chorus | MN3009 bucket brigade with an MN3101 clock; modes I and II | analogue | documented |
| K7 | Knob CVs | 16 programmable pots read through 4051 multiplexers by a successive-approximation loop in the panel CPU; the 8-bit values go out through an R-2R DAC to sample-and-holds | digital (IC14), converter | documented |
| K8 | Arpeggio | up, up and down, down over 1 to 3 octaves; internal rate or an external clock | digital | documented |
| K9 | Effects, sequencer | none beyond the chorus and arpeggio | — | documented |

## Specifications

All rows: documented (service notes and owner's manual specifications), unless a row says otherwise.

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | two NEC µPD8049C (MCS-48): IC56 on the CPU board (`-238`, replaced by `-380`) and IC14 on panel board B (`-028`); the part has 2 KB of mask ROM and 128 bytes of RAM | documented; the ROM and RAM sizes: inferred (the part) |
| P2 | Clock | 11 MHz crystal for IC56 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp), for the Juno-6) |
| P3 | Program memory | inside each 8049; no program ROM in the parts list | documented |
| P4 | Patch RAM | two 1024 × 4-bit static RAMs (TC5514AP-3; µPD444C-1 or TC5513AP-20 as replacements) = 1 KB, battery-backed | documented |
| P5 | Sound engine | six voices, one DCO each with pulse, ramp, sub and noise; HPF, VCF, VCA; one envelope and LFO; chorus | documented |
| P6 | Keyboard | 61 keys, five octaves; octave switch ±1 | documented |
| P7 | Memory | 56 patches: 7 banks of 8 | documented |
| P8 | Display | two-digit LED: bank and patch, `--` in manual mode, `Er` after a bad tape | documented |
| P9 | Size, weight | 1060 × 378 × 113 mm; 12 kg | documented |

## Chips

All rows: documented (service notes: circuit description and parts list), unless a row says otherwise.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | µPD8049C-238, later µPD8049C-380 (IC56, CPU board) | key assigner: key scan, voice assignment, arpeggio, DCO divisors, DCB key codes; one program for the Juno-6 and Juno-60, which it tells apart by a port pin at reset; the -380 needs a changed reset circuit | — | documented; that the Juno-6 has the -238: reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp)) |
| H2 | µPD8049C-028 (IC14, panel board B) | panel: pot and switch scan, A/D, LEDs and display, patch RAM, tape interface, a test program | — | documented; the IC number: reported ([Miditec MK-60 instructions](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989)) |
| H3 | 2 × 8253 (µPD8253C-5 or M5L8253P-5; IC54, IC55) | programmable counters, three a chip, one a voice | on IC56's bus | documented |
| H4 | 8251A (IC24, panel board B) | DCB USART, asynchronous; its interrupt goes to IC56 | on IC56's bus | documented |
| H5 | 2 × TC5514AP-3 (IC11, IC12) | patch RAM, 1 KB | see [A1](#A1) | documented |
| H6 | D/A converters (IC51–IC53, CPU board) | key CVs, multiplexed to the six voices | — | documented |
| H7 | 4051 multiplexers; HD14051B only for IC40 and IC47 | pot reading and CV demultiplexing | — | documented |
| H8 | 40H138 decoder (IC16, panel board B), 40174 and 40H273 latches | switch scan, LED rows, switch-bit latches | — | documented |
| H9 | IR3109, BA662 | VCF and VCA, one each a voice | — | documented |
| H10 | MN3009, MN3101 | chorus delay and its clock | — | documented |
| H11 | CD4099 latch | in MAME's model of the CPU board, beside the 8253s and an 8251 | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp)) |

## Memory map

Each 8049 has its 2 KB program and 128 bytes of RAM inside (inferred: the part). Outside, the service notes give how
the parts are selected, not an address table:

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | IC14, external data | the patch RAM, 1024 four-bit cells in each of two chips: address bits 8–9 from port 2.0–2.1, bits 0–7 latched from the bus with ALE; selected when port 2 reads `x1111xxx` with RD or WR low and RESET high; writes pass only with PROTECT off | documented |
| A2 | IC14, port 2 `x1110xxx` | the two switch-bit latches (6 + 8 bits) take the panel's 14 switch bits | documented |
| A3 | IC56, external bus | the 8251 when port 2 bit 3 is low (bit 0 its C/D); the two 8253s when bit 4 or bit 5 is low (bits 0–1 the register) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp), for the Juno-6); code (`-238`: the 8251 set up at `0x0606` with bus address `0x0D`, bit 0 high for control) |

## Sources

The JUNO-60 Service Notes and owner's manual, with [MAME's juno6 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp).
Full list in [sources.md](https://wiki.jamtronix.com/juno-60/sources/index.md).
