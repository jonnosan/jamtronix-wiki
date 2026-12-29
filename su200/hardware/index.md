# Yamaha SU200: hardware

From one unit opened on 20 Dec 2026, with the owner's manual for the specifications. No schematic or service manual
was read: a service manual exists (listed in [sources.md](https://wiki.jamtronix.com/su200/sources/index.md)), but we could only see its preview.

## I/O

All rows: documented (the owner's manual's specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | STEREO OUTPUT L, R | out | 2 × 1/4" jack | analogue audio, mono each, line level; balanced or not: not stated | stereo pair |
| IO2 | LINE INPUT L, R | in | 2 × 1/4" jack | analogue audio, mono each, line level; balanced or not: not stated | L alone for a mono source |
| IO3 | MIC INPUT | in | 1/4" jack | analogue audio, mono, microphone; balanced or not: not stated | a plug here disables LINE INPUT |
| IO4 | PHONES | out | stereo mini jack | analogue audio, stereo; balanced or not: not stated | |
| IO5 | MIDI IN | in | not stated | MIDI | |
| IO6 | 3.3V CARD | in, out | SmartMedia slot | memory card | 3.3 V cards only |
| IO7 | DC IN | in | DC barrel, voltage not stated | power | polarity not stated; Yamaha PA-3B. A 9 V DC, 0.67 A adaptor powered a unit and its panel (measured 20 Dec 2026; audio and MIDI not tried) |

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

Analogue at the sockets and converters. The sound engine is under a soldered can and was not seen; the two small chips beside the analogue section were not read. So everything on the sound path is **inferred** from the unit's layout and the manual.

```mermaid
flowchart LR
  in(["Line in, mic in"]):::ext --> pre["input stage"]:::ana --> ad["A/D, not identified"]:::conv --> eng["sound engine under the can"]:::dig
  eng --> da["D/A, not identified"]:::conv --> op["output stage"]:::ana --> out(["Stereo out, phones"]):::ext
  io(["pads, knobs, ribbon, MIDI IN"]):::ext -.-> cpu["H8S/2357 CPU"]:::dig -.-> eng
  cpu <-.-> fl["1 MB flash"]:::dig
  cpu <-.-> dr["2 MB DRAM"]:::dig
  sm(["SmartMedia"]):::ext <-.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound engine, stock firmware

The engine is one unread box:

```mermaid
flowchart LR
  e["sound engine: program and chip not known"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

What the owner's manual says the unit does with sound, whichever chip does it:

```mermaid
flowchart LR
  s["sampler: up to 6 voices"]:::dig --> fx["effect or filter"]:::dig --> o["stereo out"]:::dig
  a["Audio In, switched through"]:::dig --> fx
  o -->|"resample"| s
  c["pads, ribbon, effect knobs"]:::dig -.-> s & fx
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Pads can be set to receive the effect or not; a pad that does not goes straight to the output (not drawn).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BD1 | Sound source | playback of user samples; 6 mono voices at standard grade, 2 at high | digital, chip not seen | documented |
| BD2 | Effects | six types: loop remix, slice, tech mod, distortion or lo-fi, delay, filter; scratch from the ribbon | digital, chip not seen | documented |
| BD3 | Filter | one of the six effect types, cutoff and resonance | digital, chip not seen | documented |
| BD4 | Envelope and LFO | the tech mod effect has an LFO; no per-voice envelope or LFO is described in what we used | digital | inferred |
| BD5 | Conversion | converters not identified | converter | inferred |
| BD6 | Control | the H8S CPU reads the panel and MIDI and drives the engine | digital, H8S/2357 | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Hitachi H8S/2357 F-ZTAT (HD64F2357F20): H8S/2600 core, on-chip flash, 20 MHz grade, clocked from crystal X1 (marked `D200K0`, read as 20.000 MHz) | measured 20 Dec 2026 (markings); inferred (crystal frequency from its marking) |
| H2 | Program memory | the CPU's on-chip flash (128 KB on the H8S/2357 F-ZTAT parts) | inferred (no separate program ROM on the board; the size from Hitachi's part range, the hardware manual not read here) |
| H3 | Sample and setting storage | 1 MB flash, Intel 28F800B5 | measured 20 Dec 2026 (marking); inferred (its use) |
| H4 | Working memory | 2 MB DRAM, OKI MSM5118160D (1M × 16, fast page mode, 60 ns) | measured 20 Dec 2026 (marking); documented (OKI datasheet) |
| H5 | User wave memory | 896 KB, 24 samples; sampling grades 44.1, 22.05, 11.025 and 5.5125 kHz | documented (owner's manual) |
| H6 | Polyphony | 6 mono voices at STD grade or lower, 2 at HI; a stereo sample counts as two | documented |
| H7 | Sound engine | under a soldered shield can on the main board, with its own crystal X2; not seen | measured 20 Dec 2026 (the can) |
| H8 | Storage | SmartMedia slot, 3.3 V cards only | documented; measured 20 Dec 2026 (the socket) |
| H9 | MIDI | MIDI IN only; no OUT or THRU | documented |
| H10 | Audio | stereo line out, stereo line in, mono mic in (a plug there disables the line input), phones | documented |
| H11 | Power | Yamaha PA-3B adaptor or 6 × AA; on batteries the backlight stays off | documented |
| H12 | Backup battery | none fitted. Two empty pads marked BT1 and BT2 sit near the top edge of the main board | measured 20 Dec 2026; inferred (what the pads are for) |

## Boards

| ID | Board | What is on it | Tag |
|---|---|---|---|
| B1 | **DM** `XW365` (marked `#A0528`) | the main board: CPU, flash, DRAM, glue logic, the sound engine under its can, SmartMedia socket, power and audio jacks, MIDI IN | measured 20 Dec 2026 |
| B2 | **PN** `XW366` | the panel board: pad and button contacts with about 16 diodes (DA1–DA16, the key matrix); no ICs on the side seen | measured 20 Dec 2026 |
| B3 | `XW570` | a small board beside the panel board with a row of pins; most likely the display connection | measured 20 Dec 2026 (the board); inferred (its role) |
| B4 | ribbon controller | its own part, named in the service manual's disassembly list | reported (the service manual's description) |

The DM board connects to the PN board by three ribbon cables and a bundle of single wires. A copper foil shield,
partly glued down, covers the back of the DM board. The base lifts off with the battery leads still attached; the black
lead can pull off the DM board when the case is closed again (measured 20 Dec 2026).

## Chips

All on the DM board. The component side is the one facing the panel.

| ID | Ref | Marking | Role | Tag |
|---|---|---|---|---|
| C1 | IC7 | Yamaha label `©2000 YAMAHA XY095E`; under it **HD64F2357F20**, `H8S/2357`, `0A3`, Japan (Hitachi logo) | CPU, with the firmware in its on-chip flash | measured 20 Dec 2026 (markings); inferred (firmware location) |
| C2 | IC16 | Yamaha label `©2000 YAMAHA XY321C0`; under it **E28F800B5B70** (Intel logo, Intel Flash mark) | 8 Mbit (1 MB) Smart 5 boot-block flash: TSOP-48, bottom boot block, 70 ns | measured 20 Dec 2026 (markings); documented (Intel datasheet) |
| C3 | IC13 | **OKI M5118160D-60J**, made in Thailand | 1M × 16 DRAM, 60 ns | measured 20 Dec 2026; documented (OKI datasheet) |
| C4 | IC17 | Toshiba **VHCT245A** | 8-bit bus transceiver | measured 20 Dec 2026 |
| C5 | IC15 | Toshiba **VHC273** | octal D flip-flop (a latch) | measured 20 Dec 2026 |
| C6 | IC8 | Toshiba **VHC04** | hex inverter | measured 20 Dec 2026 |
| C7 | IC12 | Toshiba **74VHC139** | dual 2-to-4 decoder (address decoding) | measured 20 Dec 2026 |
| C8 | IC21 | Toshiba **VHCT08A** | quad AND gate | measured 20 Dec 2026 |
| C9 | IC20 | **29M33** | most likely a 3.3 V regulator | measured 20 Dec 2026 (marking); inferred (role) |
| C10 | under the can | not seen | the sound engine | measured 20 Dec 2026 (the can) |
| C11 | IC2, IC14 (back of the DM board) | not read | two 20-pin-class SOICs beside the analogue section; converters or analogue parts | measured 20 Dec 2026 (the packages); inferred (roles) |
| C12 | IC18 and one more 8-pin SOIC (back) | not read | small analogue or support parts | measured 20 Dec 2026 (the packages) |

Toshiba date codes on the logic run from `0032H` to `0036H`, which reads as weeks 32 to 36 of 2000 (inferred).

## Memory map

Not known: no firmware was read and no schematic was seen.

## Sources

The unit itself, the owner's manual and the chip makers' datasheets (details in [sources.md](https://wiki.jamtronix.com/su200/sources/index.md)).
