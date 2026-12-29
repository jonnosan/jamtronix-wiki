# Yamaha QX5FD: hardware

From Yamaha's QX5FD owner's manual, specifications page ([polynominal](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 80) unless a row says otherwise. No schematic or service manual was available, so the chips are not identified.

## I/O

All rows: documented (QX5FD owner's manual, specifications, p. 80), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | 5-pin DIN | MIDI | recorded; sync and dump requests |
| IO2 | MIDI OUT | out | 5-pin DIN | MIDI | playback, clock, echo of MIDI IN as set in MIDI 2 |
| IO3 | MIDI THRU | out | 5-pin DIN | MIDI | a copy of MIDI IN (documented: [QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf)) |
| IO4 | TAPE IN, TAPE OUT | in; out | jack, size not stated | FSK tape sync, timing clock only | on the QX5 the same jacks also save and load data to cassette; the QX5FD's Load/Save jobs have no tape job (documented) |
| IO5 | CLICK | out | jack, size not stated | metronome, mono | plugging it in silences the internal click |
| IO6 | FOOT SWITCH | in | jack, size not stated | on/off footswitch (Yamaha FC-4, FC-5) | Start, Start/Stop or Continue/Stop, set in Setup job 5 |
| IO7 | Disk drive | in/out | 3.5" slot | 2DD disks, 720 KB | |
| IO8 | Mains | in | cable | 120 V 60 Hz (US, Canada) or 220–240 V 50/60 Hz; 15 W | no DC input |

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

It makes no sound beyond a click: these show its data paths. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

All digital apart from the click and the FSK interface. The CPU, program memory, RAM, floppy controller and drive are not identified.

```mermaid
flowchart LR
  mi(["MIDI IN"]):::ext --> cpu["CPU, not identified"]:::dig --> mo(["MIDI OUT"]):::ext
  mi --> th(["MIDI THRU"]):::ext
  pan(["switches, dial, footswitch"]):::ext -.-> cpu
  cpu -.-> lcd["LCD, 2 x 16, backlit"]:::dig
  cpu <--> ram["sequence RAM, about 20,000 notes"]:::dig
  cpu <--> fdc["floppy controller, not identified"]:::dig <--> fdd(["3.5-inch 2DD drive"]):::ext
  cpu <--> fsk["FSK sync in, out"]:::ana <--> tape(["TAPE IN, OUT"]):::ext
  cpu -.-> clk["click"]:::ana --> co(["CLICK"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

As the manuals describe it; the firmware has not been read.

```mermaid
flowchart LR
  mi(["MIDI IN"]):::ext --> ia["INPUT ASSIGN, filters"]:::dig --> t1["track 1: all recording"]:::dig
  t1 --> mem["tracks 1-8, macros 1-32"]:::dig
  mem --> play["playback: 8 tracks, up to 4 macros"]:::dig --> oa["OUTPUT ASSIGN, 32-note key table"]:::dig --> mo(["MIDI OUT"]):::ext
  clk["clock: internal, MIDI or FSK"]:::dig -.-> play
  mem <--> disk["disk files, SysEx dump"]:::dig
  ia -.-> echo["echo"]:::dig --> mo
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
| BB1 | Sound source | none: it plays other instruments over MIDI; only a metronome click | — | documented |
| BB2 | Recording | always into track 1, real time, punch-in or step; other tracks are filled by exchanging or copying from track 1 | digital, CPU | documented |
| BB3 | Playback | eight tracks; a macro event in a track starts that macro, up to four at once, and macros may call macros | digital, CPU | documented |
| BB4 | Note tracking | 32-note key tables for playback and for recording; no more than 32 notes can be held at once | digital, CPU | documented |
| BB5 | Clock | internal, MIDI clock or FSK from tape | digital, CPU; FSK interface | documented |
| BB6 | Storage | sequence RAM; disk through a floppy controller | digital | documented |
| BB7 | Filters, envelopes, effects | none | — | documented (none described) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68HC11 family | code (the instruction set fits the HC11 and not the 6301) |
| P2 | Program memory | not identified | — |
| P3 | Sequence memory | about 20,000 notes, or 15,000 with velocity; shown free in blocks of about 80 notes, 250 when empty | documented; the block size from the [QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf) |
| P4 | Sound | none; click output only | documented |
| P5 | Tracks | 8 tracks, 32 macros, 4 macros playing at once, 32 notes held at once | documented |
| P6 | Resolution | 96 clocks a beat in step and event edit | documented ([QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf)) |
| P7 | Display | 16 characters, 2 lines, backlit LCD | documented |
| P8 | Panel | TEMPO, MEASURE, TRACK, CLOCK, DISPLAY, AUTO LOCATE, F1–F4, SHIFT, RECORD, STOP/CONTINUE, START and a dial; LEDs on TEMPO, AUTO LOCATE, RECORD, START | documented |
| P9 | Disk | 3.5" 2DD, 720 KB; up to 99 files | documented |
| P10 | Size, weight | 350 × 300 × 75 mm, 3 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | CPU | Motorola 68HC11 family | — | code |
| H2 | Floppy disk controller | WD1772 | not known | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11748)) |
| H3 | 3.5" floppy drive | Toshiba ND-352S-A, 2DD | — | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=11748)) |

A Gotek drive emulator running [FlashFloppy](https://github.com/keirf/flashfloppy/wiki/Host-Platforms#qx1-qx5fd) is reported to work in the drive's place, jumpered as a Shugart drive at S0 with HFE image files; [chriswareham.net](https://www.chriswareham.net/studio/floppy_emulators.html) lists a QX5FD on a FlashFloppy Gotek too (reported).

## Memory map

From the code: the CPU's space as the program uses it. The program ROM's top half sits at `0x8000`–`0xFFFF`;
the bottom half is paged in below that through a bank register, so a file offset under `0x8000` is not the address it
runs at.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x0002` | the panel's key matrix, read only | code |
| A2 | `0x0200`–`0x0206` | the LCD and panel gate array: control `0x0201`, LCD data `0x0204`, LCD command `0x0205` | code |
| A3 | `0x0500`, `0x0700` | output latches; `0x0700`, written 29 times, very probably the bank register; the write routines `0xB5C4`, `0xB59E` and `0xB5E7` are among the most called in the fixed ROM | code; inferred (the bank register) |
| A4 | about `0x2000`–`0x5FFF` | RAM: the MIDI state at `0x20xx`, the stack near `0x40DC`, the device number at `0x5FC3`, the sequence memory | code |
| A5 | `0x8000`–`0xFFFF` | the fixed half of the ROM: reset, the vectors at `0xFFF0`–`0xFFFF`, the self-test (`0x86BE`), the main loop | code |
| A6 | external | a 6850-type ACIA for MIDI | code |

## Sources

The QX5FD and QX5 owner's manuals. Full list in [sources.md](https://wiki.jamtronix.com/qx5fd/sources/index.md).
