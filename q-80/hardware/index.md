# Kawai Q-80: hardware

From Kawai's [Q-80 owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html) (1989) unless a row says
otherwise. No service manual, schematic or photograph of the board was found, so no chip is identified.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | records up to 16 channels at once (documented) |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | playback, clock, echo of the input as set by SYSTEM ECHO (documented) |
| IO3 | MIDI THRU | out | 5-pin DIN | MIDI | a copy of MIDI IN, unaltered (documented) |
| IO4 | TAPE SYNC IN, OUT | in; out | 1/4" jacks | sync tone to and from a tape track | the jack size reported ([Music Technology, Nov 1988](https://www.muzines.co.uk/articles/kawai-q80/1138)) |
| IO5 | METRONOME | out | 1/4" jack | click, mono unbalanced (inferred) | the jack size reported ([Music Technology](https://www.muzines.co.uk/articles/kawai-q80/1138)) |
| IO6 | FOOT SW | in | 1/4" jack | switch pedal: start/stop, continue/stop or punch in/out | documented; jack size reported ([Music Technology](https://www.muzines.co.uk/articles/kawai-q80/1138)) |
| IO7 | DC IN | in | small round socket | 10 V AC from Kawai's own adaptor | 10 V documented; AC and the small socket reported ([Sound On Sound, Feb 1989](https://www.muzines.co.uk/articles/fighting-hard/4495)) |
| IO8 | Disk drive | both | 3.5" slot | double-sided double-density floppy | documented |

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

The Q-80 makes no sound. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

All digital except the tape sync and metronome interfaces. The boxes are functions the manual describes; the chips
behind them are not known.

```mermaid
flowchart LR
  panel([keys, LEDs, dial]):::ext -.-> cpu["CPU, not identified; program ROM"]:::dig
  cpu -.-> lcd["LCD, 2 x 16, backlit"]:::dig
  midiin([MIDI IN]):::ext --> cpu
  midiin --> thru([MIDI THRU]):::ext
  cpu --> midiout([MIDI OUT]):::ext
  cpu <--> ram["battery RAM: songs, 64 KB SysEx"]:::dig
  cpu <--> fdd["3.5 inch 2DD drive"]:::dig
  tin([TAPE SYNC IN]):::ext --> tape["tape sync interface"]:::ana
  tape --> cpu
  cpu --> tout["tape tone, metronome"]:::ana --> jacks([TAPE SYNC OUT, METRONOME]):::ext
  foot([FOOT SW]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The program is unknown; one box.

```mermaid
flowchart LR
  in([MIDI IN]):::ext --> prog["stock program, not read: record, play, edit, data filer, disk"]:::dig --> out([MIDI OUT]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sound | none: a MIDI sequencer | — | documented |
| K2 | Sequencer | 10 songs of 32 tracks, a tempo track and 100 motifs each; 96 clocks a beat | digital, CPU not identified | documented |
| K3 | Data filer | 64 KB of RAM holds received SysEx in 10 files × 16 tracks × up to 999 blocks | digital | documented |
| K4 | Storage | battery-backed RAM (a lithium cell, about five years) and the floppy drive | digital | documented |
| K5 | Tape sync | a tone recorded to tape and followed back; the unit sends MIDI clock while following it | analogue interface, digital timing | documented; the circuit not known |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | not known |
| P2 | Program memory | inside the unit, not loaded from disk; chip type not known | reported ([Sound On Sound, Feb 1989](https://www.muzines.co.uk/articles/fighting-hard/4495)) |
| P3 | RAM | battery backed; 26,000 notes of song memory (up to 15,000 in one song) plus 64 KB for SysEx; chip sizes not known | documented |
| P4 | Display | 2 lines of 16 characters, backlit LCD | documented |
| P5 | Sequencer | 32 tracks, one MIDI channel each; up to 16 recorded at once; 32-voice polyphony; tempo 40–250 | documented |
| P6 | Disk | 3.5" 2DD; 112 files, 150,000 notes (640 KB) per disk | documented |
| P7 | Size, weight | 390 × 232 × 68 mm, 2.2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | CPU | — | not known |
| H2 | not identified | program ROM; Kawai's replacement is part P130B | — | documented ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |

## Memory map

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | not known | no schematic, service manual or code was read | not known |

## Sources

The [owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html) (panel, specifications), the reviews in
[Music Technology](https://www.muzines.co.uk/articles/kawai-q80/1138) and [Sound On Sound](https://www.muzines.co.uk/articles/fighting-hard/4495),
and [Kawai's FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z). Full list in [sources.md](https://wiki.jamtronix.com/q-80/sources/index.md).
