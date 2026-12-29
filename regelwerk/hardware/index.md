# Doepfer Regelwerk: hardware

Everything here is from Doepfer's manual, product page and mailing-list answers, and one review. Doepfer names no
processor, RAM or other chip besides the EPROM type; no schematic or service manual was found.

## I/O

All rows: documented (Doepfer's manuals, D1 and D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN 1, MIDI IN 2 | in | 5-pin DIN | MIDI | control, sync, remote values and SysEx dumps; little or no merge to the outputs |
| IO2 | MIDI OUT 1, MIDI OUT 2 | out | 5-pin DIN | MIDI | fader and key events to either or both; sequencer notes on OUT 1 only; real-time on either or both |
| IO3 | SYNC | in or out | 5-pin DIN | DIN sync (Roland-compatible), 0–5 V square clock | output normally; input in `Din Sync` mode; an LFO can clock it |
| IO4 | CV 1–8 | out | 3.5 mm jack | 0 to about 5 V, 1 V per octave | sequencer tracks 1–8 only; note 36 = 0 V, note 100 = 5 V; notes outside are folded into the end octaves |
| IO5 | GATE 1–8 | out | 3.5 mm jack | 0 / +5 V, on = +5 V | sequencer tracks 1–8; no inverted (Korg MS) setting |
| IO6 | 9V DC | in | DC plug | 7–12 V DC, at least 500 mA; outer ring ground, inner positive (centre positive) | no power switch; a diode protects against reversed polarity; the 230 V internal-supply version was not offered |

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

The Regelwerk makes no sound: it moves MIDI, sync and control voltages. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

Digital, apart from the fader voltages and the CV and gate outputs. No chip is named in the documents, so the boxes are
the functions the manual describes (inferred).

```mermaid
flowchart LR
  mi([MIDI IN 1, 2]):::ext --> cpu["processor, not named; EPROM 27C512 or 27C010"]:::dig
  cpu --> mo([MIDI OUT 1, 2]):::ext
  sync([SYNC]):::ext -.-> cpu
  cpu -.-> sync
  fad([24 faders]):::ext --> adc["fader reading, 8-24 per second"]:::conv --> cpu
  keys([72 keys, encoder]):::ext -.-> cpu
  cpu --> ram["non-volatile memory: presets, patterns, snapshots"]:::dig
  ram --> cpu
  cpu -.-> lcd["2 x 16 LCD, 56 LEDs"]:::dig
  cpu --> dac["CV output"]:::conv --> cv([CV 1-8, GATE 1-8]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the processor, stock firmware

The program is read in part (V1.70, code); the boxes are the jobs the manual gives it (inferred).

```mermaid
flowchart LR
  subgraph P["Regelwerk program V1.7x (not read)"]
    direction LR
    rx["MIDI in: match faders 1-24, learn, dumps"]:::dig --> fm["fader mode: events, strings, mute"]:::dig
    seq["sequencer: 8 tracks x 16 steps"]:::dig
    clk["clock: internal, MIDI 1 or 2, DIN"]:::dig -.-> seq
  end
  fm --> tx["MIDI OUT 1, 2"]:::dig
  seq --> tx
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
| K1 | Fader box | 24 faders, each with an event or string, range, actuation mode, output and input mode; 24 keys with on/off events and mute | digital, the processor | documented |
| K2 | Sequencer | 8 tracks of 16 steps, note events only; per track channel, base note, step time, gate time, end step; faders 9–24 set the steps' notes or velocities | digital | documented |
| K3 | Clock | internal 50–255 BPM, or MIDI clock at IN 1 or IN 2, or DIN sync | digital | documented |
| K4 | CV and gate | one CV and one gate per track, in parallel with MIDI | converter, type not stated | documented |
| K5 | Sound generation, audio in or out | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | an 8051 family CPU, very probably an 80C32 with external ROM; not named in any document | code (the 8051 start and vectors); inferred (the part); documented (absence) |
| P2 | Program memory | one EPROM: 27C512 (28 pins, 64 KB) on the first main board, to autumn 1998; 27C010 (32 pins, 128 KB) on the second; V1.3 used 65,004 bytes of the first | documented ([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm), [mailing-list summary](https://doepfer.de/faq/rw_faq.htm)) |
| P3 | Second main board | shipped from the end of 1998; about 98% compatible with the first, with larger memories. Doepfer gives eight times the program memory and four times the data memory, though the EPROM it names is only twice the size | documented ([mailing-list summary](https://doepfer.de/faq/rw_faq.htm)); the mismatch is in the source |
| P4 | User memory | 64 presets, 64 patterns, up to 128 snapshots; strings, names and snapshots share a dynamically managed area whose use is shown as a percentage; how it is kept at power-off not stated | documented |
| P5 | Panel | 24 faders of 60 mm (Radiohm at first, ALPS from about summer 1999, with a new front panel, since the screw holes differ), 72 keys, 56 LEDs (red, blue as an option), 2 x 16 LCD, an endless encoder (the alpha dial) | documented ([product page](https://doepfer.de/rw_e.htm), [mailing-list summary](https://doepfer.de/faq/rw_faq.htm)); reported (the LCD is backlit: [Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| P6 | Case | light grey 19-inch, 5 HU; about 3 inches deep | documented; reported (depth: [Sound On Sound](https://www.soundonsound.com/reviews/doepfer-regelwerk)) |
| P7 | Power | external 9 V DC supply, no switch | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 27C512 or 27C010 EPROM, socketed | program | not known | documented |
| H2 | Processor | an 8051 family CPU (part not known) | — | code; documented (not named) |

## Memory map

The code space holds the 65,388-byte V1.70 image from `0x0000`, as the [Ghidra quick start](https://wiki.jamtronix.com/regelwerk/boot-and-firmware/index.md#ghidra-quick-start) maps it; the external data memory is not yet mapped.

## Sources

The manual and Doepfer's pages ([sources.md](https://wiki.jamtronix.com/regelwerk/sources/index.md)); no schematic or service manual.
