# Korg DDD-1: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM, 27C256 (32 KB), IC5 | main board, `0000`–`7FFF` | none named; the image read has no version string (code) | documented ([Korg, DDD-1 service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| V2 | Internal voice ROM, two 1 Mbit mask ROMs (IC16, IC18) | main board, on the gate array's sound bus | one | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |

No version list, date or update from Korg was found, and no image is linked here.

### What has been read

Two images, read in Ghidra and by byte search (hashes in [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)). Both are third-party dumps.

| ID | Build | Size | What was done | Tag |
|---|---|---|---|---|
| R1 | DDD-1 program | 32,768 bytes; the top 16 bytes are `FF` | disassembled from the reset and interrupt vectors; the DATA TRANSFER code (`10DC`–`1700`) disassembled by hand | code |
| R2 | DDD-5 program | 65,536 bytes | searched and compared with R1: reset jumps to `2449`, the Korg SysEx templates sit at `155A` with model byte `16`, there is no sampling code or text, and its start-up has three banners (PROGRAMMABLE, PRESET, TEST MODE); not disassembled | code |

## Interesting strings

From the DDD-1 program EPROM ([R1](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)); curated, not every string; W10 is from the DDD-5 image ([R2](https://wiki.jamtronix.com/ddd-1/sources/index.md#R2)). Addresses are the image's own (it
runs at `0000`, [J3](#J3)), written as the folder writes them, four hex digits. The display has two lines of 16
characters and most screens are stored both lines back to back, padded with spaces; a / here marks the line break.
The instrument names are 8-character fields in 16-byte records.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 31A8 | status | KORG  DDD-1 / SYSTEM SET UP!! | the start-up banner the start-up loads into the display buffer ([B3](#B3)); MEMORY PROTECT!! sits just before it, at `3198` |
| W2 | 7685 | status | KORG  DDD-1 / SYSTEM RESET!! | the system reset screen ([K1](#K1)); it lies in the default data that the reset path copies to `85FD`, so it lands in the display buffer at `86C2`, just after the `1234` signature word at `86C0` ([B3](#B3)) |
| W3 | 15A2 | menu | DATA TRANSFER / Select Medium, *TAPE*, TAPE SAVE, TAPE VERIFY, TAPE LOAD, *RAM*, RAM CARD SAVE … *MIDI*, MIDI SAVE, MIDI LOAD | the DATA TRANSFER screens ([J5](#J5)) |
| W4 | 35F0, 6F0C | menu | ROM CARD CHECK / Ready?; CARD1; Check Now … CARD4; Check Now, No Card, Error., OK! | the card test of DATA TRANSFER f-8 ([menu-map S39](https://wiki.jamtronix.com/ddd-1/menu-map/index.md#S39)) |
| W5 | 31C8 | menu | PTN SELECT, PTN PLAY, REAL RECORD, STEP RECORD, TIME SIGNATURE, NUMBER OF BARS, RESOLUTION, ROLL, FLAM, TEMPO | the pattern pages; the screens carry run-time fields as letters (`I:nPpp-bb`) |
| W6 | 33F7 | parameters | TOUCH SENSE, TOTAL TUNE, TOTAL DECAY, OUTPUT LEVEL, OUTPUT ASSIGN, INST ASSIGN, METRONOME, TRIGGER ASSIGN, MIDI RECEIVE, MIDI TRANSMIT, AVAILABLE MEMORY | the system and MIDI settings |
| W7 | 633E | menu | SAMPLING SET / BLOCKn ;(x)T=ttt Ready; SAMPLE1, SAMPLE2 (`72BF`) | the DSB-1 sampling page ([menu-map S35](https://wiki.jamtronix.com/ddd-1/menu-map/index.md#S35)) and the sampled instruments |
| W8 | 3198, 1CBE, 2C97, 48DC, 488D | errors | MEMORY PROTECT!!, MEMORY FULL !!, BAR MEMORY FULL!, MEMORY SHORTAGE!, Parameter Error! | memory and edit errors |
| W9 | 73B2 | voices | CLICK, TOM 1, TOM 2, TOM 3, RIDE, CRASH, CLAPS, TAMBRNE, BASS 1, BASS 2, SNARE 1 … OP HH 2, COWBELL, CABASA | the internal instrument names |
| W10 | 254E (DDD-5 image) | test mode | KORG DDD-5 / PROGRAMMABLE, KORG DDD-5 / PRESET, KORG DDD-5 / TEST MODE | the DDD-5's three start-up banners ([R2](#R2), [K2](#K2)); what its test mode does is not traced |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit starts in PATTERN PLAY/RECORD with the function set to f-1 | inferred from the mode keys' documented behaviour |
| B2 | ROM cards should not be put in or taken out with the power on | documented |
| B3 | Reset at `0000`: interrupts off, jump to `17A3`, stack at `C000`. The start-up sets the CPU's ports, serial port and timers (`002B`), sets up the LCD on ports A and B, and loads the display buffer at `86C2` with the start-up banner from `31A8`. At `17FB` it reads the word at `86C0`: if it is `1234` and the reset keys (K1) are not held, memory is kept; otherwise it copies the default data from ROM (`7F00` to `8000`, `BA` bytes; `75C0` to `85FD`, `1BE` bytes). The main loop at `17A9` then runs the MIDI parser (`1E2A`) and the MIDI output and clock (`19B1`) on every pass | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **+1/YES + −1/NO** held at power-on | SYSTEM RESET: "KORG DDD-1 / SYSTEM RESET !!" shows, every parameter goes to its default | yes: all patterns, songs and instrument settings | documented ([owner's manual](https://www.korg.com/us/support/download/manual/1/345/3700/)); reported ([Polynominal](https://www.polynominal.com/Korg-DDD-1)). Code: at `1805` the start-up tests two bits (`28`) of the key state read at power-on and, with both set, takes the reload path of B3; which panel keys the two bits are is not read from the code |
| K2 | (DDD-5) a key state of `11` at power-on | the start-up shows its TEST MODE banner; what follows is not traced. A key state of `30` calls another routine (`3472`, not traced) | not known | code (DDD-5 image, `24DA`–`2502`); which panel keys give `11` is not read |

No test mode is documented (the service manual describes none) or reported, and the DDD-1 program has none: its start-up
branches only for the reset keys (code). DATA TRANSFER f-8, ROM CARD CHECK, tests the cards in the slots (documented).
The main loop also runs the sampling code when a board flag, set at start-up from an analogue input, says the DSB-1 is
fitted (code; that the flag is the board sense inferred).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the program EPROM; there is no loader | inferred; no loader found in the code |
| U2 | Save memory to a RAM card, tape or SysEx first; the internal memory is battery backed, so a chip change alone should keep it | inferred |
| U3 | No boot-time ROM checksum: the start-up checks only the battery RAM's signature (B3), so a changed image is not refused at power-on | code |

## Ghidra quick start

All rows: code (our reading of the DDD-1 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | the DDD-1 program EPROM, 32,768 bytes ([sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)); load the whole file as a raw binary at `0000` |
| J2 | Language | `upd78:LE:16:default`, from the UPD78XX module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare): stock Ghidra has no µPD78xx language. Take the module's zip for your Ghidra version from the [v1.1.0 release](https://github.com/aleph-void/Ghidra-Rare/releases/tag/v1.1.0) (for Ghidra 12.2, `ghidra_12.2_PUBLIC_20261105_UPD78XX.zip`; the release has a SHA256SUMS file) and unzip it into your user Extensions folder. If the language is then refused, recompile its `.sla` for your build with Ghidra's own compiler: `support/sleigh <Extensions>/UPD78XX/data/languages/upd78.slaspec` |
| J3 | Memory blocks | ROM `0000`–`7FFF` from the file; RAM `8000`–`BFFF` (battery backed); the RAM card window `C000`–`DFFF`; the gate array `E000`–`E7FF`, the sampling board's chip `E800`–`E803` and the key port `F000` as volatile blocks ([memory map](https://wiki.jamtronix.com/ddd-1/hardware/index.md#memory-map)). The program runs with the V register at `80` almost everywhere, so a working-register operand `(V+nn)` is the byte at `80nn`: set V to `80` over the program, or read the operands that way |
| J4 | Entry points | reset `0000` (`DI`, `JMP 17A3`); the interrupt slots are `JMP`s: `0008` timers → `01C7`; `0010` INT1/INT2 → `015A`; `0018` INTE0/INTE1 → `01AC`; `0020` INTEIN/INTAD → `06CE` (A/D); `0028` serial → `0783` (MIDI) |
| J5 | Where to start | the main loop at `17A9`; the serial interrupt `0783`; the MIDI parser `1E2A` with its channel-message table at `1F78` and system-message table at `1F9C`; the DATA TRANSFER MIDI page at `1102`, its SysEx handler `1410`/`1414` and the device-ID reply `1299`; SAVE `118C`, LOAD `12C8`, the packing routines `644C` and `6454`; the SysEx templates at `1590`; the battery check `17FB`; the display writer `10B3`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ddd-1/ghidra-labels.csv) |
| J6 | Traps | auto-analysis leaves the DATA TRANSFER code (`10DC`–`1700`) as data: disassemble it by hand from `1102`; the µPD78C10's compare-and-skip instructions (`NEI`, `EQI`, `OFFIW`, and `DCR` on a borrow) skip the next instruction, so branches read inverted at first sight; the `(V+nn)` operands (J3); the DDD-5 image puts the same kinds of code at other addresses, so these labels don't fit it |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Korg issued more than one program version |
| Q2 | Which panel keys the two key-state bits at `1805` are (documented as +1/YES and −1/NO), and which keys give the DDD-5's key state `11` |
| Q3 | What the DDD-5's TEST MODE does once entered |
