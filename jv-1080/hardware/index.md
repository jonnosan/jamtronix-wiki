# Roland JV-880 and JV-1080: hardware

From Roland's service notes for the JV-880 (September 1992) and the JV-1080 (October 1994), both at the Internet
Archive ([JV-880](https://archive.org/details/Roland_JV-880_Service_Notes_1992),
[JV-1080](https://archive.org/details/Roland_JV-1080_Service_Notes_1994)): parts lists, block diagrams and test
procedures. The JV-880's memory map is [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)'s;
the JV-1080's chip roles and ROM sizes are also given by
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md); the JV-1080's addresses come from a read of
its 1.02 program ROM. Nothing was measured.

## I/O

All rows: documented (the owner's manuals, D1 and D2; the opto-couplers from the service notes), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | JV-880 MAIN OUT L, R | out | 2 × 1/4" jack | mono each, unbalanced (inferred); balancing not stated | |
| IO2 | JV-880 SUB OUT L, R | out | 2 × 1/4" jack | mono each, balancing not stated | fixed level, not in the phones; using them as separate outputs disables the effects |
| IO3 | JV-1080 OUTPUT MIX L, R; OUTPUT 1 L, R; OUTPUT 2 L, R | out | 6 × 1/4" jack | mono each, balancing not stated | three DACs, one per pair |
| IO4 | PHONES | out | 1/4" jack | stereo | |
| IO5 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | IN through an opto-coupler |
| IO6 | PCM card slot | in | Roland card connector | SO-PCM1 wave cards, up to 2 MB on the JV-880 | |
| IO7 | DATA card slot | in, out | Roland memory card | M-256E and similar battery cards | patches and performances |
| IO8 | Expansion slots | in | internal connectors | SR-JV80 wave boards: one on the JV-880, four on the JV-1080 | an 8-bit data bus and 20 address lines (reported: [tadas-s/roland-expansion-clone](https://github.com/tadas-s/roland-expansion-clone)) |
| IO9 | AC | in | mains cable | AC, voltage by model | no DC input |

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

Sound is made and processed digitally in one Roland chip on each unit; only the DACs' output stages are analogue.

JV-880:

```mermaid
flowchart LR
  midi([panel, MIDI IN, DATA card]):::ext -.-> cpu["H8/532, 20 MHz, 32 KB inside"]:::dig
  prg["256 KB program ROM, socket"]:::dig -.-> cpu
  ram["battery RAM"]:::dig -.-> cpu
  cpu -.-> ga["gate array: LCD, cards, selects"]:::dig
  cpu -.-> gp["TC6116 (GP4), 28 voices, effects"]:::dig
  wave["4 MB wave ROM, PCM card, SR-JV80"]:::dig --> gp
  gp --> fx["256 Kbit effects RAM"]:::dig --> gp
  gp --> dac["DACs: main, sub"]:::conv --> out([MAIN, SUB, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

JV-1080:

```mermaid
flowchart LR
  midi([panel, MIDI IN, DATA card]):::ext -.-> cpu["SH-1, 64 KB inside"]:::dig
  prg["1 MB program ROM, sockets"]:::dig -.-> cpu
  sram["battery SRAM"]:::dig -.-> cpu
  cpu -.-> ga["gate array M60205"]:::dig
  cpu -.-> xp["XP chip MBCS30109, 64 voices, effects DSP"]:::dig
  wave["8 MB wave ROM, PCM card, 4 SR-JV80"]:::dig --> xp
  xp --> dram["effects DRAM"]:::dig --> xp
  xp --> dac["3 x uPD63200 DAC"]:::conv --> out([MIX, OUT 1, OUT 2, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the XP and GP4, stock firmware

Each patch is up to four tones; each tone a wave, a filter (TVF) and an amplifier (TVA) with envelopes and two LFOs
(documented). In the chips, as their emulators model them (reported:
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md),
[MAME roland_xp](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_xp.cpp)):

```mermaid
flowchart LR
  subgraph CHIP["XP (JV-1080) or GP4 (JV-880)"]
    direction LR
    wg["wave player: DPCM, 4-point interpolation"]:::dig --> tvf["TVF: filter with resonance"]:::dig --> tva["TVA: level, pan"]:::dig
    env["ramps: pitch, filter, level envelopes"]:::dig -.-> tvf
    env -.-> tva
    tva --> mix["mixer, sends"]:::dig --> dsp["effects DSP: XP programmable; GP4 reverb, chorus"]:::dig
  end
  fw["CPU program: tones, LFOs, controllers, effect programs"]:::dig -.-> env
  fw -.-> dsp
  dsp --> dac["DACs"]:::conv
  class CHIP box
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
| K1 | Oscillators | sampled waves from ROM, cards or boards, read in DPCM with interpolation | digital, GP4 or XP | documented (waves); reported (method: [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| K2 | Filter | TVF per tone, with resonance and its own envelope | digital, in the chip | documented |
| K3 | Amplifier, envelopes | TVA per tone; pitch, TVF and TVA envelopes stepped by the chip's ramps | digital, in the chip | documented; reported (ramps: [MAME roland_xp](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_xp.cpp)) |
| K4 | LFO | two per tone | digital, the program (inferred) | documented |
| K5 | Effects | JV-880: reverb and chorus; JV-1080: an EFX of 40 types, chorus and reverb, on the XP's own DSP | digital, in the chip | documented (types); reported (the XP's DSP: [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| K6 | Output | JV-880: one DAC for main, another for sub, the sub bus shared with the effects RAM; JV-1080: three DACs | converter, analogue | documented |
| K7 | Drive, analogue filter | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU, JV-880 | Hitachi HD6435328 (H8/532), Roland part R15199810, 32 KB mask ROM inside, at 20 MHz | documented (part); reported (clock, ROM size: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| P2 | CPU, JV-1080 | Hitachi HD6437034 (SH-1, SH7034 family) with mask ROM, or HD6477034 with one-time-programmable ROM; 64 KB inside | documented (parts); reported (size: [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| P3 | Program ROM | JV-880: 256 KB (2 Mbit), IC17; JV-1080: 1 MB (8 Mbit), IC20 or IC16 with IC19 | documented |
| P4 | Wave ROM | JV-880: 4 MB in two LH5375 chips; JV-1080: 8 MB in four uPD23C16000 | documented |
| P5 | Sound chip | JV-880: TC6116AF (GP4), 28 voices; JV-1080: XP (MBCS30109B), 64 voices | documented (parts, 64 voices); reported (28 voices: [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| P6 | Wave expansion | JV-880: 8 MB board and 2 MB PCM card, 14 MB in all; JV-1080: four 8 MB boards and a PCM card | documented |
| P7 | Display | JV-880: 24 characters × 2 lines (HD44780) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| P8 | Rack | JV-880 1U; JV-1080 2U | documented |
| P9 | Backup | a CR2032 cell on the main board of each | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD6435328 (IC16), JV-880 | CPU with 32 KB internal ROM | internal ROM `0x00000`–`0x07FFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H2 | mask ROM in a 32-pin socket (IC17), JV-880 | program, 256 KB; service part a programmed 27C020 | `0x10000`–`0x3FFFF`, and its first 64 KB at `0x40000` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H3 | TC6116AF, GP4 (IC22), JV-880 | sound generator and effects, 23.2 MHz | `0x0F000`–`0x0F3FF` | documented; address and clock reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H4 | HG62E11B24FS gate array (IC26), JV-880 | LCD interface, card I/O, chip selects, interrupts, panel scan | `0x0F400`–`0x0F403` | documented (role); address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H5 | HD44780, JV-880 | LCD | `0x0F404`–`0x0F405` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H6 | LH5375N2, LH5375N3 (IC27, IC25), JV-880 | wave ROMs A and B, 2 MB each | the GP4's bus | documented |
| H7 | HM65256 PSRAM (IC24), JV-880 | effects RAM, 256 Kbit | the GP4's bus | documented |
| H8 | LC36256 (IC18), JV-880 | battery RAM, 32 KB | `0xC0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H9 | PCM69AP (IC3), uPD6376 (IC8), JV-880 | DACs, main and sub | — | documented |
| J1 | HD6437034C12F or HD6477034F20 (IC15), JV-1080 | CPU, SH-1, 64 KB internal ROM (mask or OTP) | — | documented |
| J2 | LH53880S (IC20, 42-pin socket) or 2 × TMS27C040 (IC16, IC19, 32-pin sockets), JV-1080 | program, 8 Mbit | `0x0A000000`–`0x0A0FFFFF` | documented; address code |
| J3 | MBCS30109B, XP, JV-1080 | sound generator and effects DSP, with a 24.576 MHz oscillator | — | documented |
| J4 | 4 × uPD23C16000 (IC29–IC26), JV-1080 | wave ROMs A–D, 2 MB each | the XP's bus | documented |
| J5 | M60205-0601FP gate array (IC1), JV-1080 | control, panel, LCD | — | documented |
| J6 | HM62864 SRAM (IC17), JV-1080 | static RAM, battery-backed by inference | from `0x09000000` (inferred: the code keeps settings and the test-mode flag there) | documented (part); inferred (backup, address) |
| J7 | TC511664 DRAM (IC18), 2 × M5M44256 DRAM, JV-1080 | working and effects memory, 1 Mbit each; which serves which not stated | — | documented (parts) |
| J8 | 3 × uPD63200, JV-1080 | DACs, one per output pair | — | documented |

## Memory map

JV-880 only, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) (a skeleton
driver, marked not working and without sound); not checked against a schematic. The H8/532 has a
1 MB space.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x07FFF` | the CPU's internal ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A2 | `0x08000`–`0x0DFFF` | RAM, also seen at `0xA8000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A3 | `0x0F000`–`0x0F407` | the GP4's registers, the gate array, the LCD | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A4 | `0x10000`–`0x4FFFF` | the program ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A5 | `0xA0000`–`0xBFFFF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A6 | `0xC0000`–`0xD7FFF` | battery RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| A7 | `0xE0000`–`0xF7FFF` | the DATA card; reads `FF` when empty | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |

JV-1080, from the 1.02 program ROM (code), partial: only what the code reaches is listed. The SH-1's own areas are
Hitachi's (documented). The program's sizes (64 KB internal, 1 MB external, 8 MB of waves) are also in
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)'s ROM table (reported), and its
CPU core and bus model in the [gearmulator source](https://github.com/dsp56300/gearmulator/tree/main/source/cpu/sh2).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A8 | `0x00000000`–`0x0000FFFF` | the CPU's internal ROM, 64 KB; not in the dump | documented (SH7034, size); code (absent from the image) |
| A9 | `0x05FFFE00`–`0x05FFFFFF` | the SH7034's on-chip registers; the serial ports at `0x05FFFEC0` (SCI0) and `0x05FFFEC8` (SCI1) | documented (Hitachi); code (used) |
| A10 | from `0x09000000` | battery RAM: settings and the test-mode flag at `0x0901ED5C`; its size not pinned | code; battery inferred |
| A11 | `0x0A000000`–`0x0A0FFFFF` | the 1 MB program ROM, starting with the vector-like table | code |
| A12 | `0x0FFFF000`–`0x0FFFFFFF` | the CPU's internal RAM, 4 KB; some interrupt entries point here | documented (SH7034); code (entries) |

Where the XP chip, the gate array and the DRAM sit was not traced.

## Sources

Roland's service notes for both units; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp);
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md). Full list in [sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md).
