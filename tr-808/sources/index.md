# Roland TR-808: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-808 Owner's Manual (**OM**) | 42-page scan; page numbers in this folder are PDF pages | [Roland's manual archive](https://static.roland.com/assets/media/pdf/TR-808_OM.pdf) | controls and memory protection (p.5–6), outputs, pedals and sync (p.8–9), the first-beat rule (p.11), fills, auto fill and variation (p.13–14), writing, step counts, pre-scale and parts (p.15–20), the rhythm track (p.21–22), specifications (p.24) |
| D2 | TR-808 Service Notes (**SN**) | first edition 15 Jun 1981; this scan carries the 1983 and 1986 reprint marks; 16 pages, printed page = PDF page | [synthfool](http://www.synthfool.com/docs/Roland/TR_Series/TR808/TR808_service_manual.pdf) | specifications (p.1); CPU pins, interrupt and scan (p.3); RAM map, Fig. 4, and the trigger (p.4); tempo, sync and power-on (p.5); voices (p.5–7); the main-board schematic: ports, encoder diode matrices, DIN wiring (p.8); RAM backup (p.13); adjustments and voice table (p.14); production changes (p.15); parts (p.16) |
| D3 | TR-808 schematic sheets | six scanned sheets | [synthfool TR808 folder](http://www.synthfool.com/docs/Roland/TR_Series/TR808/) | cross-checking the main-board drawing |
| D4 | NEC Microcomputer data book | 1982; the uPD650 on printed pp.161–162 | [a copy on notebook.zoeblade.com](https://notebook.zoeblade.com/Downloads/Documentation/NEC/Microcomputer_data_book_1982.pdf) | the CPU: ROM and RAM size, pins, the TEST pin, instruction timing |
| D5 | Kenton TR-808 MIDI retrofit instructions | June 2025 | [Kenton](https://kentonuk.com/wp-content/uploads/2025/06/TR882000-20250619.pdf) | the retrofit's behaviour (comparison only) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-808 program, NEC uPD650C-**085** mask ROM | 2,048 | `3d8814f6cf9fb93c2196590d5dee84a2466454a46dd7c5b24a0e36c3469a3860` | a community dump: MAME's ROM set lists it as `d650c-085.ic4` (CRC32 `06f0c405`, SHA-1 `eddac7af6396c3f220914d9cad2c9e398872b034`), in [MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) since 0.238. The copy read here matches MAME's CRC32 and SHA-1 |
| B2 | TR-606 program, NEC uPD650C-128 mask ROM (comparison only) | 2,048 | `4c1041440e19d7dbf60bd42cbb93a66e6c75da5ca2c6b392ae59f6abfe7d29d0` | a community dump: MAME's ROM set lists it as `d650c-128.ic4` in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`); the copy read here matches |

Roland never issued either program as a file. No firmware image, decoded image or dump is included in this
repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small uCOM-43 disassembler written for this read, ported from [MAME's uCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the listing, cross-references and port uses. Checked against MAME's own disassembler, compiled from source, on all 65,536 opcode / next-byte pairs: they agree |
| T2 | a uCOM-43 instruction emulator written for this read, with [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) instruction semantics and cycle counts, the interrupt and the timer | running the stock program |
| T3 | a software model of the 808 main board around T2: panel matrix and encoders, the four status lines, the tempo clock, the four RAM chips, the MODE switch's write cut, a log of the trigger line | every result tagged "inferred (emulator run)" |
| T4 | a second, independent linear decoder built from [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) opcode table (not from T1) | re-deriving the findings |
| T5 | Ghidra | **not usable**: Ghidra has no uCOM-43 processor module, and no SLEIGH module for the uCOM-4 family was found |

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [MAME `roland_tr808.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) | a skeleton driver: the ROM name and hashes, the CPU clock, the interrupt period. The 606 driver beside it lists the TR-606 image |
| R2 | [MAME uCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the uCOM-4 family CPU core and disassembler; T1, T2 and T4 are built from it |
| R3 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) (read at commit `60ea50c5`) | replacement firmware on an AT90USB1286 board in the uPD650C socket, with a uCOM-43 emulator of the stock program used to measure stock behaviour: the socket pin map, encoder codes, scan driver, emulator notes. Our reading differs on three points, each stated where it arises: which status bit is FILL IN ([midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md) X1), whether a scan slot zeroes a full key cell ([midi-undocumented.md](https://wiki.jamtronix.com/tr-808/midi-undocumented/index.md) P3), and a three-sample debounce (P2) |
| R4 | [Tubbutec: TR-808 timing, groove and jitter](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/) | a measured clock-to-trigger latency and jitter on real 808s ([midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md) X7) |
| R5 | [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/) | a replacement CPU with MIDI |
| R6 | [Kenton TR-808 MIDI retrofit](https://kentonuk.com/product/roland-tr-808-midi-retrofit-kit/) | a MIDI retrofit board that drives the DIN sync lines |
| R7 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that emulates the original program |
| R8 | [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) | a uCOM-43 disassembler, a uPD553 ROM dumper through the TEST pin (and the finding that TEST mode outputs ROM bytes and runs no code), and NEC's uCOM-43 users' manual |
| R9 | [notebook.zoeblade.com, uPD650](https://notebook.zoeblade.com/UPD650.html) and [TR-808](https://notebook.zoeblade.com/TR-808.html) pages | the uPD650 mask codes of the TR-606, TR-808 and TB-303; technical notes and links |
| R10 | [MikeDX/uCOM43-dev](https://github.com/MikeDX/uCOM43-dev) | a uCOM-43 disassembler, assembler and decompiler (not used for the findings) |
| R11 | [pcornier/ucom43](https://github.com/pcornier/ucom43) | a Verilog uCOM-43 core (not used for the findings) |
| R12 | [Lemus ro-drums-808](https://github.com/lemus-dev/lemus/tree/main/machines/tr808) ([firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/tr808/docs/firmware.md)) | an emulator plug-in that runs the original uPD650C-085 program on an emulated uCOM-43 (a port of MAME's core) with the four pattern RAMs, switch matrix, LEDs and DIN sync, and the voicing board from a netlist; its notes give a port map and the RAM format; the owner supplies the ROM |
| R13 | [notebook.zoeblade.com: RE-808](https://notebook.zoeblade.com/RE-808.html) ([CDM](https://cdm.link/dinsync-info-re-808-is-a-11-replica-so-authentic-itll-run-the-original-os/)) | DinSync's 2021 kit replica of the TR-808, reported to run the original 808 program on the Pixie [sunflowr/recpu](https://github.com/sunflowr/recpu) |
