# Ibanez HD1000: hardware

Chip markings are read from photos of one opened unit [measured 24 Dec 2026]. Nothing was traced or probed and no schematic was
found, so what each part does is from the owner's manual's circuit description, or inferred.

## I/O

All rows: documented (the owner's manual's specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT | in | 1/4" TS | mono unbalanced | Mic, instrument or line; 500 kΩ line, 5 kΩ mic |
| IO2 | FEEDBACK LOOP SEND | out | 1/4" TS | mono unbalanced | 1 kΩ, max +6 dBm |
| IO3 | FEEDBACK LOOP RECEIVE | in | 1/4" TS | mono unbalanced | 5 kΩ; normalled to SEND |
| IO4 | OUTPUT DRY | out | 1/4" TS | mono unbalanced | 1 kΩ, max +12 dBm |
| IO5 | OUTPUT MIX | out | 1/4" TS | mono unbalanced | 1 kΩ, max +6 dBm |
| IO6 | FOOTSWITCH | in | 1/4" TS | footswitch (momentary) | Bypass/effect |
| IO7 | AC cord | in | captive mains lead | mains power | 120 V or 220–240 V versions |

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

The dry path and the level handling are analogue; the delay and pitch shift are 8-bit digital. No schematic: the chips are read from one unit, their wiring follows the manual's circuit description and is otherwise inferred.

```mermaid
flowchart LR
  i(["INPUT"]):::ext --> pre["preamp, mic or line"]:::ana --> com["compressor, NE571"]:::ana --> ad["A/D: DAC08, comparator, HD14559"]:::conv --> ga["gate array, uPD65010"]:::dig
  ga <--> ram["2 x SRAM, 2K x 8"]:::dig
  ga --> da["2 x D/A, DAC08"]:::conv --> xf["switches, expander"]:::ana --> mix["mix amps"]:::ana --> om(["OUTPUT MIX"]):::ext
  pre --> mix
  pre --> od(["OUTPUT DRY"]):::ext
  xf --> fb(["SEND, RECEIVE"]):::ext --> pre
  clk["clock and LFO, HD14046 and others"]:::ana -.-> ga
  ctl(["buttons, footswitch"]):::ext -.-> cpu["CPU, uPD7502"]:::dig
  cpu -.-> lcd["LCD"]:::dig
  cpu -.->|"mode, time, shift"| ga
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the gate array and the CPU

The gate array is fixed logic, with no program. The CPU's mask ROM has not been read; it probably handles only the panel and display [inferred]. The two modes, as the manual describes them:

```mermaid
flowchart LR
  in["compressed input"]:::ana --> a["A/D, 8-bit"]:::conv --> w["write to delay memory"]:::dig
  w --> d["delay: two memories in a row, one read"]:::dig --> o1["D/A"]:::conv
  w --> s["harmonics: two memories, read faster or slower"]:::dig --> o2["2 x D/A, crossfaded"]:::conv
  o1 --> ex["expander, effect output"]:::ana
  o2 --> ex
  m["WIDTH and SPEED modulation"]:::ana -.-> d & s
  ex -->|"FEEDBACK"| in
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
| BB1 | Sound source | none: it processes its input; high FEEDBACK can self-oscillate | analogue and digital | documented |
| BB2 | Companders | compression before the A/D and expansion after the D/A, to stretch 8 bits | analogue, NE571 | documented; measured 24 Dec 2026 (the chips) |
| BB3 | Delay | up to 126, 252 or 504 ms; the longer ranges halve and quarter the sampling rate | digital, memory and gate array | documented; inferred (the gate array) |
| BB4 | Pitch shift | segments of 15 to 60 ms read faster or slower from two memory lines, crossfaded | digital and analogue | documented |
| BB5 | Modulation | sweeps the delay time or the pitch, 0.03 to 10 Hz | analogue | documented (the controls); inferred (the circuit) |
| BB6 | Filters | none identified as a chip; the bandwidth follows the range, so there are presumably filters in the op-amp stages | analogue | inferred |
| BB7 | Conversion | 8-bit linear; 16, 8 or 4 kHz | converter | documented |
| BB8 | Panel and display | the CPU reads the buttons and drives the LCD | digital, uPD7502 | documented (two processors); inferred (which is which) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NEC **µPD7502**: a 4-bit CMOS microcontroller with an LCD driver, 2 KB of mask ROM and 128 × 4 bits of RAM | measured 24 Dec 2026 (the marking); reported ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), p. 3-59) |
| H2 | Signal processing | a custom chip, most likely the NEC **µPD65010** gate array (1,300 gates) | measured 24 Dec 2026 (the marking); reported (gate count: [NEC 1988 selection guide](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1988_NEC_Product_Selection_Guide.pdf)); inferred (its job) |
| H3 | Delay memory | two 2K × 8 static RAMs, 4 KB in all. The manual gives them as 4K each. They are used one after the other for delay and side by side for pitch shift | measured 24 Dec 2026 (the chips); documented (how they are used) |
| H4 | Sampling | 8-bit linear, with 2:1 companding; 16 kHz for pitch shift and the ×1 delay range, 8 kHz for ×2, 4 kHz for ×4 | documented |
| H5 | Pitch shift | up to 13 semitones up or down. Segments of 15 to 60 ms are read out faster or slower from two memory lines, with a fade from one to the other | documented |
| H6 | Delay | 0–126, 0–252 or 0–504 ms, in 64 steps | documented |
| H7 | Display | an LCD with mode, delay time or shift in cents, and a 5-block input meter | documented |
| H8 | Audio | mono input; DRY and MIX outputs; a send and receive inside the feedback path; a footswitch jack for bypass | documented |
| H9 | Supply | +5 V digital, ±8 V analogue | documented |
| H10 | MIDI | none | documented (none in the manual's controls or specifications) |
| H11 | Bypass | in bypass the MIX output carries the dry signal | documented |
| H12 | Mains | 0.5 A fast-blow fuse; 10 W (120 V version), 13 W (220–240 V) | documented |
| H13 | Trimmers and test points | trimmers TM102, TM104, TM105, TM106, TM108, TM109 (functions unknown); test points TP1, TP2, TP4, TP5, TP6 | measured 24 Dec 2026 (the board print) |

## Chips

All soldered. A reference in brackets is only partly legible. A few parts are under a ribbon cable, so the list may miss some.

| ID | Ref | Marking | Role | Tag |
|---|---|---|---|---|
| C1 | IC127 | NEC `D7502G 107` | CPU, in a 64-pin flat pack set into a cut-out in the board. `107` is probably the mask-ROM code | measured 24 Dec 2026; inferred (what `107` is) |
| C2 | IC126 | NEC `D65010G016` | gate array, 64 staggered pins. `016` is probably the customer's design number | measured 24 Dec 2026; inferred (the number) |
| C3 | IC124, IC125 | Toshiba `TMM2016P` | delay memory, 2K × 8 static RAM each | measured 24 Dec 2026 |
| C4 | IC117, IC118, and a third under the ribbon | `DAC0800` on the board; bodies blurred, best read as `ADDAC08EN` | 8-bit D/A converters. Probably one for each memory line and one inside the A/D | measured 24 Dec 2026; inferred (roles) |
| C5 | IC110 | Hitachi, probably `HD14559BP`; last digit unclear | successive-approximation register, for the A/D | measured 24 Dec 2026; inferred (the part and role) |
| C6 | IC109 | National `LM311N` | comparator, probably the A/D's | measured 24 Dec 2026; inferred (role) |
| C7 | IC115, IC116, and a third under the ribbon | TI `SN74LS374N`; the third from the board print only | 8-bit latches | measured 24 Dec 2026 |
| C8 | IC104 and one more by the input | `NE571N` | companders | measured 24 Dec 2026 |
| C9 | IC129 | Hitachi `HD14046BP` | phase-locked loop / VCO | measured 24 Dec 2026 |
| C10 | not read | National `LM555CN` | timer | measured 24 Dec 2026 |
| C11 | IC103, IC113; IC122, IC123 | Toshiba `TC4066BP`; `TC4016BP` | analogue switches | measured 24 Dec 2026 |
| C12 | IC108, (IC119), and one by IC105 | TI `TL082CP` | dual op-amps | measured 24 Dec 2026 |
| C13 | IC105, IC120, IC121, and two by the input | JRC `4558DD` | dual op-amps | measured 24 Dec 2026 |
| C14 | IC128 and one more by the input | NEC `µPC451C` | quad op-amps | measured 24 Dec 2026 |
| C15 | IC131, IC132 | `7808` and `79..` on the board; bodies not readable | the ±8 V regulators | measured 24 Dec 2026 (the board print); inferred |

The latest date codes read are early 1984.

## Memory map

The CPU's program and data memory are on the chip, and its program has not been read; the map below is the
µPD7502's own, from NEC's data sheet [documented: [NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), pp. 3-59 to 3-62]. The two delay RAMs are most likely driven
by the gate array rather than addressed by the CPU [inferred].

| ID | Space | Range | Contents | Tag |
|---|---|---|---|---|
| A1 | program | `000H` | reset vector: execution starts here | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)) |
| A2 | program | `010H`, `020H`, `030H` | vectors for the timer/event counter, for INT0 or the serial interface, and for INT1 | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)) |
| A3 | program | `0C0H`–`0CFH` | table used by the LHLT instruction | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)) |
| A4 | program | `0D0H`–`0FFH` | table used by the CALT instruction (one-byte calls) | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)) |
| A5 | program | up to `7FFH` | the rest of the 2 KB mask ROM | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)) |
| A6 | data | `00H`–`17H` | LCD segment data, one 4-bit cell per segment line, 24 lines driven on up to four backplanes | documented (the LCD data area at the bottom of data memory; 24 segment lines); inferred (the end address, from the stack area) |
| A7 | data | `18H`–`7FH` | general RAM, also the stack area (the stack pointer at most `80H`) | documented ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), table 6) |

The CPU reads the buttons and footswitch and sets the gate array through its ports: 3-bit and 4-bit input ports, a
4-bit output port and three 4-bit I/O ports [documented: the ports; inferred: what each is wired to].

## Sources

The owner's manual's circuit description and specifications, NEC's data books, and photos of one unit. No service manual was held. Details in
[sources.md](https://wiki.jamtronix.com/hd1000/sources/index.md).
