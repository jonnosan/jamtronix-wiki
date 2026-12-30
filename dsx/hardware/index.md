# Oberheim DSX: hardware

From Oberheim's DSX service manual of February 1982 ([Electrongate](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf)) and the
processor-board, switch-board and rear-panel schematics of 1 Dec 1981 ([sheet 1](https://www.electrongate.com/obfiles/dsx_sch1.png),
[sheet 2](https://www.electrongate.com/obfiles/dsx_sch2.png), [sheet 3](https://www.electrongate.com/obfiles/dsx_sch3.png),
[switch board](https://www.electrongate.com/obfiles/dsx_sch5.png), [rear panel](https://www.electrongate.com/obfiles/dsx_sch6.png)) unless a
row says otherwise. Schematic facts are tagged documented; what we read into them is inferred; what the 3.04 image shows is tagged code.

## I/O

All rows: documented (DSX service manual and schematics), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Computer interface | both | 37-pin D-sub, cable of 40-way ribbon with a 37-pin plug at each end | the synth's 16 address lines, 8 data lines and its read, write, memory-request, interrupt and bus-request lines (Oberheim's parallel "System" bus) | to an OB-X, OB-SX, OB-Xa or OB-8 ([F1](https://wiki.jamtronix.com/dsx/index.md#F1)); also called the Oberheim parallel buss ([Vintage Synth Explorer](https://vintagesynth.com/oberheim/dsx), reported) |
| IO2 | CV 1–8 | out | 1/4" jacks | control voltage, 1 V an octave, 0 to 9 V in the test | from one shared converter through sample-and-holds (documented) |
| IO3 | GATE 1–8 | out | 1/4" jacks | gate, 0 V or about +12 V | from an addressable latch through open-collector drivers (documented) |
| IO4 | Clock in | in | 1/4" jack, three contacts | clock pulses, 96 a quarter note (the Oberheim System clock); the ring once enabled remote start | inserting a plug turns external clock on ([3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=3), documented) |
| IO5 | Clock out | out | 1/4" jack | clock pulses; no sync offset applied | documented |
| IO6 | Sync in, sync out | in; out | 1/4" jacks | sync-to-tape tone: 2400/4800 Hz, the changes between them 40 to 400 times a second | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=11)) |
| IO7 | To cassette in, to cassette out | out; in | 1/4" jacks | data tape: one cycle of 4800 Hz for a 1, 2400 Hz for a 0 | [file-formats.md](https://wiki.jamtronix.com/dsx/file-formats/index.md#cassette) |
| IO8 | Click out | out | 1/4" jack | metronome click | documented |
| IO9 | Footswitch (STOP/PLAY) | in | 1/4" jack | a contact to ground | play and stop; punch in and out from 3.01 (documented) |
| IO10 | Memory protect, cassette, speaker | in | rear slide switches | memory protect; cassette enable (enters cassette mode); internal 8 Ω speaker on or off | documented |
| IO11 | External keyboard | in | connector B on the switch board | a key matrix read through the switch scan | test 7 shows its lowest key (documented); no keyboard product named |
| IO12 | Power | in | mains, internal transformer | a voltage-setting caution label in the parts list | polarity not stated; no DC input |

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

The DSX makes no sound but its metronome. Solid arrows carry data or control voltages, dotted arrows control.

### Physical: chips and sockets

Digital from the Z80 to the converter; the CV sample-and-holds, the cassette and sync filters and the click are analogue.

```mermaid
flowchart LR
  panel([buttons, 16-character display, LEDs]):::ext -.-> cpu["Z80, 2.46 MHz; 3 x 2732 EPROM"]:::dig
  ram["6116 RAM x 8 to 15, battery backed"]:::dig --> cpu
  rtc["40103 timer: real-time clock"]:::dig -.-> cpu
  bus([37-pin computer interface]):::ext --> buf["74LS244/245 buffers to the synth's bus"]:::dig
  buf --> cpu
  cpu --> dac["7520/7533 converter"]:::conv
  dac --> sh["4051 + eight sample-and-holds"]:::ana --> cv([CV 1-8]):::ext
  cpu --> gl["4099 gate latch"]:::dig --> gate([GATE 1-8]):::ext
  tape([cassette, sync, clock jacks]):::ext --> fsk["FSK encoder and detector"]:::ana
  fsk --> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Z80, stock firmware

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    seq["10 sequences of tracks 0-9; 10 merges"]:::dig --> play["note on and off by real-time clock"]:::dig
    nmi["NMI from the synth: read vector, take its bus"]:::dig -.-> play
    tape["cassette save, load, check"]:::dig -.-> seq
  end
  clk(["timer, clock in or tape sync"]):::ext -.-> play
  play --> syn(["synth RAM: notes for voices 1-8"]):::ext
  play --> cvs(["CV and gate outputs"]):::ext
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Hardware add-ons are on the synth side: [Encore Electronics' OB8-MK](https://encoreelectronics.com/cont_ob8mk.html) gives an OB-8 MIDI and lets DSX notes out of its MIDI port (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Timing | a 40103 counter loaded from a 74LS374 latch interrupts the Z80; external clock and sync-to-tape pulses reach the same interrupt logic | digital | documented (schematic sheet 2) |
| K2 | Synth link | the synth's interrupt line sets a flip-flop driving the DSX's NMI; the DSX raises BUSRQ on the synth and drives its address, data and strobes through buffers | digital | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=15), schematic sheet 1) |
| K3 | CV converter | one 7520/7533 multiplying converter with an LM329 reference and a TL081, multiplexed by a 4051 into eight held outputs (TL084 and LM324); offset trimmer T1 and volts-per-octave trimmer T2 | converter, analogue | documented |
| K4 | Gates | a 4099 addressable latch and 74LS05 drivers with pull-ups to +12 V; eight DIP switches inside, read by the program | digital | documented; what the DIP switches set in normal use not stated |
| K5 | Cassette out | a 74LS393 divides the clock to 38.4 kHz; gates pick 19.2 or 38.4 kHz by the data bit; a 4018 Johnson counter and three resistors make a rough sine of 2400 or 4800 Hz, then a filter | digital, analogue | documented |
| K6 | Cassette in | a level detector with a 4-second delay tells the Z80 a signal is present; a high-gain amplifier squares the signal and the program times each positive half-period | analogue; timing in software | documented |
| K7 | Sync to tape | the clipped tone's edges preset an 8-bit down counter clocked at 154 kHz; at 2400 Hz it runs out, at 4800 Hz it doesn't, and each change of state interrupts the CPU | digital | documented |
| K8 | Power-fail | a power-up (PUP) circuit gates the RAM chip selects and write line, so memory is not written while the supply comes and goes | digital | documented (schematic); ECOs 209, 215 and 216 rework it |
| K9 | Metronome | a one-shot drives the 8 Ω speaker and the click out | analogue | documented |
| K10 | Sound generation | none: notes are played by the synth or by CV-controlled instruments | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80 (U65 on the schematic; IC 64 in the test text), 4.9152 MHz crystal divided by two: 2.4576 MHz | documented |
| P2 | Program memory | three 2732 EPROMs, 12 KB; before ECO 202 two 2732s and a 2716, 10 KB | documented |
| P3 | RAM | 6116 static RAMs of 2 KB: eight on the basic board (16 KB), seven more on the memory expansion (14 KB); on a battery-backed supply | documented; the sizes inferred from the part |
| P4 | Capacity | 3,000 notes (3,133 from 2.00; 3,120 before) basic, 6,000 expanded; 10 sequences of tracks 0–9 (track 0 holds tempo, end time and program changes), 10 merges | documented |
| P5 | Timing | 96 pulses a quarter note; tempo shown in beats a minute | documented |
| P6 | Display | sixteen characters from four DL1414 four-character LED displays; LEDs from four 74LS374 latches | documented |
| P7 | Outputs | 8 CV, 8 gate; the synth's 8 voices over the interface | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 (U65) | CPU | — | documented |
| H2 | 2732 EPROMs U76, U63, U75 | program, labelled `-0`, `-1`, `-2` in that order | `0000`–`2FFF`, 4 KB each in that order | documented; addresses code (3.04 runs as one image in that order) |
| H3 | 6116 RAM U55–U58, U68–U71 | basic memory, RAM0–RAM7 | `8000`–`BFFF`, 2 KB each | documented; addresses inferred from the decoder |
| H4 | 6116 RAM U59–U62, U72–U74 | memory expansion, RAM8–RAM14 | `C000`–`F7FF` | documented; addresses inferred |
| H5 | 74LS139 U50, 74LS42 U49 and U34 | program and I/O decoding below `8000`: converter, gate, timer, interface, NMI, cassette, LED, display and metronome strobes | not settled | documented |
| H6 | 74C42 U45, U46 | RAM decoders on A11–A13, enabled by A15, A14 and the power-up signal | — | documented |
| H7 | 74LS244 U35, U36; 74LS245 U37; 74LS244 U38 | the synth's address and data buses and its strobes; U38 also reads the cassette and sync lines | — | documented |
| H8 | 40103 U47 | real-time clock divider | — | documented |
| H9 | 7520/7533 U22, 4051 U18 | CV converter and its multiplexer | — | documented |
| H10 | 4099 U39 | gate latch | — | documented |
| H11 | DL1414 ×4 | display | — | documented |

## Memory map

From the processor-board schematic (inferred) and the 3.04 code; the service manual gives no addresses for the DSX itself, only for the synth's RAM.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`7FFF` | program EPROMs and memory-mapped I/O, split by a 74LS139 on A13–A14 and two 74LS42s on A10–A12 | inferred |
| A1a | `0000`–`2FFF` | the program, EPROMs `-0`, `-1`, `-2` | code |
| A1b | `4400` | computer-interface control latch; start-up writes `20` to it | code; the bit meanings not read |
| A1c | `6000`–`60E6` | called by the program as code; the read takes it for code copied there at boot, though the schematic shows no DSX RAM here ([Q6](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md#Q6)) | code; the conflict inferred |
| A2 | `8000`–`BFFF` | RAM0–RAM7, the basic memory, battery backed; the program's working variables are here too (from `8000`) | inferred; the variables code |
| A3 | `C000`–`F7FF` | RAM8–RAM14, the memory expansion | inferred |
| A4 | synth `4001`–`4009` | the synth's held-keys buffer, read by the DSX | documented |
| A5 | synth `4010`–`4017` | the note for each of the synth's eight voices: bits 0–5 the note, bit 6 hold, bit 7 gate; written by the DSX | documented |
| A6 | synth `402E` | the synth's current program, changed by the DSX | documented |
| A7 | synth `40AA` | the synth's computer-interface flag | documented |
| A8 | synth `40E0`–`40EF` | the OB-Xa's (not the OB-X's or OB-SX's) panel switch and key bits | documented |

The 3.04 code addresses the synth locations A5 to A8 at those same addresses while it holds the bus (code). The schematic carries hand corrections around the third EPROM's select (ECO 202); the code runs as one 12 KB block, which settles the program's place for 3.04 (code).

The read also finds `IN` and `OUT` instructions on a handful of port numbers (`09`, `10`, `2A`, `2E`, `AA`, `C6`, `CC`, `E8`, `ED`, `EE`), which it takes for the cassette, clock and display latches (code). Our reading of the schematic puts the I/O strobes on memory addresses below `8000` ([A1](#A1), inferred), and some of these numbers may be data read as code, so which, if any, are real ports is open.

## Sources

The service manual's technical notes, computer interface description, connector and parts lists, and schematics; the ECOs; the 3.04 image read in Ghidra ([R1](https://wiki.jamtronix.com/dsx/sources/index.md#R1)). Full list in [sources.md](https://wiki.jamtronix.com/dsx/sources/index.md).
