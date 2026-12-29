# Orbit 9090: hardware

No schematic or service manual for the Orbit, Planet Phatt or Carnaval has been found. The chips come from a repair
shop's photo of an Orbit main board and the manuals; the addresses come from the V2.00 code (a static reading,
nothing run). The family pattern is the original Proteus's, whose schematics are public (1989: 68000, a 68901 doing
MIDI, buttons and timers, an LCD on the data bus, two program EPROMs) [documented: Proteus 1 schematics], but the
Orbit's board is a later design.

## I/O

All rows: documented (Orbit V2 Operation Manual, W1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN L, R | out | 2 × 1/4" jack | analogue audio, mono unbalanced each | +4 dBV max, 1 kΩ; R alone is mono |
| IO2 | SUB 1 L, R | in, out | 2 × 1/4" TRS | analogue audio, mono unbalanced send (tip) and mono return into Main (ring) each | unplugged, its sounds go to Main |
| IO3 | SUB 2 L, R | in, out | 2 × 1/4" TRS | analogue audio, mono unbalanced send (tip) and mono return into Main (ring) each | as SUB 1 |
| IO4 | PHONES (front) | out | 1/4" TRS | analogue audio, stereo, Main bus only; balanced or not: not stated | |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO7 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO8 | Power | in | mains inlet, type not stated | mains, 100–250 V 50/60 Hz | 25 W |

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

Digital up to the DACs. Nothing analogue shapes the sound: the filters are digital too.

```mermaid
flowchart LR
  srom["sample ROM card, 8 MB"]:::dig --> g["G-chip: sample addresses, 32 voices"]:::dig --> h["H-chip: filter, level"]:::dig
  h --> dac["6 DACs, AD1861"]:::conv --> an["output stages"]:::ana
  an --> m([MAIN L, R; phones]):::ext
  an --> s1([SUB 1 L, R]):::ext
  an --> s2([SUB 2 L, R]):::ext
  ctl([MIDI, buttons, wheel]):::ext -.-> io["custom I/O chip"]:::dig -.-> cpu["CPU, 68000"]:::dig
  rom["program EPROMs, 512 KB"]:::dig -.-> cpu
  ram["battery RAM, 64 KB"]:::dig -.-> cpu
  cpu -.->|"start, loop, end"| g
  cpu -.->|"per-voice settings"| h
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The Sub jacks also take a signal back in: the ring of each is a return into Main.

### Logical: inside the G- and H-chips, stock firmware

One voice of 32. A preset has two layers, each a chain like this. Which chip holds the tone control and the pan is not known.

```mermaid
flowchart LR
  s["sample: pitch, start, loop, reverse"]:::dig --> t["tone control"]:::dig --> f["Z-plane filter, 17 types"]:::dig --> a["amplifier"]:::dig --> p["pan"]:::dig --> b["Main, Sub 1 or Sub 2"]:::dig --> dac["DACs"]:::conv
  l["2 LFOs, MIDI sources"]:::dig -.-> s & f & a & p
  x["auxiliary envelope"]:::dig -.-> s & f
  e["volume envelope"]:::dig -.-> a
  k["key, velocity"]:::dig -.-> s & t & f & a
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
| K1 | Sound source | 16-bit samples from ROM, played at 39 kHz; no sample RAM, so no sounds of your own | digital, ROM and G-chip | documented; inferred (the G-chip's part) |
| K2 | Pitch | each voice plays its sample at its own rate, ±36 semitones | digital, G-chip | documented; inferred (the chip) |
| K3 | Filter | one for each voice, 2 to 6 poles, or a morphing, phaser, vowel or distortion type; Q set at note-on | digital, H-chip | documented; inferred (the chip) |
| K4 | Envelopes | an AHDSR for volume, a DAHDSR to send anywhere | digital, which chip not traced | documented |
| K5 | LFOs | two, free or locked to clock | digital, which chip not traced | documented |
| K6 | Chorus | plays the voice twice, detuned, so it halves the polyphony | digital, extra voices | documented |
| K7 | Effects | none | — | documented |
| K8 | Conversion | six 18-bit AD1861, one for each output | converter | reported (count and part); inferred (one each) |
| K9 | Output stage | after the DACs; the Sub returns join Main here | analogue | documented (the returns); inferred (the place) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Motorola MC68HC000FN10 (68000, 10 MHz, PLCC) | reported (board photo); code (68000 instruction set) |
| H2 | Program memory | two 27C2001-type EPROMs (256 KB each; U23 = even/high bytes, U24 = odd/low bytes), 512 KB at address 0, apparently socketed | reported (board photo); code |
| H3 | RAM | two 32K × 8 SRAMs (64 KB), battery-backed through a DS1210; at the top of the address space (stack 0xFFFFFE) | reported (board photo); code (addresses) |
| H4 | Sample ROM | 8 MB on a SIMM-style card in an edge connector (CN2); 384 instruments | reported (board photo); documented |
| H5 | Voices | 32, 16-part multitimbral | documented |
| H6 | Playback | 16-bit samples at 39 kHz; response 20 Hz–15 kHz | documented |
| H7 | DACs | six AD1861 (18-bit) | reported |
| H8 | Outputs | Main L/R unbalanced; Sub 1 and Sub 2 L/R on TRS insert jacks (tip send, ring return into Main); front headphones carry Main only; a sub jack with nothing plugged folds back to Main. Output impedance 1 kΩ | documented |
| H9 | Display | 2 × 16 character LCD, HD44780-type, backlit; 7 custom characters loaded at boot | code; documented |
| H10 | Controls | Master, Edit, Enter, two cursor buttons, Beats (Master + Edit chord), data wheel (quadrature), volume knob (ADC) | documented; code |
| H11 | MIDI | IN (Sharp PC900V opto), OUT, THRU | reported (photo); documented |
| H12 | Custom chip | AMI "E-mu Rev B" (large QFP beside the CPU): very probably the address decoding and I/O that the Proteus 1 did with a 68901 and logic, which would explain the mixed odd/even register addresses at 0x600000 | reported (photo); inferred (role) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | MC68HC000FN10 | CPU | | reported |
| C2 | 27C2001 × 2 | OS, even/odd bytes | 0x000000–0x07FFFF | reported; code |
| C3 | 32K × 8 SRAM × 2 + DS1210 | battery-backed RAM | 0xFF0000–0xFFFFFF (layout below) | reported; code |
| C4 | AMI "E-mu Rev B" custom | I/O, interrupts, LCD and button interface | registers at 0x600000–0x600116 | reported; code |
| C5 | HD44780-type LCD | display | 0x600081 command/status, 0x600083 data | code |
| C6 | "G-chip" (the diagnostics' name) | 32 voices × 0x20 bytes of 24-bit sample addresses (start, loop, end): the sample-playback address generator | 0x800000 | code (address, test); inferred (role) |
| C7 | "H-chip" (the diagnostics' name) | 32 voices × 0x80 bytes in two halves of 16 (0xA00000 and 0xA01000), each half with its own setup words at +0x40–0x46; a read-back window at +0x8000 that the H-chip test compares against: the per-voice filter and amplifier | 0xA00000 | code (address, test); inferred (role) |

## Memory map

From the absolute addresses in V2.00 and what the code around them does [code]. RAM addresses are the 24-bit ones the
code writes as 0xFFFFxxxx.

All rows: code (V2.00's absolute addresses), unless a row says otherwise.

| ID | Address | Contents | Evidence |
|---|---|---|---|
| A1 | 0x000000–0x07FFFF | OS EPROMs; vector table at 0 (reset PC 0x2980) | the vectors |
| A2 | 0x600081 / 0x600083 | LCD command/status (bit 7 busy) / data; line 2 at display address 0x40 | init sends 38, 0C, 06, 02, 01; routines 0x3012 / 0x3022 |
| A3 | 0x6000C1 | LED latch (shadow 0xFFF31E), bits set from the panel mode at 0xFFF348 | 0x6E3A |
| A4 | 0x600102 | button matrix row select, bits 0–1 (shadow 0xFFF4E6) | 0x6AB4 |
| A5 | 0x600107 | MIDI out data, written in interrupt vector 70 (0x703C) | |
| A6 | 0x60010D / 0x60010F | interrupt enables / acknowledge (write the bit's mask, e.g. FE, FD, DF): MFP-like, but not a plain 68901 layout | |
| A7 | 0x600110 | volume knob ADC (word, used >> 5), self-calibrating min/max | 0x6E88 |
| A8 | 0x600112 | button matrix columns (rows 1–3: 3 + 2 + 2 bits); data wheel quadrature on bits 1–2 | 0x6AB4, 0x684C |
| A9 | 0x600116 | MIDI in data, read in interrupt vector 71 (0x6F28) | |
| A10 | 0x600100 | a control word: boot writes 0x6002, or 0x6003 if a sound ROM's ID is not in the sound-set table; bit 9 is set when a voice starts and cleared when none is active (what the two bits drive is inferred: sound ROM addressing and an output enable) | code; inferred |
| A10c | 0x600104 | the fast tick's period: 0x7E while MIDI or Beats work is waiting, 0x3F when the in ring drains, so voices update at half rate while busy (the software counts double) | code; inferred (that it is the period) |
| A10d | 0x600109, 0x600113 | 0x109 starts the volume ADC (read at 0x600110); 0x113 is the low byte of the word at 0x600112 | code; inferred (ADC start) |
| A10a | 0x800000 | G-chip (C6) | 0x315E (init), 0x66B2 (G-chip test) |
| A10b | 0xA00000 | H-chip (C7) | 0xFDD0 (init), 0xDA3C (H-chip test), 0x10000 (voice → address table) |
| A11 | 0xFF2000–0xFF20FF | boot RAM probe: 128 words written and read back twice; the result sets the model byte (boot-and-firmware.md B3b) | 0x34A6 |
| A11a | 0xFF2100–0xFFA4FF | user presets 0–255, 132 bytes each (the ROM presets have the same layout at image 0x26AA0) | 0xE030 |
| A11b | 0xFFA500 | a magic word: 0x1234 makes the diagnostics, when entered, resume their auto cycle | 0x5F08 |
| A11c | 0xFFC600 | per-channel state, 16 × 0x24 bytes (volume, pan, bank, controllers, pressure) | |
| A11d | 0xFFC840–0xFFC84F | master MIDI settings: basic channel, MIDI mode, mode change, overflow, controller A–D numbers, footswitch numbers, device ID (0xFFC84B), channel-enable and program-change-enable bit masks | the parameter descriptors |
| A11e | 0xFFC8D0–0xFFC8D3 | master tune, transpose, bend range, velocity curve | the parameter descriptors |
| A11f | 0xFFC8D8 / 0xFFC8DA | the program map's word sum (checked at boot) / the user tuning table, 128 words | 0x328C |
| A11g | 0xFFC9E0–0xFFC9FE | Beats settings (tempo 0xFFC9EC, Beats mode 0xFFC9F0, X-Factor 0xFFC9F3, Beats MIDI Out 0xFFC9EA, keys 0xFFC9F6–0xFFC9F8, beat/Song number 0xFFC9FE …) | the parameter descriptors |
| A11h | 0xFFCA00–0xFFCAFF | program map, 128 words | |
| A11i | 0xFFCB00–0xFFCC8F | user beat settings, beats 0–99 × 4 bytes: tempo, X-Factor (signed), preset (word) | 0x4FCC0 |
| A11j | 0xFFCC90–0xFFD0EF | Songs 0–27 × 40 bytes: 10 events × (tempo, X-Factor, repeats, event) | 0x5062C |
| A11k | 0xFFD0F2–0xFFD119 | preset count, last preset number, model byte (0xFFD0FC), sound-set configuration | 0x344E |
| A11l | 0xFFEE40 | MIDI in ring, 512 bytes (write index 0xFFF240, read index 0xFFF242) | 0x6F28 |
| A12 | 0xFFF040 | MIDI out ring, 512 bytes (indices 0xFFF244 / 0xFFF246) | 0x8158 |
| A13 | 0xFFF27E / 0xFFF280–0xFFF29F / 0xFFF2A0 | cursor position / screen buffer (32 characters, both lines) / copy of what is on the LCD; 0x2EDC sends only changed characters. Panel mode at 0xFFF348 (5 = the Beats screen) | |
| A14 | 0xFFF30C, 0xFFF316 | data wheel counts | |
| A15 | 0xFFFFFE | initial stack | the vectors |

### Interrupts

All rows: code (V2.00's vectors), unless a row says otherwise.

| ID | Vector | Handler | Does |
|---|---|---|---|
| I1 | 65 | 0x2D0A | the slow tick: with Global Tempo at a BPM, puts F8 bytes into the MIDI in ring at that tempo; also runs the demo sequence |
| I2 | 66 | 0x3688 | the fast tick; runs the data-wheel decoder (0x684C, a state table) |
| I3 | 70 | 0x703C | MIDI out: sends from the out ring |
| I4 | 71 | 0x6F28 | MIDI in: fills the in ring. An incoming F8 is dropped when Global Tempo is a BPM; with Ext its spacing is measured, then it is queued |

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | [Repair shop photo of an Orbit 9090 main board](http://studiorepair.com/gallery/E-MU/Orbit/slides/E-MU_Orbit_9090_Mainboard__STUDIOREPAIR_06112101_1705179160.html) ("Digital Circuitry") | CPU, EPROM labels and positions, RAM, battery backup, custom chip, sample ROM card, MIDI opto |
| Z2 | E-mu, Orbit V2 manual, specifications | voices, playback rate, outputs |
| Z3 | E-mu, Proteus 1 schematics (rev D, 1989) | the family pattern only |
| Z4 | OS V2.00, read as 68000 code (a linear disassembly, then Ghidra) | every address |

Details in [sources.md](https://wiki.jamtronix.com/orbit-9090/sources/index.md).
