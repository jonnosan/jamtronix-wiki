# Roland TB-303: hardware

The hardware model is taken from the TB-303 Service Notes and from MAME 0.289's TB-303 driver ([`roland_tb303.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tb303.cpp)), and checked
against the ROM where noted ([sources.md](https://wiki.jamtronix.com/tb-303/sources/index.md)). The driver models the CPU, the key and LED matrix, the RAM decode and
the interrupt; in 0.289 pattern memory never reads back, and the tempo clock, the pitch latch, the gate, four panel LEDs and
the battery LED are not modelled. "emulated (MAME 0.289)" is explained in the [README](https://wiki.jamtronix.com/tb-303/index.md). The CPU has **no
external address bus**: the SRAM and the panel both hang off the nine ports, so the "address" of everything is a set of port
lines.

## I/O

All rows: documented (owner's manual and Service Notes), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 6.3 mm jack | analogue audio, mono; balanced or not: not stated | 10 kΩ; to an amplifier |
| IO2 | HEADPHONE | out | stereo jack, size not stated | analogue audio, stereo; balanced or not: not stated | for headphones of 8–30 Ω |
| IO3 | MIX IN | in | 6.3 mm jack | analogue audio, mono or stereo not stated; balanced or not: not stated | 100 kΩ, unity gain |
| IO4 | SYNC | in | 5-pin DIN | clock, run/stop and tap | DIN sync, not MIDI |
| IO5 | CV OUT | out | 3.5 mm mini jack | CV (pitch), 1 V/oct | +1 to +5 V |
| IO6 | GATE OUT | out | 3.5 mm mini jack | gate | 0 V off, +12 V on |
| IO7 | AC adaptor | in | DC barrel (9 V) | power | polarity not stated; BOSS ACA series |

It also runs on four 1.5 V cells (documented). WAVEFORM on the rear is a switch, not a socket.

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

An analogue voice. The CPU is a sequencer: it sends the voice a pitch, a gate, accent and slide. The voice's circuits are those of the Service Notes.

```mermaid
flowchart LR
  sync(["SYNC IN or TEMPO clock, keys, switches"]):::ext -.-> cpu["CPU, µPD650C-133"]:::dig
  ram["3 x µPD444C SRAM"]:::dig -.- cpu
  cpu -.-> dac["pitch latch, R-2R D/A"]:::conv -.-> sl["slide circuit"]:::ana -.-> vco["VCO, waveform switch"]:::ana
  sl -.-> cv(["CV OUT"]):::ext
  cpu -.->|"gate, accent"| env["envelopes, accent circuit"]:::ana
  cpu -.-> gate(["GATE OUT"]):::ext
  vco --> vcf["VCF"]:::ana --> vca["VCA, BA662"]:::ana --> mix["output mixer, headphone amp"]:::ana --> out(["OUTPUT, HEADPHONE"]):::ext
  min(["MIX IN"]):::ext --> mix
  env -.-> vcf & vca
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the µPD650C, stock firmware

The CPU makes no sound.

```mermaid
flowchart LR
  keys(["keys, Mode and Track switches"]):::ext -.-> scan["panel scan, 1.8 ms interrupt"]:::dig
  clk(["SYNC: run, clock, tap"]):::ext -.-> scan
  scan -.-> seq["pattern and track player and editor"]:::dig
  seq <-.-> mem(["pattern SRAM"]):::ext
  seq -.-> o(["pitch, gate, accent, slide"]):::ext
  seq -.-> led(["LEDs"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Stock units cannot be reprogrammed (mask ROM). These replace the CPU itself with a board in its socket; neither was read here.

```mermaid
flowchart LR
  in(["keys, SYNC"]):::ext -.-> os["OS-303: its own program, not read"]:::dig -.-> v(["to the same analogue voice"]):::ext
  in -.-> re["RE-CPU: emulates the original program"]:::dig -.-> v
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Sources: [djphazer/OS-303](https://github.com/djphazer/OS-303), [sunflowr/recpu](https://github.com/sunflowr/recpu) (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BK1 | Oscillator | one, sawtooth or square, 1 V per octave | analogue | documented |
| BK2 | Pitch and slide | a 6-bit number latched into a resistor ladder; slide smooths the step | digital (CPU), converter, analogue | documented; code (the lines) |
| BK3 | Filter | resonant low-pass ladder | analogue | documented |
| BK4 | Envelopes and accent | started by the gate; accent raises level and filter sweep | analogue | documented |
| BK5 | Amplifier | BA662 transconductance amplifier | analogue | documented |
| BK6 | LFO | none | — | documented |
| BK7 | Effects, drive | none | — | documented |
| BK8 | Sequencer | patterns and tracks in battery-backed SRAM | digital, CPU | documented; code |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | **IC8**, NEC **µPD650C-133**: a 4-bit µCOM-43-class microcontroller with 2 KB of internal mask ROM, internal 4-bit RAM and nine ports A–I; no external address bus | documented; reported (MAME); code (the program runs as µCOM-43) |
| H2 | Program memory | 2 KB mask ROM inside the CPU (image `d650c-133.ic8`, 2048 bytes); no external program memory | reported (MAME); code |
| H3 | CPU clock | an LC oscillator (a TI S74230 device): **2.2 µs per clock** (MAME runs it at 454545 Hz) | documented; reported (MAME) |
| H4 | Scan / tempo interrupt | an external interrupt clock of **1.8 ms** (MAME's `irq_clock`, 1800 µs, 10 % duty): the scan tick | documented; reported (MAME) |
| H5 | Pattern / track memory | **three** NEC **µPD444C** 1024×4 static CMOS SRAMs (IC5, IC3, IC4) = **3072 nibbles**, battery-backed | documented; reported (MAME); code |
| H6 | Sound engine | a monophonic analogue bass voice (oscillator, ladder low-pass filter, envelope), with accent and slide. The program drives a **pitch-CV D/A and a gate**; the voice itself is analogue and not in the program | documented; code (the program's outputs) |
| H7 | I/O | **CV/GATE** out: the pitch control voltage from an **R-2R ladder D/A** (R74–90) and the **GATE** (ON = +12 V). **No MIDI, no tape or cartridge port** | documented; code (no such routine); reported (MAME) |
| H8 | Rear SYNC jack | a DIN **sync input** carrying the transport as the sequencer's STATUS lines: pin 1 **RUN/STOP** (PA0), pin 2 **GND**, pin 3 **TEMPO CLOCK** (PA3), pin 4 **TAP** (PA1). Pin 5 is wired to PA2, which the program never tests. The same connector as the TR-606's. No MIDI | documented; code (the STATUS lines) |

## Chips

| ID | Ref | Part | Role | Ports | Tag |
|---|---|---|---|---|---|
| C1 | IC8 | NEC µPD650C-133 | the CPU: panel scan, LEDs, pattern and track memory, pitch CV and gate | — | documented; reported (MAME); code |
| C2 | IC3–IC5 | µPD444C, 1024×4 static CMOS, three of them | pattern and track memory, battery-backed | data PC; address PD, PF, PE0–1; select PE2–3 | documented; reported (MAME); code |
| C3 | IC2 | 4556 decoder | decodes port-E bits 2,3 to one SRAM chip-enable: 0 = none, 1 = IC5, 2 = IC3, 3 = IC4 | PE2–3 | documented; reported (MAME) |
| C4 | — | LC oscillator (TI S74230) | the CPU clock | — | reported (MAME) |

## Memory map

The ports are the whole memory and I/O map. The bit order and uses are read from the code; the chip select and
the interrupt period come from MAME's driver and the Service Notes.

### Ports

| ID | Port | Dir | Use | Tag |
|---|---|---|---|---|
| P1 | A | in | multiplexed key/switch inputs; with H = 15, the **STATUS group**: PA0 run/stop, PA1 TAP, PA2 SYNC pin 5 (unused), PA3 tempo clock | documented; code |
| P2 | B | in | multiplexed key inputs; with H = 15, **bit 0** is SYNC pin 2, normally ground: the reset service-loader line | documented; code |
| P3 | C | i/o | external SRAM data nibble; between accesses, four LEDs: bit 0 TIME MODE, 1 A#, 2 PITCH MODE, 3 NORMAL MODE | documented; code |
| P4 | D | out | SRAM A0–A3, **and** pitch bits 0–3 (latched by port I bit 1) | documented; code |
| P5 | E | out | SRAM A8/A9 (bits 0, 1) and the chip select (bits 2, 3 → 4556); bit 0 is also the **ACCENT** line, latched with the pitch | documented; code |
| P6 | F | out | SRAM A4–A7 (bit 3 / A7 selects the note or the flag plane), **and** pitch bits 4–5 on bits 0–1 | documented; code |
| P7 | G | out | the 4×4 LED-matrix rows (driven from RAM `$0C`–`$0F`) | code; reported (MAME) |
| P8 | H | out | the input/LED **mux select, active-low** (MAME inverts it); H = 15 selects the port-A STATUS group | code; reported (MAME) |
| P9 | I | out | **bit 0** SRAM write (high = write, inverted by a transistor to /WE), **bit 1** the pitch and accent latch; held high it is also **SLIDE** on, **bit 2** the **GATE** | documented; code |

### Panel and matrix

The keyboard enters notes as the chromatic keys **C C# D D# E F F# G G# A# B**; the black keys double as DEL/INS
and the numeric/step legends (1–8, 9/Step, 0/3n, 100/A, 200/B). The controls are a **Mode** rotary (Pattern Play /
Pattern Write / Track Play / Track Write), a **Track / Pattern-Group** rotary (tracks 1–7, groups I–IV), and the
**Function, Pitch Mode, Time Mode, Pattern Clear, DEL, INS, Back, Run/Stop** and **Tap** keys (documented). The
scan matrix, from MAME's input ports cross-checked to the scan row each key is read on:

| ID | Scan row (port H low) | port A (switches) | port B (keys) | Tag |
|---|---|---|---|---|
| K1 | H0 | Mode rotary (2 bits), DEL/C#, INS/D# | 1/C, 2/D, 3/E, 4/F | reported (MAME); code |
| K2 | H1 | Track / Pattern-Group (3 bits) | 5/G, 6/A, 7/B, 8/C | reported (MAME); code |
| K3 | H2 | Pattern Clear, Function, Pitch Mode, Time Mode | 9/Step, 0/3n, 100/A, 200/B | reported (MAME); code |
| K4 | H3 | — | F#, G#, A#, Back | reported (MAME); code |
| K5 | mux 0 (H = 15) | STATUS group: PA0 run/stop, PA1 TAP, PA2 SYNC pin 5 (unused), PA3 tempo clock | — | code; reported (MAME) |

### CPU internal RAM

| ID | Cells | Use | Tag |
|---|---|---|---|
| N1 | `$00`, `$01`, `$03`–`$06`, `$09` | the scanned key/switch snapshot, one group per scan row | code |
| N2 | `$04` | the H2-row port-A snapshot (Pattern Clear / Function / Pitch Mode / Time Mode): selects the pitch-write or time-write handler | code |
| N3 | `$07` | the upper part of the 6-bit pitch (bits 4–5); the lower four bits go straight to port D | code |
| N4 | `$0A` / `$0B` | the note / the step's flags: bit 0 DOWN, 1 UP, 2 ACCENT, 3 SLIDE | code |
| N5 | `$0E`, `$0F`, `$0D`, `$0C`, `$02` | **the LEDs**: the four matrix rows (keys 1–4; 5–8; DOWN, UP, ACCENT, SLIDE; C#, D#, F#, G#) and, on port C, TIME MODE, A#, PITCH MODE, NORMAL MODE | code |
| N6 | `$10` / `$11` / `$12` | the bar number's decimal digits: hundreds, tens, units | code |
| N7 | `$13`, `$14`, `$15` | the current track bar: bar >> 4, bar & 15, track | code |
| N8 | `$1B` | the last STATUS reading: bit 0 run/stop, 1 TAP, 3 clock; rising edges of TAP and clock set CPU flags | code |
| N9 | `$1C` | the scan-slot counter (init 15), the interrupt's `JPA` index | code |
| N10 | `$1F` | the note key whose LED is to be lit, 0–12 (C to C'); also the bar's transpose | code |
| N11 | `$25`, `$2C`, `$2D` | the **PLAY** pointer into pattern SRAM (port E, A0–3, A4–7) | code |
| N12 | `$2C`–`$2F` ↔ `$3C`–`$3F` | the shadow-pointer swap that saves the read cursor around edits | code |
| N13 | `$2F` | the transpose, added to every note while it is switched on | code |
| N14 | `$35` / `$36` | metronome and LED-flash phase: `$36` counts clocks 0–5, `$35` counts sixteenths 0–7 | code |

### Interrupt

Every ~1.8 ms the external interrupt (`$03C`–`$095`) does the panel scan: it saves context (`XHR`/`XLS`/`XAZ`),
drives the mux on port H, reads the STATUS group on port A and edge-detects two bits into F flags, then runs
**one of four matrix rows per tick** by `JPA` on RAM `$1C` — the row's LED on port G, the keys read on ports A/B
into RAM `$00`–`$06`,`$09` — and returns `EI; RT` at `$095`. The boot-to-scan settle and the per-tick scan were
watched in a MAME run (the machine lands in the `$04E`/`$050` scan page and the RAM cells tick as expected).
(code; emulated (MAME 0.289))

## Sources

MAME's TB-303 driver (the port map, the three uPD444C + 4556, the 4×4 matrix, the interrupt and the ROM hashes), the TB-303
Service Notes (the schematic's port, SYNC, accent and slide lines, the chip list including IC8/IC2, the R-2R CV D/A, the
+12 V gate, the 2.2 µs clock and 1.8 ms interrupt, and the SYNC-jack pinout), NEC's µCOM-43 data for the CPU, and
the owner's manual for the panel. No board was examined. See [sources.md](https://wiki.jamtronix.com/tb-303/sources/index.md).
