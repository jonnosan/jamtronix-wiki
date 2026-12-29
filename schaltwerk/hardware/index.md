# Doepfer Schaltwerk: hardware

Everything here is from Doepfer's manual and product page. Doepfer names no processor, RAM or other chip besides the
EPROM type; no schematic or service manual was found.

## I/O

All rows: documented (Schaltwerk users manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN 1, MIDI IN 2 | in | 5-pin DIN | MIDI | sync, notes for the effects, program changes, hold controllers, SysEx; no merge |
| IO2 | MIDI OUT 1 | out | 5-pin DIN | MIDI | the sequencer's data, real-time, dumps |
| IO3 | MIDI OUT 2 | out | 5-pin DIN | MIDI | real-time only (software 1.1) |
| IO4 | SYNC | in or out | 5-pin DIN | DIN sync (Roland-compatible), 0–5 V; pin 3 clock, pin 1 start (+5 V) / stop (0 V) | output normally; input in `ExtDinSync` |
| IO5 | CV1 1–8 | out | 3.5 mm jack | 0 to about 5.6 V (the product page says 0–5 V), 1 V per octave | the tracks' note numbers (or controller values); notes 36–100 span the range, those outside clip to its ends |
| IO6 | CV2 1–8 | out | 3.5 mm jack | velocity | one per track |
| IO7 | GATE 1–8 | out | 3.5 mm jack | 0 / +5 V, on = +5 V | one per track |
| IO8 | Mains (230 V version) | in | mains inlet, not described further | AC | internal supply and a mains switch, so no DC polarity applies |
| IO9 | 9V DC (export version) | in | DC plug | 7–12 V unregulated DC, at least 500 mA; outer ring ground, inner positive (centre positive) | right of the five DIN sockets; no switch; a diode protects against reversed polarity; 115 V units are sold with an external supply |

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

The Schaltwerk makes no sound: it moves MIDI, sync and control voltages. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

Digital, apart from the CV and gate outputs. No chip is named in the documents, so the boxes are the functions the
manual describes (inferred).

```mermaid
flowchart LR
  mi([MIDI IN 1, 2]):::ext --> cpu["processor, not named; EPROM 27C512 or 27C010"]:::dig
  cpu --> mo([MIDI OUT 1, 2]):::ext
  sync([SYNC]):::ext -.-> cpu
  cpu -.-> sync
  keys([216 keys, encoder]):::ext -.-> cpu
  cpu --> ram["non-volatile memory: 128 patterns, 16 songs"]:::dig
  ram --> cpu
  cpu -.-> lcd["2-line LCD, 200 LEDs"]:::dig
  cpu --> dac["CV output"]:::conv --> cv([CV1, CV2, GATE x 8]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the processor, stock firmware

The program has not been read; the boxes are the jobs the manual gives it (inferred).

```mermaid
flowchart LR
  subgraph P["Schaltwerk program V1.3x (read in part)"]
    direction LR
    rx["MIDI in: notes, program changes, holds, dumps"]:::dig --> fx["effects: arpeggio, record, transpose, chord, gater"]:::dig
    fx --> seq["8 tracks x 16 steps, master track 8"]:::dig
    song["songs: 128 steps of patterns"]:::dig -.-> seq
    clk["clock: internal, MIDI 1 or 2, DIN"]:::dig -.-> seq
  end
  seq --> tx["MIDI OUT 1"]:::dig
  seq --> cv["CV and gate"]:::conv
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
| K1 | Sequencer | 8 tracks of 16 steps, each track any of six event types, with its own channel, base note and velocity, step, gate and delay times, start and end steps and run mode | digital, the processor | documented |
| K2 | Effects | per track, driven by notes at a chosen input: arpeggiator, step and overdub record, transpose, chord trigger; gater without input | digital | documented |
| K3 | Pattern and song control | 128 patterns, links of 2 or 4 patterns (32 or 64 steps), 16 songs; changes wait for the master track (8) to finish | digital | documented |
| K4 | Clock | internal 50–240 BPM, or MIDI clock at IN 1 or IN 2, or DIN sync; a master tempo can override the patterns' tempos | digital | documented |
| K5 | CV and gate | two CVs and a gate per track, in parallel with MIDI | converter, type not stated | documented |
| K6 | Sound generation, audio in or out | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | an 8051 family CPU, very probably an 80C32 with external ROM; not named in any document | code (the 8051 start); inferred (the part); documented (absence) |
| P2 | Program memory | one EPROM: 27C512 on the first main board, to autumn 1998; 27C010 on the second | documented ([download page](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)) |
| P3 | User memory | 128 patterns, an edit pattern and a pattern clipboard; 16 songs of 128 steps and a song edit buffer; link, remote and edit-mode settings kept; how it is kept at power-off not stated | documented |
| P4 | Panel | 216 keys and 200 LEDs (red, blue as an option): 8 x 16 step keys, 8 track On and 8 Select keys, 32 pattern and 4 bank keys, 8 song and 2 song-bank keys, two link keys, 16 menu keys, 8 real-time keys; a 2-line LCD and an endless encoder | documented ([product page](https://doepfer.de/sw.htm), manual) |
| P5 | Case | grey 19-inch desk-style case, 8 HU, about 485 x 355 x 120 mm, about 4 kg | documented ([product page](https://doepfer.de/sw.htm)) |
| P6 | Power | internal supply on 230 V units; an external 9 V supply on 115 V and export units | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 27C512 or 27C010 EPROM, socketed, with a version sticker | program | not known | documented |
| H2 | Processor | an 8051 family CPU (part not known) | — | code; documented (not named) |

## Memory map

From V1.30's code, in part.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | CODE `0x0000`–`0xE562` | the program: reset `0x0000` jumps to `main` at `0x01A0`; the interrupt vectors at `0x0003`–`0x002B` jump on (serial, the MIDI input, to `0x7CA5`) | code |
| A2 | external data `0x2000`–`0x5BC0` | the MIDI receive ring buffer, read and written at `0x7F53` | code |
| A3 | external data, near `0x0928` | the parameters | code |

## Sources

The manual and Doepfer's pages ([sources.md](https://wiki.jamtronix.com/schaltwerk/sources/index.md)); no schematic or service manual.
