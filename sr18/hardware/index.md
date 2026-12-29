# SR18: hardware

Alesis' service manual is titled "SR-18 (LD32)", P/N 8-31-0183-A [reported]; it was not used for these pages. The CPU, storage
and memory map below come from the firmware.

## I/O

All rows: documented (SR18 Reference Manual, W1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN LEFT | out | 1/4" TS | mono unbalanced | one plug alone gives mono |
| IO2 | MAIN RIGHT | out | 1/4" TS | mono unbalanced | |
| IO3 | AUX L/R | out | 1/4" TRS | stereo unbalanced | two channels on one jack |
| IO4 | PHONES | out | 1/4" TRS | stereo (unbalanced/balanced not stated) | a pad routed to Aux was not heard there, so Main only [inferred] |
| IO5 | INSTRUMENT | in | 1/4" TS | mono unbalanced | guitar or bass, mixed into the output |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO7 | MIDI OUT / THRU | out, thru | 5-pin DIN | MIDI | MIDITHRU setting merges IN into it |
| IO8 | START/STOP | in | 1/4" TS | footswitch | normally open or closed, sensed at power-up |
| IO9 | COUNT/A/B/FILL | in | 1/4" TS | footswitch | |
| IO10 | DC IN | in | DC barrel (12 V) | power | 500 mA, centre negative (panel symbol); or 6 AA cells |

The reference manual's specification page gives a 12 VAC transformer; its setup steps and the quick-start guide give 12 V DC.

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

Sound is sample playback and effects on one processor. The converters and analogue parts and how they are wired are inferred.

```mermaid
flowchart LR
  ctl(["pads, keys, footswitches, MIDI IN"]):::ext -.-> cpu["CPU and DSP, ADSP-BF531"]:::dig
  nor["parallel flash: firmware and samples, AL9-61-0190"]:::dig --> cpu
  ram["SDRAM, ESMT M12L64164A"]:::dig <--> cpu
  sf["serial flash 25PE80VG: patterns, kits"]:::dig -.-> cpu
  cpu --> d1["DAC, part not identified"]:::conv --> a1["output stages"]:::ana --> main(["Main L, R; Phones"]):::ext
  cpu --> d2["DAC, part not identified"]:::conv --> a2["output stages"]:::ana --> aux(["Aux L/R"]):::ext
  ins(["Instrument In"]):::ext --> pre["input stage"]:::ana --> a1
  cpu -.-> mo(["MIDI OUT / THRU"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

Up to 32 voices of sample playback. The settings come from the firmware and files; the order of the stages is inferred.

```mermaid
flowchart LR
  subgraph CPU["ADSP-BF531, firmware V1.02"]
    direction LR
    seq["sequencer, pads, MIDI"]:::dig -.-> smp
    smp["sample playback: velocity layer, start, tune"]:::dig --> flt["low-pass filter"]:::dig --> amp["envelope, level"]:::dig --> pan["pan, output choice"]:::dig
    pan --> eq["EQ and compressor, per-pad on/off"]:::dig --> sum["output mix"]:::dig
    pan -->|"send"| rev["reverb"]:::dig --> sum
    pan --> sum
  end
  sum --> d["2 DACs"]:::conv
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) adds a SysEx monitor and leaves the sound program as V1.02, so the stock diagrams apply. Samples written to the flash change what is played, not the path.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BL1 | Sound source | 16-bit PCM from flash, mono or stereo, up to 16 key and velocity zones per sound | digital, BF531 | code |
| BL2 | Pitch | tune per pad; only melodic (bass) sounds follow the key played; no pitch envelope | digital, BF531 | code |
| BL3 | Amplitude envelope | one-shot with decay for drums; attack, decay and release for bass | digital, BF531 | code |
| BL4 | Filter | low-pass per pad, plus velocity to filter on some sounds | digital, BF531 | code; documented |
| BL5 | LFO, drive | none | — | documented |
| BL6 | Effects | one reverb type, one EQ/compressor preset | digital, BF531 | code; documented; routing inferred |
| BL7 | Conversion | two stereo DACs; which feeds which outputs is not traced | converter | inferred |
| BL8 | Instrument input | mixed into the output after conversion: no audio ADC is known | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | **Analog Devices Blackfin**: 896 `LINK` and 1,264 `UNLINK` frame instructions, 6,497 load-immediate-half words, long calls in the `E3xx` form. Two 16 KB L1 instruction banks at 0xFFA08000 and 0xFFA10000, exactly an ADSP-BF531's; the part is also reported as a BF531 | code (architecture, L1 layout); reported (part) |
| H2 | Board | "LD32", shared with the Akai XR20; the firmware senses which product it is in | reported (name); code (sensing) |
| H3 | Storage | three areas, below | code |
| H4 | Outputs | Main L/R (two TS jacks), Aux L/R (one TRS jack), phones; an instrument input mixed into the output | documented |
| H5 | MIDI | IN; one OUT (MIDITHRU merges IN into it) | documented |
| H6 | Panel | a 6-row key matrix scanned by a timer interrupt; a VALUE dial; two footswitch inputs (inferred, below). Two lights only, REC and TEMPO; the XR20 has lit pads | code; documented; measured 23 Dec 2026 (lights) |
| H7 | Power | 12 V DC 500 mA, **centre-negative** (the rear-panel symbol and the quick-start guide; the reference manual doesn't say), or 6 × AA | documented; measured 25 Nov 2026 (polarity, from the unit's panel) |

**The three storage areas** [code]:

All rows: code (the storage drivers), unless a row says otherwise.

| ID | Where | Holds | Driver |
|---|---|---|---|
| S1 | Banked parallel flash, banks 1–31 and the directory at 0x80000 | **the samples**, plus factory programs, kits and effect presets: sample descriptors (2 bytes per sample, loop index, rate, channels) and a streaming cache with RAM copies of end and loop regions. Its table header carries the sound ROM's version string, shown on a hidden page at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md)) | `drivers\flash.c`, `tables\cache.c` |
| S2 | Serial (SPI) flash, paged, with a RAM shadow | **the filesystem**: user patterns, songs, setup, user drum kits and bass programs, in 64-byte blocks over the whole part. The driver knows two sizes: 1 MB (16,384 blocks) and 128 KB (2,048 blocks) | `drivers\sflash.c`, `file\sflashcache.c` |
| S3 | The same parallel flash, bank 0 | the boot loader and the firmware image (the update file replaces only the image) | the boot loader |

So a firmware update leaves patterns (another chip) and sounds (other banks) alone [code; measured 25 Dec 2026
(user memory)]. No PCM audio and no instrument names are in the image [code]. The serial flash on the unit read is
1 MB: the filesystem counts 16,384 blocks of 64 bytes [measured 19 Dec 2026]. The driver also knows a 128 KB part.

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | Blackfin (ADSP-BF531 reported) | CPU | UART at 0xFFC00400 (written by one transmit routine, runtime 0x1569C, its init and its TX interrupt); SPI status at 0xFFC00508 (SPI_STAT) | code; reported (part) |
| C2 | SPI NOR flash | the filesystem (S2); read with opcode `03`, the standard SPI NOR read | on SPI | code |
| C3 | parallel flash, banked | boot loader and firmware (bank 0), samples and factory tables (S1) | 0x20000000, 1 MB window; bank register 0x20100000 | code |
| C4 | key matrix | 6 rows: row select written at 0x2030A000, columns read at 0x2030C000; LEDs at 0x20306000. The scan interrupt (runtime 0xFFA0B388) keeps the key state at 0x42EF34 | external bus | code |
| C5 | product sense | PF9, a board strap, read once at start-up (through a routine in L1 instruction memory) and stored as `PF9 == 0` at 0x42EBE4: 0 = Alesis SR18 (PF9 high), else Akai XR20; tested in about 16 places | written at image 0x023BC, read at image 0x03878 | code |
| C6 | footswitch inputs | two port-F inputs (mask 0xC000, read at runtime 0xFFA08CCC) sampled into the key state at boot and on every scan | GPIO | code (inputs); inferred (that they are the footswitch jacks) |
| C7 | ESMT M12L64164A (U19) | SDRAM, 64 Mbit | not placed | reported (Z4, photos of one unit) |
| C8 | ST 25PE80VG (8-pin) | serial flash, 8 Mbit; taken to be C2 | on SPI | reported (Z4, photos of one unit); role inferred |
| C9 | flash labelled AL9-61-0190, LD32 V1.02, 8/20/2014 | holds the firmware release; taken to be C3 | not placed | reported (Z4, photos of one unit); role inferred |
| C10 | 8.000 MHz crystal (X1); MC34074A quad op-amps; 74AHC174, 74VHC27 logic | clock, analogue stages, glue logic | - | reported (Z4, photos of one unit) |

The large chip taken to be the CPU is under a pad in those photos, and no DAC marking can be read in them.

### The panel keys, named

A key code is matrix row × 8 + column + 1; the application and the boot loader's Diagnostics `Switch` test agree on
the codes used here. The names are the loader's own (name table at runtime `0xFFA097C4`); a held key reads low. Where
two are given, the product strap (C5) picks: SR18 / XR20 [code].

All rows: code (the boot loader's name table and the key scan), unless a row says otherwise.

| ID | Row (select), codes | Col 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|
| KR1 | 0 (`0x04`), 1–8 | Preset | PatSng | 1 | 2 | 3 | 4 | 5 | Dec |
| KR2 | 1 (`0x08`), 9–16 | RecSet | DrmSet | 6 | 7 | 8 | 9 | 0 | Inc |
| KR3 | 2 (`0x10`), 17–24 | Effect | Erase | Play | Stop | A | B | Fill | Copy |
| KR4 | 3 (`0x20`), 25–32 | SysSet | Page> | Pad7 | Pad8 | Pad9 | Pad10 | Pad11 | Pad12 |
| KR5 | 4 (`0x40`), 33–40 | StpEdt | <Page | Pad1 | Pad2 | Pad3 | Pad4 | Pad5 | Pad6 |
| KR6 | 5 (`0x80`), 41–48 | Rec | TapTem | Drum | Perc / 1Shot | Bass / Synth | PatPly | Roll / NotRep | Mute |
| KR7 | footswitches (port F, PF14/15), 49–50 | Start | Count | | | | | | |

## Memory map

The update file loads 327,632 bytes at 0x00020000–0x0006FFD0, but that is the loader's staging area. **The image is
a Blackfin BF53x boot stream**: 260 blocks, each a 10-byte header (u32 runtime address, u32 byte count, u16 flag:
`0x0001` zero-fill with no data following, `0x0010` ignore, `0x8000` final) followed by its data. The blocks tile the
image exactly and only the last is flagged final, so every runtime address is given by the file itself [code]. The
boot loader that reads these headers is below 0x20000 and not in the file.

All rows: code (the image's block headers), unless a row says otherwise.

| ID | Blocks | Runtime | In the image | What |
|---|---|---|---|---|
| A0 | 1, ignore | (0xFF800060, 4 bytes) | 0x0000A | not loaded |
| A1 | 1 | 0x00004–0x10001 | from 0x00018 (runtime + 0x14) | SDRAM code, first block |
| A2 | 1 | 0x10002–0x1E9B5 | from 0x10020 (runtime + 0x1E) | SDRAM code, second block |
| A3 | 188 | 0x400000–0x42F893 | headers 0x1E9D4–0x4777E | SDRAM data and `.bss`: small blocks alternating data and zero-fill; tables 0x40517C–0x420710; most strings (the asserts) 0x425270–0x42E6E2; `.bss` 0x42EB18–0x42F894 |
| A4 | 67 | 0xFF804000–0xFF807FB3 | headers 0x47788–0x48054 | L1 data SRAM bank A: initialised data — the `Property` structs, the message-bus handler slots, zeroed templates |
| A5 | 1 | 0xFFA08000–0xFFA0BFB3 | from 0x4805E | L1 instruction SRAM bank A |
| A6 | 1, final | 0xFFA10000–0xFFA13FB3 | from 0x4C01C | L1 instruction SRAM bank B |

Laid out this way, 3,355 of 3,767 direct call targets and 588 of 704 absolute ones land on a `LINK` (the misses are
frameless leaf routines such as `memcpy` and the divide helpers), and all 63 property handlers are function entries
[code].

**Places in RAM** (runtime) [code]:

All rows: code (runtime addresses), unless a row says otherwise.

| ID | Address | What |
|---|---|---|
| R1 | 0x42EE90 | the `Setup` struct, the saved setup's source ([file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md)) |
| R2 | 0x42F1C0 | the 256-byte MIDI receive ring, filled by the UART interrupt |
| R3 | 0x401008 | the status → message-type tables of the MIDI parser |
| R4 | 0x401070 | the parser's 32-state × 16-type transition table |
| R5 | 0x42540C | the 33-entry switch on the parser state |
| R6 | 0x42EBFC | the bank (CC 0/32) per channel |
| R7 | 0xFF804174 | the message bus: 20 handler slots, each a bit mask, a handler and a name; broadcast at 0xFFA09764, register at 0xFFA09834 |
| R8 | 0x42EF34 | the key state, written only by the scan interrupt |
| R9 | 0x42EED4, 0x42EED6, 0x42EED7 | the CLOCK IN, MIDITHRU and PROG CHANGE flags the receive path tests |
| R10 | 0x42EB2C | the flag that would open the hidden effect-edit pages (never written) |

**SDRAM: 2 MB in each 4 MB bank, mirrored** [code; measured 21 Dec 2026: `0x62EB30` read the same screen text as `0x42EB30`, `0x200200` the app's code at `0x000200`, and `0x300000` the same as `0x100000`]. The boot loader's memory test checks
only `0x000000`-`0x1FFFFF`, `0x400000`-`0x5FFFFF`, `0x800000`-`0x9FFFFF` and `0xC00000`-`0xDFFFFF`, and every
buffer and heap in the app stops at its bank's base + 2 MB, so the upper half of each bank repeats the lower:
`0x200000` reads and writes `0x000000`, `0x300000` is `0x100000`, `0x62EB30` is `0x42EB30` [inferred mechanism:
the controller is set for 16 MB with 8-bit columns, `EBIU_SDBCTL = 0x0001`, which takes row address bits up to A21,
and a 64 Mbit part has one row line fewer]. The low 2 MB holds the app's code, then the sequencer's event pool
(`0x1E9B8`-`0x1F35B8`, 1,920,000 bytes); only `0x1F35B8`-`0x1FFFFF` (about 48 KB) is used by nothing [code].

What the 320 KB image holds, by content [code]:

All rows: code (the 320 KB image), unless a row says otherwise.

| ID | Image offset | Size | Contents |
|---|---|---|---|
| M1 | 0x00014–0x21000 | ~132 KB | application code (SDRAM) |
| M2 | ~0x22000–0x3E000 | ~110 KB | DSP lookup tables (smooth curves), some strings interleaved |
| M3 | 0x3E000–0x46000 | ~32 KB | strings, mostly asserts; `V1.02` at 0x42AF4 |
| M4 | 0x46000–0x4805E | ~8 KB | the C library's strings, then the L1 data blocks (A4) |
| M5 | 0x4805E–0x4FFD0 | ~32 KB | code that runs in L1 instruction SRAM (A5, A6) |

**Interrupts** [code]: the UART receive interrupt fills R2 and the main loop drains it one byte per pass (runtime
0x4354), taking real-time bytes out before the parser; a timer interrupt scans the key matrix (C4); the UART
transmit interrupt drains what 0x1569C queues.

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | Firmware V1.02, its boot-stream headers, disassembled and decompiled | everything tagged code |
| Z2 | Alesis, SR18 Reference Manual | outputs, MIDI, power, the note capacity |
| Z3 | Reports of the service manual's title and parts list | board name, CPU part |
| Z4 | DerMichel, [SR18 teardown thread on alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9286.0), January 2024: photos of the boards of a 2014 unit | chip markings |

Details in [sources.md](https://wiki.jamtronix.com/sr18/sources/index.md).
