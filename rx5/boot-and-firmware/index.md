# Yamaha RX5: boot and firmware

## Firmware images

The program is on two EPROMs, labelled 512AV100 (IC21, ROM #1) and 512BV100 (IC77, ROM #2). Both are mapped at
`0x8000`–`0xFFFF`, one at a time: the ROMS line picks ROM #1 when it is 1 or at reset and ROM #2 when it is 0, and
that line is pin P6 of the YM3802 MIDI chip, pulled up by a resistor (documented:
[circuit diagram](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf)).
An owner's dump of both chips, shared in a community archive of EPROM images with the files marked XB722 (IC21) and
XB723 (IC77), was read off line ([R1, R2](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)). Nothing was tried on a unit.

| ID | Version | Date | Source | Tag |
|---|---|---|---|---|
| V1 | V1.12 | 20 Dec 1986, from the string shown on the hidden test-entry prompt (IC77 `0xF094`) | the build read ([R2](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)) | code |
| V2 | — | the MIDI chart in the owner's manual is version 1.0, dated 1986 | [owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf) | documented |

### The two programs

| ID | Image | Holds | Tag |
|---|---|---|---|
| W1 | IC21 (ROM #1) | the boot ROM; the sequencer and user interface (pattern, song, chain, utility and MIDI modes and their screens), the main-loop SysEx parser, and bulk dump receive and transmit | code |
| W2 | IC77 (ROM #2) | the voice and sound side (voice names and data), the MIDI receive and transmit interrupt handlers, the timers, the power-on checks, the hidden service tests and the factory test | code |
| W3 | Both | complete 6809 programs, each with its own vector table, interrupt handlers and task table; they share no routine (a byte compare finds no identical run of 16 bytes or more) | code |

### How the two ROMs call each other

Each image has the same short gate at the same addresses, so the instruction after the bank switch is fetched from
the other ROM (code).

| ID | Gate | What it does | Tag |
|---|---|---|---|
| G1 | `0x8001` in both | masks interrupts, selects the YM3802's register group 9 and sets or clears bit 6 of its output register (RAM copy at `0x33C4`), which is pin P6, the ROMS line; IC21's copy clears it (ROM #2), IC77's sets it (ROM #1) | code; the pin documented |
| G2 | IC21 → IC77 call | IC21 puts a task number in B and calls `0x8001`; execution continues at `0x8011` in IC77, which unmasks interrupts and jumps through IC77's task table at `0x802C` | code |
| G3 | IC77 → IC21 return | each IC77 task ends by branching to `0x8001`, which switches back to IC21, whose copy ends with `RTS` to the original caller | code |
| G4 | IC77 → IC21 call | IC77 calls `0x8019` (13 call sites); IC21 continues at `0x8029` and jumps through its own task table at `0x8033`; IC21's return gate is at `0x801B` | code |

## Interesting strings

From V1.12, both EPROMs ([R1, R2](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)); curated, not every string. Addresses are the CPU's,
with each image at `0x8000` ([J3](#J3)), prefixed by the chip they are in. Screen texts fill the LCD's 16-character
lines, so most are 16 or 32 characters; voice names are 6 characters, each in a 32-byte voice record.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| X1 | IC77 0xF094 | version, date, test mode | V1.12  20.Dec.86 test entry Y/N? | the version and build date, on the service-test prompt ([V1](#V1), [K4](#K4)) |
| X2 | IC21 0xEF36 | status | \*DIGITAL RHYTHM\*\*PROGRAMMER RX5\* | the product's name as a two-line screen, very probably the start screen (inferred) |
| X3 | IC77 0xAA51 | test mode | DM Sheet Test   Program   V1.0 | the factory test's banner ([K3](#K3), [midi-undocumented U3](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md#U3)) |
| X4 | IC77 0xE920 | test mode | Test 1 ROM & RAM, Test 4 LED, Test 5 Switch, Test 6 A/D … Test13 Click, Test end !! | the service tests' names ([S1](#S1)) |
| X5 | IC77 0xEA40 | test mode | Test 2 Battery, ERROR, .  volt, ERROR  IC#   , | the battery test and a test's fault report naming a chip |
| X6 | IC77 0xF0B5 | test mode | Input test #01 | a screen beside the test-entry prompt; what it checks not traced (inferred: an input test) |
| X7 | IC77 0xF0D6 | menu | Load DEMO data ?, Load Demo data     Yes or No  ? | the demo-load prompt ([K5](#K5)) |
| X8 | IC77 0x8193 | errors | Please change   your  Battery!!, ! No Battery !!! Please change. | the two battery levels at boot ([B4](#B4)) |
| X9 | IC21 0x86A5 | status | Different Crt!!Init Crt Voice ?, Wave cartridge check sum error! | a changed or faulty wave cartridge at boot ([B7](#B7)) |
| X10 | IC77 0x84FA | voices | BD 1, BD 2, SD 1, SD 2, Rim 1, Rim 2, Tom 1, E.Tom1 … HHclos, HHopen, Cup, Edge, Crash, China, Claps, Tambrn, Cowbel, Shaker | the 24 internal voices |
| X11 | IC77 0xDAC3 | voices | SD 3, BD 3, CgaHMT, CgaHOP … Cuica, Timpn, GlsCsh, Gun, FMprc1, EbassH, DXorch, DXmrmb, DXclav, Hey, Wao, Ooo | 28 more voice names, very probably the standard wave cartridge's (inferred) |
| X12 | IC21 0xFB69 | errors | MIDI BUFFER FULL, MIDI DATA ERROR!, Bulk Received !, checksum error!, wrong signature! (0xF2BE) | MIDI and bulk-receive messages |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset IC (PST518B-2) resets the CPU; the ROMS line is high, so IC21 (ROM #1) is mapped | documented |
| B2 | IC21's reset at `0x8072`: stack at `0x37FF`, both LED latches (`0xD8`, `0xDC`) written with `0xFF`, set-up, then IC77 task 4 through the gate | code |
| B3 | IC77 task 4 (`0x80FE`): some set-up, then checks `0x00E0`–`0x00E3` for the factory-test values (K3), reads the switch port for the service-test combination (K4), scans the keys for the all-initialise and demo-load combinations (K2, K5), then reads the battery level | code; that the level comes through the slider ADC inferred |
| B4 | battery: below one threshold the LCD asks for a new battery and the unit carries on; below a lower one it reports no battery and stops there | code |
| B5 | no checksum of the program ROMs runs at boot; ROM and wave ROM checksums are service tests only (Test 1, Test 11) | code |
| B6 | a brief pulse appears at the outputs at switch-on | documented |
| B7 | if a different Waveform Data Cartridge from last time is in the slot, the unit offers to take its voices into the voice edit memory (+1/YES twice) or keep the old ones (-1/NO); a faulty cartridge gives "checksum error!" | documented |
| B8 | otherwise the unit starts in Pattern mode | documented |
| B9 | without a cartridge, keys assigned to cartridge voices are silent | documented |

IC77's own reset, NMI and SWI vectors point to `0x8083`, a stub that hands over to IC21 through the gate; IC21's NMI
and SWI vectors point to its reset (code).

### Power-on keys

| ID | Keys held at power-on | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ACCENT 1** | reloads the preset patterns 00–54 and preset songs 00–02 from ROM into their locations | those patterns and songs | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)) |
| K2 | **-1/NO + +1/YES + START** | initialises everything; the LCD reports it | everything | reported ([Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html)); the code has a three-key check that shows an all-initialise message (code), which matches it (inferred) |
| K3 | none: `0x5A35` at `0x00E0` and `0xCAA5` at `0x00E2` | the **DM Sheet factory test**, driven over MIDI ([U3](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md#U3)) | not traced | code |
| K4 | a combination read straight from the switch port `0xCC` (which keys is not traced) | the version and a **test entry** yes/no prompt; yes leads to the numbered service tests ([S1](#S1)) | Test 1 and Test 8 are RAM tests and may overwrite memory (inferred) | code |
| K5 | one key of the scan (which is not traced) | a "Load Demo data" prompt, then "Are you sure"; perhaps K1's reload (inferred) | the demo locations (inferred) | code |

`0x00E0`–`0x00E3` lie in the I/O page, in the range the circuit diagram lists as unused (documented), and no
instruction in either ROM writes those values (code), so K3's values come from hardware attached for the factory test,
not from battery RAM (inferred).

### Service tests

Reached through K4. The menu numbers the tests and runs one at a time (code).

| ID | Test | Tag |
|---|---|---|
| S1 | Test 1 ROM and RAM; 2 battery; 4 LED; 5 switch; 6 A/D (tempo slider); 7 cassette; 8 RAM cartridge; 9 MIDI; 10 external clock; 11 wave ROM; 12 cartridge slot; 13 click; 14 wave (a sine) | code (names from the strings; there is no Test 3 string) |
| S2 | the tests are not in the owner's manual, and the circuit diagram, the only service document found, does not describe them | documented (by absence) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | there is no loader; the program changes only by replacing the EPROMs | inferred (no update route in the manual, none in the code read) |
| U2 | sounds change with the wave cartridge, which can be a programmable one ([gligli/rx5usb](https://github.com/gligli/rx5usb)) | reported |
| U3 | a replacement program must cover both EPROMs, or keep the gates at `0x8001`–`0x802F` and the task tables where the other ROM expects them | inferred (from G1–G4) |

## Ghidra quick start

For your own session on your own copies of V1.12 ([R1, R2](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)). There are two
programs, one per EPROM, each with its labels file: [ghidra-labels-ic21.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rx5/ghidra-labels-ic21.csv) (the boot, the
gates and the SysEx parser) and [ghidra-labels-ic77.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rx5/ghidra-labels-ic77.csv) (the interrupts, the power-on checks
and the tests), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Both name the
I/O page and the work RAM. Our read used radare2; both ways are given.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Images | IC21 ([R1](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)) and IC77 ([R2](https://wiki.jamtronix.com/rx5/sources/index.md#firmware-builds-read)), 32,768 bytes each, raw EPROM reads, no container | code |
| J2 | Language | Ghidra's built-in `6809:BE:16:default` (in the MC6800 module), raw binary loader. radare2: `r2 -a m680x -b 16 -e asm.cpu=6809 -m 0x8000 IMAGE` | code |
| J3 | Memory blocks | each image: file `0x0000`–`0x7FFF` at `0x8000`, one Ghidra program per ROM (they overlap). Add uninitialised blocks for the I/O page `0x0000`–`0x00FF`, the data cartridge window `0x1000`–`0x1FFF` and RAM `0x2000`–`0x7FFF` ([memory map](https://wiki.jamtronix.com/rx5/hardware/index.md#memory-map)). No code changes the direct page register, so DP is `0x00` throughout | code |
| J4 | Entry points | IC21: reset `0x8072`, IRQ `0xFAB4`, FIRQ `0xFEA0`. IC77: IRQ `0xF45C`, FIRQ `0xF7E7`, the hand-over stub `0x8083` on its other vectors. Both: the gates `0x8001` and `0x8019`/`0x801B`, and the task tables (IC77 `0x802C`, IC21 `0x8033`) | code |
| J5 | Where to start | IC21: the SysEx receive state machine `0xEA6A`, the bulk header handler `0xEB6D`, the signature `0xD273`, Transmit Bulk `0xD233`. IC77: the IRQ dispatch `0xF45C`, MIDI receive `0xF542`, the power-on task `0x80FE`, the key scan `0x808B`, the factory test `0xA48E` and its table `0xA507` | code |
| J6 | Traps | a call to `0x8001` or `0x8019` continues in the other ROM, so a disassembler follows it into the wrong bytes: name both gates first. The YM3802's registers 4–7 change meaning with the group written to register 1, so read each access with the group in force. Strings sit inside code, and linear sweeps desync on them | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Program versions in the field other than V1.12 |
| Q2 | Which keys K4 and K5 are: the code reads the matrix by row and bit, but the key wiring was not traced to the panel |
| Q3 | What hardware supplies K3's values at `0x00E0`–`0x00E3` on the factory's test rig |
| Q4 | What K2 leaves behind, and whether ACCENT 1 restores the internal voices' edits |
