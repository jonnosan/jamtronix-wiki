# Roland TR-909: hardware

Addresses are hexadecimal, for v4.0 unless marked v1. "SN p.N" is a page of the service notes, "OM p.N" a printed
page of the owner's manual (details in [sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md)). No unit was examined.

## I/O

All rows: documented (the owner's manual's specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MASTER OUT L | out | jack (size not stated) | mono unbalanced | 6 V p-p, 1 kΩ; drawn taking a two-contact plug |
| IO2 | MASTER OUT R (MONO) | out | jack (size not stated) | mono unbalanced | as IO1 |
| IO3 | MULTI OUT BD | out | jack (size not stated) | mono (balance not stated) | |
| IO4 | MULTI OUT SD | out | jack (size not stated) | mono (balance not stated) | |
| IO5 | MULTI OUT LT | out | jack (size not stated) | mono (balance not stated) | |
| IO6 | MULTI OUT MT | out | jack (size not stated) | mono (balance not stated) | |
| IO7 | MULTI OUT HT | out | jack (size not stated) | mono (balance not stated) | |
| IO8 | MULTI OUT RIM SHOT | out | jack (size not stated) | mono (balance not stated) | |
| IO9 | MULTI OUT CLAP | out | jack (size not stated) | mono (balance not stated) | |
| IO10 | MULTI OUT HI HAT | out | jack (size not stated) | mono (balance not stated) | |
| IO11 | MULTI OUT CRASH | out | jack (size not stated) | mono (balance not stated) | |
| IO12 | MULTI OUT RIDE | out | jack (size not stated) | mono (balance not stated) | |
| IO13 | SYNC IN | in | 5-pin DIN | DIN sync: run/stop, clock, continue | input only |
| IO14 | START/STOP | in | jack (size not stated) | footswitch (start/stop) | Roland DP-2 |
| IO15 | TRIG OUT (RIM SHOT) | out | jack (size not stated) | trigger, +14 V | 20 ms in the specifications, 18 ms in the text |
| IO16 | SAVE/OUT | out | jack (size not stated) | tape data and tape sync | |
| IO17 | LOAD/IN | in | jack (size not stated) | tape data and tape sync | |
| IO18 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO19 | MIDI OUT (1) | out | 5-pin DIN | MIDI | |
| IO20 | MIDI OUT (2) | out | 5-pin DIN | MIDI | |
| IO21 | CARTRIDGE | in, out | M-64C slot | RAM memory cartridge | |
| IO22 | AC inlet | in | mains inlet (2- or 3-pin by voltage) | power | 14 W |

Plugging a MULTI OUT removes that voice from the mix. The specification list names no headphone jack.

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

A hybrid: bass, snare, toms, rim shot and clap are analogue; hi-hats, crash and ride are samples with analogue envelopes. The CPU gives both kinds a trigger and a 6-bit accent level.

```mermaid
flowchart LR
  ctl(["panel, MIDI, SYNC IN"]):::ext -.-> cpu["CPU, uPD7811G"]:::dig
  cpu -.->|"trigger latches"| osc & rs & pcm
  cpu -.-> acc["accent latches, resistor DACs"]:::conv -.-> osc & rs & vca
  osc["bass, snare, toms: oscillators, shapers, amplifiers"]:::ana --> mix
  nz["shift-register noise"]:::dig --> osc & rs
  rs["rim shot, clap: filtered"]:::ana --> mix
  pcm["counters, sample ROMs"]:::dig --> dac["6-bit DACs"]:::conv --> vca["envelope amplifiers, filters"]:::ana --> mix
  mix["level knobs, mixer"]:::ana --> out(["Master Outs"]):::ext
  mix --> multi(["Multi Outs"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The CPU makes no sound.

```mermaid
flowchart LR
  subgraph CPU["uPD7811G, ROM program"]
    direction LR
    clk["internal, MIDI, DIN or tape clock"]:::dig -.-> seq["sequencer, shuffle, flam"]:::dig
    midi["MIDI receive"]:::dig -.-> trg
    midi -.->|"velocity"| acc
    seq -.-> trg["triggers, one scan long"]:::dig
    seq -.-> acc["accent bytes, from tables"]:::dig
    pot["TOTAL ACCENT, CPU's ADC"]:::conv -.-> acc
  end
  trg -.-> v["voices"]:::ana
  acc -.-> d["accent DACs"]:::conv
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. The documented ROM revisions are all Roland's.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BL1 | Bass drum | swept oscillator, waveshaper, amplifier, plus a click of pulse and noise | analogue | documented (service notes p.4-6) |
| BL2 | Snare, toms | two oscillators (snare) or three (toms) with a pitch bend, plus filtered noise | analogue | documented (service notes p.4-6) |
| BL3 | Rim shot, clap | rim: three band-pass filters and a clipper; clap: band-passed noise with a repeated envelope | analogue | documented (service notes) |
| BL4 | Hats, crash, ride | 6-bit PCM, then an analogue envelope; on the cymbals the envelope is rebuilt from the sample address | digital ROM; converter; analogue | documented (service notes p.5-6, p.11) |
| BL5 | Accent | a 6-bit level per voice group, held until the next write | digital, CPU; converter | documented (service notes p.4-5); code |
| BL6 | LFO, effects | none; the only drive is the rim shot's clipper | — | documented |
| BL7 | Conversion | resistor-array DACs for accent, 6-bit DACs for the samples | converter | documented (service notes p.11) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voices | 11: BD, SD, LT, MT, HT, RS and HC are analog; closed/open hi-hat, crash and ride are 6-bit PCM | documented (SN p.4–5; OM p.39) |
| H2 | Sequencer | 2 banks × 3 pattern groups × 16 patterns, up to 16 steps, 4 scales; 4 tracks per bank sharing 896 measures | documented (OM p.12, p.15–17, p.24, p.39) |
| H3 | Outputs | mix L and R/mono, plus 10 individual outs; plugging one in takes that voice out of the mix | documented (OM p.32, p.39; SN p.12) |
| H4 | MIDI | 1 IN, 2 OUT | documented (OM p.39) |
| H5 | Sync | DIN sync **in only**; tape sync in and out (FSK); an RS trigger out (+14 V, 20 ms in the specifications, 18 ms in the OM text); a start/stop foot switch | documented (OM p.34–39; SN p.1, p.5) |
| H6 | Storage | battery RAM (2 × AA); tape SAVE/VERIFY/LOAD; the M-64C memory cartridge; the SysEx bank dump | documented (OM p.4, p.19–23, p.33; SN p.16) |
| H7 | Tempo | 37–290 BPM | documented (OM p.39, SN p.1) |
| H8 | Programmer | Atsushi Hoshiai wrote the program; the design team was Kikumoto, Oe and Hoshiai | reported ([Attack Magazine interview](https://www.attackmagazine.com/features/interview/atsushi-hoshiai-the-man-behind-the-tr-909/)) |

## Chips

| ID | Ref | Part | Role | Address | Tag |
|---|---|---|---|---|---|
| H9 | IC604 | NEC **µPD7811G** (`-033-036` in the parts list), 12.00 MHz crystal | main CPU. MODE0 and MODE1 are both pulled high, which selects external 64 KB with the internal ROM off, so it runs as a ROM-less µPD7810 | — | documented (SN p.2, p.8); mode table reported ([R-Massive RZ-1 article](https://zine.r-massive.com/?p=4597)); [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) models it as a µPD7810 |
| H10 | IC609 | M5M2764 EPROM or M5M2364 mask ROM, 8 KB | program | 0000–1FFF | documented (SN p.2, p.7, p.8) |
| H11 | IC608 | TC5565PL-15, 8 KB CMOS SRAM | pattern memory, battery-backed; its CE2 is on RESET | 2000–3FFF | documented (SN p.2, p.8) |
| H12 | IC606 | 74LS138 | decodes A13–A15 into 8 KB blocks: ROM, RAM, I/O, cartridge | — | documented (SN p.8) |
| H13 | IC610 / IC612, IC613 | 74LS244 / 2 × 74LS138 | key-matrix read / strobes for the voicing-board latches | 4000; 4001–400A | documented (SN p.4, p.8); addresses code |
| H14 | IC601 | HD14511 | driver for the 3-digit 7-segment display, latched by PB5 | port B | documented (SN p.5, p.8) |
| H15 | IC605 | PC-900 | MIDI IN opto-isolator | — | documented (SN p.2) |
| H16 | voicing IC1, IC10 | HD14174 | trigger latches | 4009, 400A | documented (SN p.4–5); addresses code |
| H17 | voicing IC2–IC9 | HD14174 + RM0621 resistor arrays | eight 6-bit accent DACs, each holding its level until next written (RS and HC share one, the cymbals share one) | 4001–4008 | documented (SN p.4–5, p.11); addresses code |
| H18 | voicing IC69, IC62, IC54 | HN61256P C43, C42, C44 (32 KB mask ROMs) | hi-hat, crash and ride PCM | (voice board, not on the CPU bus) | documented (SN p.2, p.11); ROM names as in [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) |
| H19 | M-64C | 4 × TC5517 (2 KB each) = 8 KB, lithium cell, protect switch | memory cartridge | 6000–7FFF | documented (SN p.13; M-16C/M-64C sheet); address code |

## Memory map

Found from the service notes' decoder (SN p.8) and the code's accesses; the I/O roles were cross-checked with
[MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | 0000–1FFF | program ROM (8 KB). Reset vector `JMP 02CD` (v1 `02CB`). The serial interrupt vector `0028` → `162F`; the A/D interrupt vector `0020` counts down to the panel scan | documented (SN p.8); code |
| A2 | 2000–2FFF, 3000–3FFF | battery SRAM: **Bank I and Bank II**, 4 KB each, the same layout (see [file-formats.md](https://wiki.jamtronix.com/tr-909/file-formats/index.md)) | documented (SN p.8); the split code (`FF33`) |
| A3 | 4000 | read: the key row selected by PA0–PA4. The firmware reads keys only here | code; [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) agrees |
| A4 | 4001–4008 | write: the eight accent-DAC latches | code (the firmware's writes); which DAC is which voice reported ([MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp), [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)) |
| A5 | 4009, 400A | write: trigger latches 1 and 2 | code |
| A6 | 6000–6FFF, 7000–7FFF | M-64C cartridge Bank I and Bank II, each a byte-for-byte bank image | code (`11A5`–`11AA`, a block copy of 1000h bytes) |
| A7 | 8000–FEFF | not decoded (the decoder's outputs Y4–Y7 are unused) | inferred from SN p.8 |
| A8 | FF00–FFFF | on-chip RAM. Reset sets V = FF in both register banks, so every `V`-relative operand addresses FFxx | code (`02CD`–`02D0`) |

Every voice write goes through an image in on-chip RAM: once per panel scan one block move copies `FF00`–`FF09` to
`4001`–`400A` (`02B4`–`02BD`) [code].

### Ports and analog inputs

The port roles are from SN p.5 [documented]; the last column says what the firmware does with each [code].

All rows: documented (SN p.5) for the roles; code for the last column, unless a row says otherwise.

| ID | Pin | Documented role | What the code does |
|---|---|---|---|
| P1 | PA0–PA4, PB0–PB4 | key rows; LED scan | panel scan `012B`; LED/digit phases `01B3`–`02CC` |
| P2 | PB5 | 7-segment latch | |
| P3 | PB6–PB7 | tape data out (a 2-bit DAC) | tape writer `1D5F` |
| P4 | PC0 / PC1 | MIDI TxD / RxD | serial interrupt `162F` |
| P5 | PC2 | foot switch | its edge goes into `FF21` bit 2 |
| P6 | PC3 | tape data in | the tape reader polls its edges |
| P7 | PC4 | tape sync out | timer tones (T5 below) |
| P8 | PC5 / PC6 | DIN Start/Stop / Continue | polled in DIN mode: PC5 = Start/Stop (low = run, high = stop), PC6 = Continue (`135E`, `1365`, `12E2`; v1 `131B`, `1322`, `12BD`) |
| P9 | INT1 | DIN clock | `00BC`: sends F8, then runs the clock tick `17F8` |
| P10 | INT2 | (not listed) | tape sync in, an edge timer at `00C5` |
| P11 | AN0 | TEMPO pot | filtered into the tempo value v (T2) |
| P12 | AN1 | **unused (SN p.5)** | **cartridge sense: CR1 < 40h means a cartridge is present** (`034A`, `04CE`, `116A`). **The code contradicts the document.** [MAME's driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp) also has AN1 as a cartridge-sense to-do |
| P13 | AN3 | TOTAL ACCENT pot | TA = CR3 >> 3 (V5) |
| P14 | AN2, AN4–AN7 | unused | CR2 is never read |

### On-chip RAM variables (selected)

All code. The names are ours, or follow [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/firmware.md) (reported).

All rows: code (the names are ours, or follow Lemus: reported), unless a row says otherwise.

| ID | Address | Use |
|---|---|---|
| I1 | FF00–FF07, FF08/FF09 | DAC image; trigger images (`FF09` bit 3 = closed/open hi-hat select) |
| I2 | FF21 | key/transport event byte. Panel edges: bit 1 SCALE, bit 2 foot switch, bit 6 STOP/CONT, bit 7 START (suppressed while a modifier is held). MIDI requests: bit 3 FA, bit 4 FB, bit 5 FC |
| I3 | FF22 | raw key row 3 (TRACK 1 = bit 1, PATTERN 1 = bit 5; bit names as in [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp), reported) |
| I4 | FF33, FF34 | `bank_page`, the high address byte of every pattern/track access; the pattern group |
| I5 | FF3C, FF41, FF66 bit 2, FF74 | MIDI transmit channel, receive channel, omni-off bit, mono channel count |
| I6 | FF4B, FFD0 | slots for real-time bytes waiting for MIDI OUT (`FFD0` is v4.0 only) |
| I7 | FF4C–FF4E, FF80–FF9F | thru ring pointers and buffer. `FF4F`/`FF50` point at the transmit buffer |
| I8 | FF5A, FF5B, FF5C, FF60 | A/D-interrupt countdown (panel scan every 10th); clock phase; flam counter; ticks per step − 1 |
| I9 | FF63 | mode in the high nibble (80 track play, 40 track write, 20 pattern play, 10 pattern write); sync in the low bits (bit 0 MIDI, bit 1 DIN) |
| I10 | FF67 | bit 4 dump being sent, bit 5 load mode open, **bit 6 SysEx-thru bypass (nothing sets it)**, bit 7 tape-write cell wait |
| I11 | FF69 | bit 0 a thru message is being forwarded, **bit 1 thru gate (nothing sets it)**, bit 7 checksum of the received block good |
| I12 | FF6A, FF6B | LED scan phase; MIDI receive state |
| I13 | FF73, FF7D/FF7E | SysEx block counter; tape file number (BCD) |
| I14 | FFD1, FFD2 | v4.0 only: sequencer tick counter; tick phase at stop |

## Panel

- The panel has 16 main (step) keys with LEDs, mode, track, pattern-group, bank, shift and function keys, a
  3-digit 7-segment display and per-voice knobs [documented, OM p.8–10]. The keys are a 5-row matrix scanned on
  PA0–PA4 and read at `4000` [documented, SN p.5, p.8].
- The panel and voice scan runs on every 10th A/D interrupt (`FF5A` counts 9 to 0; `0020`–`0023`, `0131`), with
  the A/D interrupt masked during it (`01A9`–`02C8`) [code]. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)
  and [MAME](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp)
  give the A/D interrupt period as 192 µs [reported], which makes a **1.92 ms scan** [inferred].
- The scan ends in a five-way dispatch on `FF6A`, one branch per LED-column/digit phase (`01B3`–`02CC`) [code].
- Pressing SCALE sets the last step to 16 (12 for the triplet scales) **and clears the pattern's shuffle**
  (`0AAD`–`0AC4`); the owner's manual does not mention the shuffle part [code].
- In SHUFFLE/FLAM, key 8 does nothing [code].
- SHIFT + keys 12–16 are INS, DEL, SAVE, VERIFY and LOAD (table `0FEA`) [code].

## Voices and timing

### Sequencer and voice timing

| ID | Quantity | Fact | Where | Tag |
|---|---|---|---|---|
| V1 | Resolution | **48 ppqn**: a 16th is 12 ticks, a 32nd 6, an 8th triplet 16, a 16th triplet 8 | `0908`–`094B` | code |
| V2 | Scan | the panel and voice scan runs every 1.92 ms | `0020`–`0023`, `0131` | code; the A/D period reported (see Panel) |
| V3 | Trigger groups | group A (BD, SD, LT, MT) goes out on the scans after key rows 2/3 are read; group B (HT, RS, HC, HH, crash, ride) on the row-4 scans, alternately (`FF64` bit 7) | `013F`–`0176`, `0222`–`02B1` | code |
| V4 | Trigger pulse | triggers are latched by the scan's block move and cleared in the image at once, so **each lasts one scan (about 1.92 ms)**. The DACs hold their level, as does the closed/open hat select. Agrees with SN p.5 (a 2 ms trigger) | `02B4`–`02C1` | code; documented |
| V5 | Accent | TA = CR3 >> 3 (0–31) on TOTAL ACCENT steps, else 0. DAC byte = table[(base + TA) >> 1], with fixed bases per voice class: BD–HT 32h normal / 50h accent, RS and HC 50h, from the first table; closed hat 32h/50h and open hat, crash, ride 40h from the second. The first table has a dip, so **an accented BD–HT step with TA at 6–7 comes out softer than at TA 0** | `0962`–`096E`, `121D`–`1223`, `025E`–`02B1`; tables at `1F80`/`1FC0`, identical in v1.0 and v4.0 | code; the dip's effect computed from the tables (inferred) |
| V6 | Shuffle | 16th: even steps last 12 + s ticks, odd steps 12 − s. 32nd: (12 + s) >> 1 and 12 minus that, so settings 1/2, 3/4 and 5/6 give the same result. No shuffle on triplets. With an odd step count, the even-indexed last step is not lengthened. Agrees with OM p.26 | `0927`–`094B` | code |
| V7 | Flam | a step sets `FF5C` = f + 5, and only group-B scans count it down. The BD–MT main note fires on the first group-A scan after it reaches 0 (f + 4 or f + 5 group periods after the grace note, by phase); HT on the group-B scan where it passes below 0 (f + 5). The grace note is at normal level, the main note at accent level. **The interval does not depend on tempo.** With a two-scan group period (about 3.84 ms) that is about 15–50 ms. Agrees with OM p.26 | `0997`–`099B`, `0226`–`024C`, `09B1` | code; the ms range inferred. [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) reports 20–49 ms on a real unit (reported) |

### Sync

| ID | Item | Fact | Tag |
|---|---|---|---|
| T1 | Tempo modes | INT → MIDI → DIN, cycled with SHIFT + TEMPO MODE; powers up in INT. The manual says that in MIDI or DIN mode only the external source starts and stops it. In the code the panel still works: in DIN mode, and in MIDI mode on v1.0, START arms the unit and it runs as soon as clocks come; in MIDI mode on v4.0 START waits for a received Start or Continue; STOP/CONT stops it in every mode | documented (OM p.34–35); code |
| T2 | Internal tempo | one tick lasts ETM1 = floor(1099138 / B) µs, where B = 32 + floor(225 v / 256) and v is the filtered TEMPO A/D value, 1–254. That gives **36.39–290.02 BPM**; the display shows v + 36 (37–290). A recalled tempo memory clamps 0 → 1 and FF → FE (`1432`–`144C`, `13FC`–`1431`, `146C`–`1476`, `03FE`–`0404`) | code; the BPM range computed from the formula (inferred); agrees with OM p.39 |
| T3 | MIDI clock in | each F8 gives **two sequencer ticks**: one at once and one half the measured clock interval later. The first clock after Start reuses the stored half-period; when behind, a quarter interval is used to catch up. So 24 ppqn in, 48 inside (`17F8`–`1827`, `010B`–`0129`) | code; [lemus-dev/lemus](https://github.com/lemus-dev/lemus/blob/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909/docs/research.md) describes the same (reported) |
| T4 | DIN sync | input only. The DIN clock (INT1) runs the same two-ticks-per-clock routine, so **24 ppqn**; the documents give no rate. (`00BC`–`00C0`). Start/Stop (PC5) and Continue (PC6) are polled by the main loop, not by an interrupt (`135E`, `1365`, `12E2`) | documented (OM p.39, SN p.5); code; the rate inferred |
| T5 | Tape sync out | alternates 1202 Hz and 2404 Hz at every tick while running; 1202 Hz when stopped (v4.0 resets it at the stop tick) (`12D4`–`12DA`, `12C4`). Agrees with SN p.6 (1200/2400 Hz, a change every 1/48 quarter note) | code; documented |
| T6 | Tape sync in | INT2 edge timer. State 0 waits for a period of 256–511 µs, state 1 for one over 680 µs; **each frequency change is one tick** (`00C5`–`00F4`). Agrees with SN p.6 | code; documented |
| T7 | Song position | each measure counts (last step + 1) × {6, 3, 8, 4} / 6 sixteenths by scale, with the remainder carried (`1B4B`–`1B79`, table `1B53`). A position inside a measure is located to the 16th (`1AD1`–`1AFA`) | code |

### Voice architecture

From the service notes (SN p.4–6, p.11) [documented].

All rows: documented (SN p.4–6, p.11), unless a row says otherwise.

| ID | Voice | How it is made |
|---|---|---|
| N1 | BD | VCO with a pitch-sweep CV, waveshaper, VCA; the click from a pulse plus low-passed noise |
| N2 | SD | two VCOs reset by the trigger with a short pitch bend; "snappy" is filtered noise through a VCA |
| N3 | LT / MT / HT | three synced VCOs each, waveshaping, a shared tom-noise VCA |
| N4 | RS, HC | RS: three band-pass filters and a clipper; HC: band-passed noise with a multi-hit envelope plus a tail |
| N5 | HH | PCM from C43 through a 6-bit DAC, then an analog VCA and low-pass. One ROM holds both sounds: open plays from 0000, closed from 6000 (the play lengths inferred from SN p.5's table) |
| N6 | Crash, ride | PCM from C42/C44 through a 6-bit DAC. The envelope is rebuilt from the ROM **address** through a second DAC and VCA. Tune changes the sample clock |
| N7 | Noise | one shared 32-stage shift-register source |

## Sources

The service notes (first edition, 15 Jun 1984) for the chips, decoder and port roles; the owner's manual for the
specifications; the code read of v4.0 and v1.0 for addresses and behaviour;
[MAME's TR-909 driver](https://github.com/mamedev/mame/blob/782b0468f98d4a28175ad349afe0afdeeb1ff3d6/src/mame/roland/roland_tr909.cpp)
and [lemus-dev/lemus](https://github.com/lemus-dev/lemus/tree/808eb8c4a17daa7f8b06089e2448f827dd687f2c/machines/tr909)
for cross-checks. See [sources.md](https://wiki.jamtronix.com/tr-909/sources/index.md).
