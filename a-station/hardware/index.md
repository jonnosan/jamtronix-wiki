# A-Station: hardware

No service manual or schematic for the A-Station or K-Station was found (searched 10 Dec 2026). The chips come from
chip photos published by [polynominal.com](https://www.polynominal.com/novation-a-station/index.html); the addresses from the OS code.

## I/O

All rows: documented (A-Station User Guide, specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUTS LEFT, RIGHT | out | 2 × 1/4" jack | analogue audio, mono each, line level; balanced or not: not stated | stereo pair; either alone for mono |
| IO2 | INPUT | in | 1/4" jack | analogue audio, mono, line level; balanced or not: not stated | sensitivity Lo/Hi, trim −10 to +20 dB |
| IO3 | Headphones (front) | out | 1/4" TRS | analogue audio, stereo; balanced or not: not stated | same signal as the main outputs |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO5 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO6 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO7 | Power In 9VDC | in | DC barrel (9 V) | power | centre positive; 600 mA, Novation PSU-6 |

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

A virtual-analogue synth: all the sound is made in the DSP; only the input and output stages are analogue. The converter part is not identified, and there is no schematic.

```mermaid
flowchart LR
  midi(["MIDI IN, OUT, THRU"]):::ext -.-> cpu["host CPU, H8/3003"]:::dig
  panel(["knobs, keys, display"]):::ext -.-> cpu
  fl["flash, 256 KB"]:::dig -.-> cpu
  cpu -.->|"program, parameters"| dsp["DSP56362"]:::dig
  ain(["INPUT"]):::ext --> pre["input stage, trim"]:::ana --> ad["A/D"]:::conv --> dsp
  dsp --> da["D/A"]:::conv --> out["output stages"]:::ana --> aout(["OUTPUTS, headphones"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

One box for the A/D and one for the D/A; they may be a single codec chip (inferred). The DSP's serial-audio port leading to them is from its program (code).

### Logical: inside the DSP56362, stock firmware

One of 8 voices, from the User Guide. The DSP program has been read only in part, so how these map onto its code, and which chip works out the envelopes and LFOs, is not traced.

```mermaid
flowchart LR
  osc["3 oscillators: sync, FM"]:::dig --> mix["mixer"]:::dig
  noi["noise or ring mod"]:::dig --> mix
  ext(["audio input"]):::ext --> mix
  mix --> flt["low-pass 12 or 24 dB, overdrive"]:::dig --> amp["amp envelope"]:::dig --> sum["voices summed"]:::dig
  sum --> fx["effects: distortion, chorus or phaser, delay, reverb, pan, EQ filter"]:::dig --> o(["to the D/A"]):::ext
  menv["mod envelope, 2 LFOs"]:::dig -.-> osc & flt
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The effects' order is not drawn: it was not traced. The input can also skip the voice and go straight to the effects, and the 12-band vocoder uses it as its modulator.

### Logical: modified firmware

[OS 3.0.03 to 3.0.05](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md), unofficial builds of 2.1.02 (3.0.05 is published as a browser patcher). They leave the sound path above as it is and add these data paths (solid arrows carry data).

```mermaid
flowchart LR
  host(["MIDI IN"]):::ext --> mon["SysEx monitor"]:::dig
  mon <--> mem["memory, flash, keys, display"]:::dig
  mon --> mo(["MIDI OUT"]):::ext
  song["demo player: loop, clock"]:::dig --> mo
  song --> syn["the stock sound engine"]:::dig
  mon -->|"a DSP program, 3.0.04 on"| dsp["DSP56362 program RAM"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Oscillators | three per voice, five waveforms; sync and FM | digital, DSP56362 | documented (the features); reported (the chip) |
| K2 | Mixer | oscillators, then one level shared by noise, ring modulator or audio input | digital, DSP56362 | documented |
| K3 | Filter | resonant low-pass, 12 or 24 dB, with overdrive | digital, DSP56362 | documented |
| K4 | Envelopes, LFOs | amp and mod envelopes, two LFOs | digital, chip not traced | documented (the blocks); inferred (digital) |
| K5 | Effects | distortion, chorus or phaser, delay, reverb, panning, EQ filter, vocoder | digital, DSP56362 | documented |
| K6 | Conversion | serial-audio port to a converter | converter, part not identified | code (the port); inferred (the converter) |
| K7 | Output | stereo line outputs and headphones | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **Hitachi H8/300H**: the reset routine sets a 32-bit stack pointer (a 300H-only instruction). Reported as the **HD6413003F (H8/3003, ROM-less)** | code (family); reported (part) |
| H2 | Sound | a **Motorola DSP56362** | reported; measured 26 Dec 2026 (DSP56300-family programs of ours run on it) |
| H3 | OS storage | flash (Novation's FAQ). Written in **256-byte pages** after the JEDEC unlock `AA→5555, 55→2AAA, A0→5555`, each page loaded in one burst with interrupts off and polled on its last byte: the Atmel AT29C0x0 page-write scheme. The part isn't identified | reported; code (the scheme); inferred (the family) |
| H4 | Voices | 8; 3 oscillators + noise; 12/24 dB low-pass filter; effects; 12-band vocoder; arpeggiator | documented |
| H5 | Audio | stereo line outputs, a mono input (Lo/Hi sensitivity, trim −10 to +20 dB), headphones | documented |
| H6 | Power | 9 V DC, 600 mA | documented |
| H7 | Clock and sample rate | with a 16 MHz crystal the register values give core 112 MHz (PLL × 7) and a **48.6 kHz** sample rate (core / 2,304), also found from the pitch of a saw played by a DSP program of ours. The crystal was not seen | code (the register values); measured 26 Dec 2026 (the sample rate); inferred (the crystal) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | H8/3003 | host CPU | on-chip RAM 0xFFFD10–0xFFFF0F | reported (part); code (RAM) |
| C2 | H8 SCI0 | MIDI in and out | receive interrupt at 0xE7E, transmit interrupt at 0xF6C (transmit data register 0xFFFFB3) | code |
| C3 | DSP56362 | sound engine | on the CPU's bus at `0x800000`, through the DSP56300 host interface. At power-on the CPU resets it, sends it its whole program from the OS image (0x7952–0x9655, 2,474 words to P:0), waits for it to finish starting, then sends a 512-word exponential table (0x9656) to Y:0x200 and a 1/*n* table it works out (1,024 words) to Y:0x400 | reported (the part); code |

## Memory map

### The image

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | 0x0000 | vector table: reset → 0x142, every other vector → 0x140 (a bare interrupt return) | code |
| A2 | 0x0100 | image descriptor (holds the length 0xA800) | code |
| A3 | 0x0110 | the name "NOVATION A STATION" | code |
| A4 | 0x0130 | the SysEx header template `00 20 29 01 40 7F 00 00 11 02 00 00` | code |
| A5 | 0x0142– | code, then tables to 0xA800 (CC/NRPN map at 0xA4AE; parser tables at 0x9C9A and 0x9CC4) | code |
| A6 | 0xA800 up | RAM variables | code |
| A7 | 0xFFFD10–0xFFFF0F | on-chip RAM; the boot clears it from 0xFFFD10 and puts the stack top at 0xFFFF10; the MIDI ring at 0xFFFD3E | code |

Each entry of the CC/NRPN map at 0xA4AE is a byte offset: 0–127 is a program byte of the current sound (which
the code reaches at 0xA280), 0xA6 and up a global byte (offset − 0xA6) [code].

### Running

The addresses the code uses once booted. Which chip-select drives which device is inferred: there is no schematic.

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | 0x000000–0x00A7FF | the running OS, **in RAM** (copied from flash at boot: [boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), B4–B5) | code; inferred (the remapping) |
| M2 | 0xA280 | the current sound (128 program bytes) | code |
| M3 | 0xA326 | the **globals** (20 bytes; 0xA280 + 0xA6, as the CC/NRPN map has it) | code |
| M4 | 0x200000–0x20FFFF | flash: the **factory OS image**, never written by the OS | code |
| M5 | 0x210000–0x21FCFF | flash: the **updated OS image**. The image's 32-bit sum is stored right after it, so an image must end by 0x21FBFB (length ≤ 0xFBFC; 143 blocks of 448 = 0xFA40 is the most): longer, and the sum lands on the M8 page, which the next boot rewrites, and the boot after that falls back to the factory OS | code |
| M6 | 0x21FF00 | flash, one 256-byte page: the **stored globals** | code |
| M7 | 0x21FE00 | flash, one page: a globals page written at every start from RAM before the stored globals are loaded (so very probably the defaults); "reset globals" (0x4440) copies it over 0x21FF00 | code; inferred (defaults) |
| M8 | 0x21FC00 | flash, one page: the **identity of the OS that last ran**, a copy of the image's name and version (image 0x110–0x13F). Every boot checks it (0x4E60): a different name, or a version word 0x0807 or lower, converts every program in flash in place (the display shows `UP`, then `UD`) and stores the new identity | code |
| M9 | 0x220000 | flash: **factory sound banks**, 100 programs × 128 bytes (0x3200) per bank; 0x43E4 copies a factory bank into a user bank | code |
| M10 | 0x226400–0x232BFF | flash: the **four user banks** (programs 100–499), 128 bytes per program; bank *n* at 0x226400 + (*n* − 1) × 0x3200 | code; measured 24 Dec 2026 (whole-flash read) |
| M10b | 0x232C00–0x238FFF | flash: **200 copies of an all-zero program**, read by no code in 1.0.06 or 2.1.02 (filler) | measured 24 Dec 2026 |
| M11 | 0x239000–0x23FFFF | flash: **the demo song, a Standard MIDI File** ([file-formats.md](https://wiki.jamtronix.com/a-station/file-formats/index.md), demo song); room 0x7000 bytes | code; measured 24 Dec 2026 |
| M12 | 0x400000– | RAM: the boot's copy of the OS; an incoming OS is received at 0x410000 | code |
| M13 | 0x800000– | the **sound DSP's host interface** (the DSP56300 HDI08 register layout): control, status and a 24-bit data word, used to boot the DSP and stream it parameters ("The sound DSP's program") | code |
| M14 | 0xFFFFD3 | port: front-panel keys at power-on (bit 3 MODE SELECT, bit 4 DEMO) | code; inferred (which keys) |
| M15 | flash size | **256 KB**: 0x240000, 0x280000 and 0x300000 read the same as 0x200000 (the chip's address lines wrap) | measured 24 Dec 2026 |
| M16 | 0x20A800– | after the factory OS (1.0.06, 0xA800 bytes): `19 66 9c c3` (not that image's word sum, `19654f2f`), 0xFC zero bytes, then to 0x20FFFF a pattern falling by 7 a byte (a factory fill) | measured 24 Dec 2026; inferred (fill) |
| M17 | RAM use | the highest RAM address the running OS (2.1.02) is coded to use is **0xB3EE**; on a unit every non-zero byte from 0xA800 to 0xEFFF sat below 0xB3EA, and nothing clears RAM above it | code; measured 24 Dec 2026 (with [OS 3.0.03](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md)'s peek) |

### Panel scan and A/D

A scanner called **from the main loop** (0x33F8, every 25 ms or more by the ms counter; not from a timer interrupt) reads the keypad and the discrete switches; the knobs come by the A/D interrupt. The port addresses are the
H8/3003's; which pin carries which signal is from the code's use, not a schematic.

| ID | Step | Detail | Tag |
|---|---|---|---|
| S1 | Power-on wiring check | before scanning, the scanner (0x464) drives a fixed sequence on the key-scan port lines, reads them back, masks and requires a fixed result. **On a pass it scans; on a fail it does not** — it cycles a 32-word fallback table (0x78C4) instead, so the unit boots but the panel is inert | code |
| S2 | Key matrix | a table at 0x786E of (drive pattern, key code) is walked, the return byte debounced against a stored state, and each change queued into a **64-entry event ring at 0xA7EC** | code |
| S3 | Discrete inputs | ten switches/rotaries are read into a **10-byte state array at 0xA870** (with its previous copy), debounced and queued the same way | code |
| S4 | A/D (knobs) | the A/D interrupt (0x78E → 0x8D2) indexes a **32-byte map at 0x7904** by the converter channel and stores valid readings into a 256-entry ring at 0xA88A (value << 8 \| slot); a high bit in the map byte masks that channel off. Slots 0–0x18 map to the knobs' CCs (slot 0 VOLUME = CC 119, 0xB filter cutoff = CC 105, 0xE–0x11 the amp envelope) | code |
| S5 | Key events | each event in the 0xA7EC ring (write index 0xA7E8, read 0xA7EA, no overflow check) is a word, state << 8 \| code: for keys 1 = press, 0 = release; codes `0`–`9` = 0x30–0x39, `+` 0x50, `−` 0x4E, MODE SELECT 0x53, DEMO (AUDITION) 0x44; the ten switches use codes 0–9 with their position as the high byte. 0x64C puts one in; 0x420 takes them out in the main loop's dispatcher (0x3420) | code |
| S6 | Releases matter | without a release event, `+`/`−` auto-repeat (400 ms, then every 300 ms) and an audition note keeps sounding (0x3ED8) | code |

### Display and LEDs

| ID | Item | Detail | Tag |
|---|---|---|---|
| D1 | Display | two 7-segment digits with decimal points, multiplexed by 0xA08 every 8 ms (segments on P4DR 0xFFFFC7, digit enables on PADR 0xFFFFD3, 0x40 and 0x80) | code |
| D2 | What it shows | segment bytes at 0xFFFD2C and 0xFFFD2D (first and second digit). Texts are **two pages**, at 0xFFFD26 (A) and 0xFFFD28 (B), swapped every 512 ms (page shown: 0xFFFD2E), so `nu` `OS` is two pages, not scrolling; dots overlay at 0xFFFD2A. The 26 bytes from 0xFFFD20 hold all of it | code; measured 24 Dec 2026 (read back and compared with the panel) |
| D3 | Segment code | bits 0–6 = segments a–g, bit 7 = the dot; a character table at 0x7924 covers `-` to `Z`, upper case only (N, U, O, R, C, T drawn as lower-case shapes, S as 5, `:` as blank) | code |
| D4 | LEDs | port B 0xFFFFD6, active low (shadow 0xFFFD36): bit 0 PROGRAM, 1 MIDI RX CH, 2 MIDI TX CH, 3 UTILITY, 4 SAVE, 6 the FUNCTION/protect LED; bit 5 unused; **bit 7 is not an LED**: it is the DSP's reset, pulsed low as the first step of the DSP boot. Held low, the sound stops | code; measured 26 Dec 2026 (bit 7: our DSP loader resets the DSP with it); inferred (the LED wiring) |

### The sound DSP's program

The CPU downloads the DSP56362's whole program at boot (C3). Read from that program, with the register
identities confirmed against the DSP56362 user manual (code, 23 Dec 2026):

| ID | Fact | Tag |
|---|---|---|
| G1 | The program runs from P:0 with two vectors: **reset**, and **the serial-audio transmit interrupt** (P:0x3E), which runs once per audio frame: it serves the CPU's handshake, re-aims the audio DMA, applies the master volume, mixes the audio input and runs the per-sample voice code | code |
| G2 | Init configures the **HDI08 host interface** (HCR 0xFFFFC2, HPCR 0xFFFFC4, host GPIO 0xFFFFC8/C9), the link back to the CPU, the **ESAI** serial-audio port (SAICR 0xFFFFB4, transmit/receive control 0xFFFFB5/B7) for the converter, and the PLL (0xFFFFFD) | code |
| G3 | **Three DMA channels**: audio in to Y:0x3E–0x3F, audio out from Y:0x40–0x41, and host words into X or Y memory. For host words the CPU raises a host flag and sends an address (bits 0–14 the address, bit 15 = Y memory), then the data words, which land by DMA; address bit 23 asks to read Y:address back. **The host path reaches only X and Y memory, never program memory** | code |
| G4 | Start-up zeroes 0x1600 words of X and Y memory and seeds defaults; delay lines are in external memory from 0x20000 | code |
| G5 | The engine waits for the last word of the 1/*n* table, builds its wavetables once from it, then runs a background loop for ever: smoothing of incoming parameters, shaped tables, effect parameters from X:0x3BA on, master volume at X:0x13 | code; inferred (emulated) |
| G6 | The DSP has **no MIDI, USB or SysEx interface of its own and no factory/test mode**: it is reached only through the CPU's host-port protocol | code |
| G7 | **The CPU's waits on the DSP have no timeout**: a DSP program that stops answering freezes the unit, with the UTILITY LED flickering, until power-off | code |

### MIDI input path

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Interrupt | SCI0 receive (0xE7E) puts bytes into a 256-byte ring at 0xFFFD3E; **clock (F8) is handled in the interrupt itself** (0x1D9A) | code |
| R2 | Parser | the main loop (0x1FAE) feeds a table-driven parser (0x225E): one 6-byte entry per status (handler, data bytes, flags) at 0x9C9A (8x–Ex) and 0x9CC4 (F0–FF) | code |

### MIDI output path

| ID | Step | Detail | Tag |
|---|---|---|---|
| O1 | Queue | a 256-byte ring at 0xAB50 (write index 0xAB4C, read index 0xAB4E); the put routine (0xF28) waits while the ring is full | code |
| O2 | Interrupt | the SCI0 transmit interrupt (0xF6C) sends the next byte, or a waiting clock byte (F8, flagged at 0xFFFE73 by 0xF10) ahead of the queue; it switches itself off when the ring is empty | code |
| O3 | Senders | panel edits 0x4A54 (through 0x204A), program change 0x2076, arp notes 0x1FF2 / 0x1FDC, clock 0x1CD6, SysEx dumps 0x2B1A–0x2C3E, the factory-OS sender 0x10DC–0x125A. No other code writes the queue | code |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | OS 2.1.02, decoded, disassembled and decompiled | every address |
| Z2 | [polynominal.com's A-Station chip photos](https://www.polynominal.com/novation-a-station/index.html) | CPU and DSP parts |
| Z3 | Novation, A-Station User Guide, specifications | H4–H6 |
| Z4 | NXP/Freescale DSP56362 User Manual ([archived copy, 16 Mar 2026](https://web.archive.org/web/20260316060326/https://www.nxp.com/docs/en/user-guide/DSP56362UM.pdf)) (Rev. 3) | the DSP's register identities (G1–G5) |
| Z5 | the open [dsp56300](https://github.com/dsp56300/dsp56300) emulator, and programs of ours run on one unit | the DSP's program (G1, G3, G5), the sample rate (H7), the DSP's reset (D4) |

Details in [sources.md](https://wiki.jamtronix.com/a-station/sources/index.md).
