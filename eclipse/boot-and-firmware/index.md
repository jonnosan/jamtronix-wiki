# Eventide Eclipse: boot and firmware

## Firmware images

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | software V4.01 | the unit's internal memory, installed by card or serial update | Eventide's [V4.01 download, Mac and Windows](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-mac-win/) and [Windows](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-win/); also `eclipse-software-v4.01.zip` (1,195,828 bytes) in the [owner's archive item](https://archive.org/details/eventide-eclipse-full-data) | documented (Eventide's pages); reported (the item) |
| V2 | software V3.51 | as V1 | Eventide's [V3.51 download, Mac and Windows](https://www.eventideaudio.com/downloads/eclipse-software-v3-51-mac-win/) and [Windows](https://www.eventideaudio.com/downloads/eclipse-software-v3-51-win/); also `eclipse-software-v3.51.zip` (949,554 bytes) in the item | documented; reported |
| V3 | bootloader | not stated; it runs the power-on update routes (inferred) | Eventide's [bootloader download, Windows](https://www.eventideaudio.com/downloads/eclipse-bootloader-win/) and [Mac](https://www.eventideaudio.com/downloads/eclipse-bootloader-mac/); `eclipse-bootloader-1.21.zip` (158,665 bytes) in the item, so version 1.21 | documented; reported (the version, by the file name) |
| V4 | parts of a release | the Version page lists separate versions for the system, modules, algorithms, factory presets, FPGA and hardware | — | documented |

Nothing was downloaded for these pages. Eventide's notes say a release updates the operating system and the factory
presets together (documented).

## Interesting strings

From V4.01's `system.exe` ([B4](https://wiki.jamtronix.com/eclipse/sources/index.md#B4)); curated, not every string. Addresses are program-memory word
addresses (P:), as in [J5](#J5). Text is stored one character per 24-bit word, in the word's low byte.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | P:0x03C7AE, P:0x03C970 | credit | deflate 1.1.3 Copyright 1995-1998 Jean-loup Gailly; inflate 1.1.3 Copyright 1995-1998 Mark Adler | the zlib library's own credits, built in for compressing programs and files |
| W2 | P:0x03B094 | date | Thu Oct 15 12:00:00 2009 | a build date, very likely V4.01's (inferred) |
| W3 | P:0x038E05, P:0x037E5A | errors | Rom Integrity Error! Contact Eventide.; Cannot boot DSP #%d. Error: %d | the ROM check and the DSP boot failing ([B5](#B5)) |
| W4 | P:0x038D24 | menu | New software - clear setup ?, Return to factory defaults ?, Internal ram is new - clear and format it?, Discard current Program and load MUTE ?, … Clear internal memory ? | the power-on prompts ([B4](#B4), [K1](#K1)–[K3](#K3)) |
| W5 | P:0x038E2C | status | Pratas Signon Text | a sign-on text's label; "Pratas" is very likely an internal project name (inferred) |
| W6 | P:0x036B7E | loader | Loader: program uses too many dsps; Loader: invalid short address: 0x%x at 0x%x | the algorithm loader's errors (inferred: it loads a program's DSP code) |
| W7 | P:0x03C534 | updater | unknown flash command, Flash Not Open Error, Erasing flash card, Flash Write Error, receiving flash files, flash checksum error | the flash updater's messages, very likely the serial route's ([U2](#U2); inferred) |
| W8 | P:0x03BA9C | version | `<?xml version="1.0" encoding="UTF-8"?> <sysexml …>`, BootVersion, AppVersion, CgVersion, AlgVersion, PresetsVersion, MIDIVersion, DownloadProtocols | the XML identity reply's keys ([midi-undocumented U3](https://wiki.jamtronix.com/eclipse/midi-undocumented/index.md#U3)) |
| W9 | P:0x03B251 | test mode | A:\TEST.BIN, CardTest, FlashTest, RamTest, NVRamTest, TestInLevel … SpkrTest | the self-test suite's tests ([ST1](#ST1)) |
| W10 | P:0x03B90C | test mode | Test All NL, Test Ram ALL, Test All, Test Audio All, Test All w/Card | its run-all entries ([ST1](#ST1)) |
| W11 | P:0x03C219 | test mode | Turn off power to exit test., Doing front panel test., Hit SELECT to end test | the front-panel test's prompts; entry not found ([ST3](#ST3)) |
| W12 | P:0x038E65 | errors | ** %s test failure #%d **, ..contact Service Dept. | a failed test's report ([ST2](#ST2)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on the unit loads its operating system (4.01 fixes an occasional hang on the "loading operating system" screen in 3.5 and 3.51) | documented (release notes) |
| B2 | it powers up on the MIDI map last chosen, not a bank set by MIDI | documented |
| B3 | internal memory is checksummed at power-on; a mismatch is reported, and Utility's FIX stores a fresh checksum without repairing the data | documented |
| B4 | after a software install the unit reports its internal memory as new and asks to clear and format it, which returns it to factory defaults | documented (V4.01 notes) |
| B5 | the system checks its ROM and boots the DSP's code; a failure stops with an error asking to contact Eventide | code (the messages) |

### Power-on keys

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | PROGRAM | after a few seconds, offers to discard the current program and load MUTE | documented |
| K2 | SETUP | offers to return the setup to factory defaults; programs are kept | documented |
| K3 | 8 | offers to clear internal memory: programs 0–99 and all SETUP and LEVELS values | documented |
| K4 | 1 | programs the unit from an upgrade CompactFlash card | documented |
| K5 | 2 | starts the update utility, which waits for Eventide's PC program on the serial port | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **Card**: unzip Eventide's card upgrade files onto a blank formatted CompactFlash card, insert it, power on with 1 held; when the screen says programming is complete, power off and remove the card | documented |
| U2 | **Serial**: a straight-through DE-9 cable from the PC; run Eventide's updater (the manual's example is `eup2000.exe`); power on with 2 held; the unit waits for contact; send at 115,200 baud, 8 data bits, 1 stop bit, no parity; power off when both ends report completion | documented |
| U3 | V4.01 erases every user program made under earlier versions: back them up to a card or a computer first, and don't block-copy factory programs (that was corrupt before 4.01) | documented |
| U4 | before 4.01 the unit reads only FAT cards and may hang on FAT32 (usually cards over 1 GB); use a card of 256 MB or less for the update | documented |
| U5 | a beta of 4.01 could hang after the "clear setup?" question; a restart cleared it | documented |
| U6 | recovery: the same routes reinstall the system; the manual suggests it after the power-on clears fail | documented |
| U7 | The update kit's flash map: first-stage boot at `0x00000` and the FPGA bitstream at `0x01000` (both commented out in the kit's map, so very probably not rewritten by a normal update), the loader at `0x08000`, the system at `0x28000`, the code generator at `0x50000`, the algorithm image at `0x88000`, the factory presets at `0xD8000` | code (the kit's map); inferred (what the comments mean) |
| U8 | `system.exe` is a plain DSP56300 program image: 24-bit words stored big-endian from P:0, no container or header | code |

## Self-test

| ID | Fact | Tag |
|---|---|---|
| ST1 | A factory self-test suite is in the system: card, flash, RAM and battery-memory tests; analog input, output and unbalanced levels; digital, optical, coaxial and ADAT I/O; clocks, thru and word clock; display and speaker; an audio interface test; a run-all with or without the card; and a test program loaded from the card as `A:\TEST.BIN`. | code |
| ST2 | Failures are shown with a number and a note to contact Eventide's service department | code |
| ST3 | How it is entered was not traced; none of the documented power-on keys ([K1](#K1)–[K5](#K5)) is described as starting it | not known |

## Ghidra quick start

For your own session on your own copy of V4.01 ([B1](https://wiki.jamtronix.com/eclipse/sources/index.md#B1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/eclipse/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `system.exe` from the V4.01 update kit, 838,689 bytes: 279,563 24-bit words, stored big-endian; reverse the bytes of each word to load it little-endian; hashes in [sources.md](https://wiki.jamtronix.com/eclipse/sources/index.md#firmware-builds-read) | code |
| J2 | Language | `DSP56300:LE:24:default`, raw binary loader, base P:0 | code |
| J3 | Memory blocks | the program in P from 0; uninitialised X and Y blocks; the DSP's peripherals at X:`0xFFFF90` and up ([hardware.md](https://wiki.jamtronix.com/eclipse/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the vector table at P:`0x000000`–`0x0000FF`, two words a vector; analysis then finds about 1,800 functions | code |
| J5 | Where to start | the SysEx sender at P:`0x0269AB`, the command check at P:`0x027FCE` with its handler tables at Y:`0x07743A` and Y:`0x077417` (filled at run time: empty in a static load), the XML reply's strings at P:`0x03BA9C` | code |
| J6 | Traps | strings are packed into 24-bit words; most unused vectors jump to one handler at P:`0x00351A`, which is not code worth following | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the ROM check covers and what the loader checks before writing a new system |
| Q2 | The flash part and size, and whether an update can rewrite the boot or the FPGA |
| Q4 | How the self-test suite is entered |
| Q5 | What changed from V3.51 to V4.01, and the layout of the algorithm and code-generator images |
