# Ensoniq ASR-10 and EPS-16 Plus: boot and firmware

## Firmware images

Two parts: a boot ROM in EPROMs, which Ensoniq calls the O.S. EPROMs and owners the ROM BIOS, and the operating system, loaded from disk at every start (documented: service manual).

| ID | Part | Versions | Tag |
|---|---|---|---|
| V1 | ASR-10 boot ROM | 1.00 (early keyboards), 1.50B (keyboards with SCSI, and every rack), 3.50 (ASR-88 only) | documented (service manual) |
| V2 | ASR OS on disk | 1.25 (8 Feb 1993, for ROM 1.00 only), 1.50 (28 Jan 1993), 1.60 (25 Feb 1993), 1.61 (16 Apr 1993), 2.01, 2.07, 2.51, 3.00, 3.52, 3.53 (the last) | documented (service manual, dates and notes to 3.00); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |
| V3 | What changed | 2.01 adds audio tracks in RAM and on disk (and a larger OS); 3.00 adds Akai and Roland disk translation; 3.52 fixes a phaser-and-reverb fault brought in with 3.00 | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)); documented (service manual, for 2.00 and 3.00) |
| V4 | Sizes on disk | 173–174 blocks for 1.x, 222 for 2.x, 382 for 3.x | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |
| V5 | EPS-16 Plus OS | 1.00, 1.10, 1.17 and 1.19 (unreleased betas with a load-file sequencer event), 1.30 (the last); boot ROM 1.00F in MAME's set | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html), [MAME esq5505.cpp](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| V6 | Keyboard scanner | keyboard software 2.40, then 2.41 from 16 March 1993 (fixes missed buttons and garbled display) | documented (service manual) |

Read here: the boot ROM 1.50B and OS 3.53 ([R1 to R3](https://wiki.jamtronix.com/asr-10/sources/index.md#firmware-builds-read)). No image is linked: Ensoniq's OS disks were sent to owners, not published by Ensoniq for download.

| ID | Part | What the code shows | Tag |
|---|---|---|---|
| V7 | Boot ROM 1.50B | a resident kernel, not only a loader: reset and 68302 set-up, a start-up test, the disk and SCSI drivers, the MIDI port's interrupt, a task scheduler, the service test pages and a serial monitor (B7 to B11) | code |
| V8 | OS 3.53 | a RAM overlay linked into that kernel through a table of handler pointers and the scheduler; it has no reset vectors and no MIDI interrupt of its own, and reaches MIDI and the I/O through calls into the ROM | code |

## Interesting strings

From the boot ROM 1.50B, the two EPROMs joined ([R1](https://wiki.jamtronix.com/asr-10/sources/index.md#R1)); curated, not every string. Addresses are the
CPU's, with the ROM at `0xFFF80000` ([J3](#J3)). Much of the display text is stored as single words and fragments,
zero-terminated, from which the screens are very probably built (inferred); the start-up messages are 22-character
fields padded with spaces, the ESP test names 12-character fields and the envelope names 13-character fields, both
with no terminator.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xFFFB8FBC | loader | ENSONIQ ASR-10, LOADING SYSTEM, O. S. NOT ON DISK | the start-up screen and the OS load from disk ([B1](#B1), [B3](#B3)); PLEASE INSERT DISK is just before, at `0xFFFB8F76` |
| W2 | 0xFFFB907C | loader | SCSI INSTALLED, SEARCHING FOR SCSI DEV | the start-up with SCSI fitted ([B2](#B2)) |
| W3 | 0xFFFB901C | errors | BAD DISK/NOT EPS DISK, DISK OPERATION SUCCESS, INCOMPATIBLE O.S. DISK, INCOMPATIBLE ROM | the boot loader's results; which check gives which message was not traced ([B9](#B9)) |
| W4 | 0xFFF8242E | errors | RAM VERSION MISMATCH, INCOMPATIBLE OVERLAY, WRITE VERIFY ERROR, OVERLAY MISMATCH-ROM | the ROM and OS versions disagreeing ([B9](#B9)) |
| W5 | 0xFFF87C86 | test mode | RAM TEST1 FAILED XXXXH, RAM TEST2 FAILED XXXXH, RAM FAILED AT XXXXXXH | the start-up RAM test's failures; the X's are very probably filled with the address at run time (inferred) ([B8](#B8)) |
| W6 | 0xFFF853E0 | test mode | LOW VOLTAGE, HIGH VOLTAGE, ESP RAM TEST | the ESP TESTS page's three tests ([K2](#K2), [B8](#B8)) |
| W7 | 0xFFF8101C | test mode | GPR MONITOR, INSTRUCTION MONITOR, GPR, TEST, A/D TO D/A, DC OFFSET, MIDI LOOP, PASS, FAIL, COUNT | the hidden service pages' words ([K2](#K2)) and the serial monitor's ([B11](#B11)); A/D TO D/A is not among the pages listed, perhaps a loop-through test of the converters (inferred; entry not found) |
| W8 | 0xFFF813E7 | test mode | SOFTWARE INFORMATION, ESP TESTS (`0xFFF814F4`), CALIBRAT (`0xFFF812D3`), - HANDS OFF (`0xFFF81194`) | more of the hidden pages, and the key calibration ([K2](#K2), [B4](#B4)) |
| W9 | 0xFFF81417 | updater | LOAD OS DISK-HIT ENTER, READING OS INTO MEMORY, WRITING OS TO DISK, COPY OS DONE. ANOTHER? | COPY OS TO DISK ([U1](#U1)); COPY OS TO SCSI DRIVE? is at `0xFFF82206` |
| W10 | 0xFFF80592 | errors | SCSI ERROR - UNKNOWN, UNCONNECTED SCSI DEV, NOT AN EPS SCSI DEV | SCSI failures |
| W11 | 0xFFF83508 | parameters | CURRENT VALUE, FULL ON, ALL ZEROS, FULL VELRANGE, SLOW STRING, PIANO DECAY, PERCUSSION … WIND PITCH, REVERB, SAVED | envelope templates (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the LEDs over the instrument buttons light; the display reads ENSONIQ ASR-10 | documented (service manual) |
| B2 | with SCSI fitted: SCSI INSTALLED, then SEARCHING FOR SCSI DEVICE; an OS on a SCSI drive can boot the unit without a floppy | documented; reported ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator)) |
| B3 | PLEASE INSERT DISK; with an OS disk, LOADING SYSTEM | documented (service manual) |
| B4 | keyboard models calibrate the keys: TUNING KBD - HANDS OFF | documented (service manual) |
| B5 | a load failure of the ESP microcode shows as SYSTEM ERROR or dry outputs | documented (service manual) |
| B6 | before B1, at reset: the boot ROM runs from `0x000000`, copies a short stub into the 68302's internal RAM at `0xFC0800`, and the stub moves chip select 0 so the ROM sits at `0xFFF80000` and low memory becomes RAM, then continues at `0xFFF80210` | reported ([I-Machine](https://www.i-machine.fr/reverse/asr10)) |
| B7 | the code's reset path: stack `0x300`, start `0x0C`; it reprograms the 68302's chip selects and continues at `0xFFFB8E06` | code (ROM 1.50B) |
| B8 | at every start the ROM tests the RAM banks and SIMMs (`RAM TEST1/2 FAILED`, `SIMMS PASSED`), the supply (`LOW VOLTAGE`, `HIGH VOLTAGE`) and the ESP's RAM | code |
| B9 | it brings up the floppy and SCSI, reads the OS in 512-byte blocks (four tries each) and accepts it only if a magic word reads `0x4642` (else error `14` hex) and the ROM and OS versions agree (`OVERLAY/RAM VERSION MISMATCH`); no other check of the OS was seen | code; the absence of other checks is inferred |
| B10 | at power-on the ROM reads the panel scanner into a boot-mode byte at `0x49D`; which keys select what is not traced | code (the read); open (the keys) |
| B11 | **a serial monitor in the ROM** (`0xFFF89D46`): on the MIDI port, it reads ASCII commands and writes ASCII replies, reads and writes memory and shows the registers. It backs the GPR MONITOR and INSTRUCTION MONITOR pages (K2), and every unhandled CPU exception goes to it through the error handler `0xFFF88280`, so a crashed unit sits in it | code |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | none known at power-on | no power-on key combination was found in the sources | — |
| K2 | COMMAND, then ENV1, then the arrow keys (after start-up) | hidden pages: SOFTWARE INFORMATION (OS, ROM and keyboard versions), CALIBRATE KEYBOARD, EXAMINE DOS STATUS, EXAMINE ANALOG INPUT, DC OFFSET, MIDI LOOP (with a loop cable), GPR MONITOR and INSTRUCTION MONITOR (read or write; can damage data), ESP TESTS (low voltage, high voltage, ESP RAM) | documented (service manual: the first, fourth, fifth and sixth); reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/021.html)): the rest, on the EPS, EPS-16 Plus and ASR alike |
| K3 | a jumper on the digital board (minus side of C83 to pin 1 of U64) | forces the panel into its self-test: each button prints a character | documented (service manual) |

### Error codes

The service manual lists system errors (for example 009, no LRCLK to the 68302; 040, an ESP fault; 144, out of buffers) and disk errors (00–22, SCSI 18–21, floppy controller 32–35 and 40–44) with their likely cause (documented). It also names a Communication Test Board that replaces the keyboard to test the panel link (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | OS: boot from the new OS disk; COPY OS TO DISK copies the running OS to another disk, with limits: a destination must be empty, or of the same density, depending on the ROM and OS versions involved; COPY DISK has no such limits | documented (service manual) |
| U2 | Boot ROM: replace the two EPROMs (U19 lower, U22 upper); OS 1.50 and later need ROM 1.50B, which came with the SCSI and DI-10 kits | documented (service manual) |
| U3 | A bad OS disk leaves the boot ROM untouched: any good OS disk starts the unit again; the ROM refuses an OS whose magic word or version is wrong (B9) | inferred (recovery); code (the checks) |
| U4 | Rack units run the same OS disk as keyboards; the ASR-88 has its own EPROMs | documented (service manual) |

## Ghidra quick start

For your own session on your own copies of the two images ([R1 and R3](https://wiki.jamtronix.com/asr-10/sources/index.md#firmware-builds-read)); we publish
no image. There are two labels files, one per image, each loaded into its own Ghidra program by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)): [ghidra-labels-rombios.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/asr-10/ghidra-labels-rombios.csv)
for the boot ROM and [ghidra-labels-diskos.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/asr-10/ghidra-labels-diskos.csv) for the OS.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Images | boot ROM: join the two EPROMs a byte each, the upper (even) chip first, 262,144 bytes, SHA-256 `fe290ea4…cabbf` (R1). OS: unpack `asr353os.exe` ([N1 to N3](https://wiki.jamtronix.com/asr-10/file-formats/index.md#os-installer)) to `asr353os.eda`, 275,457 bytes, SHA-256 `d6ff7b93…e380e7fd` (R3) | code |
| J2 | Language | `68000:BE:32:default`, Ghidra's own, raw binary, for both. The 68302's on-chip peripherals have no Ghidra definition: add their registers by hand from [the memory map](https://wiki.jamtronix.com/asr-10/hardware/index.md#memory-map) (A10) | code |
| J3 | Memory blocks | boot ROM: the image at `0xFFF80000`; RAM from `0x000000` (vectors and variables, A3, A4); I/O at `0xFC3000`–`0xFC6FFF` and `0xFF8000`. OS: two blocks, not one: the image from file offset 0 at `0xFFF88000`, so that file offset `0x8000` is the code at `0xFFF90000` and `0xC000` the dispatch table at `0xFFF94000`; and the 53 KB low-RAM segment, which sits in the file at the same offset as its address, as a second block at `0x00010000` | code |
| J4 | Entry points | boot ROM: reset stack `0x300`, start `0x0C`, then `0xFFFB8E06` (B7); the MIDI-in interrupt is vector 86, `0xFFF884BE`. OS: `0xFFF90000`, which leads to the event dispatcher `0xFFF9005E` (76 cases) and its 87-entry jump table at `0xFFF93FE0` | code |
| J5 | Where to start | boot ROM: the start-up test `0xFFF8A166`, the panel read `0xFFFB8CFC`, the serial monitor `0xFFF89D46`, the MIDI loop test `0xFFF89BDE`, the OS checks `0xFFFB8114` and `0xFFFB93F4`. OS: the dispatcher, and the SCSI command builder `0xFFF9F060` behind backup, restore and the Akai and Roland disk translation | code |
| J6 | Traps | with the OS at one base only, the low-RAM segment reads as data. The OS calls the ROM by short absolute addresses (`0x88C0`, `0x88C4`, `0x8D3E`, `0xA8FE`), which land in the ROM's alias at the top of the map. The MIDI interrupt jumps through RAM pointer `0xDE`, whose ROM default does nothing, and neither image is seen to set it. Where the documented SysEx commands ([midi-documented.md](https://wiki.jamtronix.com/asr-10/midi-documented/index.md)) are parsed was not found in either image | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Dates and notes for OS 2.01 to 3.53 beyond the service manual's |
| Q2 | Whether any key held at power-on does anything on the ASR-10 |
| Q3 | Whether 3.53 differs from 3.52 at all (the knowledge base does not know) |
| Q4 | How the chip selects divide the top of the map: the ROM runs from `0xFFF80000` and the OS's main code from `0xFFF90000`, inside the ROM's 256 KB span as a flat map ([memory map](https://wiki.jamtronix.com/asr-10/hardware/index.md#memory-map)) |
| Q5 | The serial monitor's command syntax (B11): only its characters (`0`–`9`, `@`, `#` to end) are known |
| Q6 | Which key held at power-on (B10) opens the service pages, if any, and what DUART channel A is wired to |
