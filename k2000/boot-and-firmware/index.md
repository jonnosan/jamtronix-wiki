# Kurzweil K2000R, K2500R and K2600R: boot and firmware

## Firmware images

| ID | Model | Where the program lives | Versions | Tag |
|---|---|---|---|---|
| V1 | K2000 | two engine EPROMs (HI, LO) for the OS, two setup EPROMs for the factory objects | last OS 3.87; 3.54 shipped on the K2000VP; MAME holds 2.0J with setup v12ts | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Kurzweil_K2000)) |
| V2 | K2000 builds | a "J" after the version (e.g. 3.87J) is for the later Janis board, none (or "C") for the Calvin board | | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| V3 | K2000 before OS 2.00 | the setup data sat in the OS EPROMs; going from version 1 to a later OS needs new setup EPROMs as well | | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| V4 | K2500 | flash: OS (`.KOS`) and ROM objects (`.KRZ`, `.K25`) | non-KDFX units to 3.02; KDFX units to 5.01 | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| V5 | K2600 | flash, larger than the K2500's | to 4.11 | documented ([Kurzweil K2600R page](https://kurzweil.com/k2600r/)) |

Kurzweil publishes the K2500 and K2600 OS updates and object files itself: [K2600 v4.11](https://kurzweil.com/wp-content/uploads/2019/10/K26V411.zip), [K2500 v5.01 (KDFX)](https://kurzweil.com/wp-content/uploads/2019/10/K25V501.zip), [K2500 v3.02 (no KDFX)](https://kurzweil.com/wp-content/uploads/2019/10/K25V302.zip). Those three OS sets were triaged here, not disassembled in full: their container, boot stub and memory map ([R3](https://wiki.jamtronix.com/k2000/sources/index.md#R3)–[R6](https://wiki.jamtronix.com/k2000/sources/index.md#R6), [Ghidra quick start](#ghidra-quick-start)). K2000 EPROM patterns go to service centres only.

What 3.87 added over 3.54 on the K2000: twice-as-fast SCSI loads and saves, type 1 MIDI file export, ISO 9660 CD-ROMs, looped WAV import and export, loading K2500 programs (documented: [Kurzweil K2000 support page](https://kurzweil.com/k2000/)).

## K2000 image layout

The K2000 OS 2.0J and setup v12ts, as dumped from their four EPROMs in a MAME ROM set ([R1](https://wiki.jamtronix.com/k2000/sources/index.md#R1), [R2](https://wiki.jamtronix.com/k2000/sources/index.md#R2)).

| ID | Part | Layout | Tag |
|---|---|---|---|
| L1 | OS | two TMS27C040 EPROMs, ENG HI (U6) and ENG LO (U3), each 512 KB, interleaved byte by byte into one 1 MB big-endian 68000 image: HI gives the even (high) bytes, LO the odd (low) bytes | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)); the interleave checked in code (the vectors and code read cleanly) |
| L2 | Setup | two M27C1001 EPROMs, SU HI (U5) and SU LO (U2), each 128 KB, interleaved the same way into 256 KB; seen by the CPU at `0x280000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| L3 | Chip labels | each EPROM is labelled with its half, the version (V2.0J for the OS, V12TS for the setup) and a four-hex-digit code | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| L4 | Sample ROMs | the factory sound ROMs are separate chips, not part of the OS or setup image | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |

## Interesting strings

From the K2000 OS 2.0J ([R1](https://wiki.jamtronix.com/k2000/sources/index.md#R1)); the K2500 and K2600 sets were not mined. Curated, not every string.
Addresses are run-time addresses, with the image at `0x100000` ([J3](#J3)). The diagnostics' item names are
12-byte fields (11 characters and a zero).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x16E67E | version | Welcome to the K2000!, Version %ld.%02ldJ | the start-up screen; the J marks the Janis-board build ([V2](#V2)) |
| W2 | 0x16E6A7 | status | Waiting for keyscanner..., You have old keyscan software., Battery voltage is low. (%x.%x volts) | start-up checks of the panel processor and the battery ([D6](#D6)) |
| W3 | 0x1A5074 | menu | HARD RESET, DIAGNOSTICS | the menu offered with 1, 2 and 3 held at power-on ([K2](#K2), [D5](#D5)) |
| W4 | 0x1A58D7 | test mode | K2000J Diagnostic. Ver (1.0), 1-BurnIn 2-Forever ENTER-Single, Test Abort. Please Power Reset..... | the diagnostics' title, modes and abort ([D1](#D1), [D2](#D2), [D4](#D4)) |
| W5 | 0x1A5102 | test mode | Boot EPROM, Setup EPROM, PSRAM, I/O Port, Interrupt, Audio Board, MIDI Uart, Floppy … Janis&Hobbs, SamplingOpt, Sine Wave, Sound ROM, Sound RAM, 1st NVRAM, 2nd NVRAM | the test items ([D3](#D3)) |
| W6 | 0x1A5609 | test mode | Hob1 ch Regs, Hob1 sum Reg, Hob1 Dither … JanMEM Signe, H1 REG Signe, Hobbes GCR | the sound-chip register and signature tests (Hobbes and Janis chips) |
| W7 | 0x1A5820 | test mode | (to cancel: turn off the K2000), Now turn the power switch off and back on and your k2000 will be returned to factory defaults, (NOTE: All user RAM has been erased) | the hard reset's screens |
| W8 | 0x1A529C | test mode | EXIT-Stop Diags. Total-0000 Fail-0000, PASS !!!, User's Break. Press Anykey to Continue. | the pass and fail counters ([D3](#D3)) |
| W9 | 0x16F16C | status | Welcome to K2000 Game!, New Max Score = %d, Score = %d (Max Score = %d) | the Pong game ([menu-map S15](https://wiki.jamtronix.com/k2000/menu-map/index.md#S15)) |
| W10 | 0x16D7F3 | errors | No Akai sample files found., Sorry, can't save to non-Kurzweil disks. (0x16D4EA) | disk messages; the Akai one shows the sample-disk reading ([D6](#D6)) |
| W11 | 0x170460 | menu | WARNING! Hard reset? Are you sure?; WARNING! Delete all RAM progs? (0x16F1C5) | the warnings before erasing user memory |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: Please wait for about two seconds; the K2600 rack's LEDs flash three times | documented |
| B2 | the boot loader checks that the OS and objects are intact and runs the OS; a missing part is reported | documented (K2vx guide) |
| B3 | the sound-chip self-tests are in the engine ROM: version 0.4 in OS 1.0C (described as unreliable by the service manual), 2.1.15 in OS 3.87C | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| B4 | K2000: the reset vectors are read at `0x0` with the swap bit clear (stack pointer `0x00020000`, start `0x12`); the boot then sets the swap bit, putting work RAM at `0x0` and the program ROM at `0x100000`, and the OS runs from there | code; the swap bit reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| B5 | K2000: the real boot waits on hardware the emulator does not model; MAME jumps through the vector at `0x80` after two seconds to get past it, so an emulated boot trace is not the real one | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | EXIT pressed and released while Please wait shows (K2500, K2600, K2vx) | the boot loader: Install System, Install Objects, Run System, Hard Reset, Run Diags, Fixed Diags | documented (K2vx guide; [Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| K2 | 1, 2 and 3 held at power-on (K2000) | a menu of Hard Reset (selected) and Diagnostics | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| K3 | 4, 5 and 6 together in Program mode | scanner diagnostics: battery voltage, wheel centre, the name of each button pressed, the alpha wheel's count; EXIT and ENTER leave | documented (K2600 guide, K2vx guide) |

The boot loader's Hard Reset asks for the up and down cursor keys together before it erases user RAM; Run Diags runs diagnostics shipped with the OS, Fixed Diags those in the boot block; some tests erase user RAM and warn first (documented: K2vx guide). The K2vx loader of the 1999 guide reports itself as version 1.01.

## Diagnostics in the K2000 2.0J code

The strings start at `0x1A5080` (run-time address). What they show, restated (code):

| ID | Item | What | Tag |
|---|---|---|---|
| D1 | Title | a K2000J diagnostic program, version 1.0 | code |
| D2 | Modes | burn-in, run forever, or Enter for a single pass | code |
| D3 | Tests | sound ROM, sound RAM, LCD; a test-item display, with pass and fail counts | code |
| D4 | Abort | a test abort asks for a power reset | code |
| D5 | Entry | 1, 2 and 3 held at power-on offer Diagnostics ([K2](#K2)); the key scan that leads there was not traced in the code | documented; not traced |
| D6 | Other strings | the hidden game's welcome text ([Pong](https://wiki.jamtronix.com/k2000/menu-map/index.md#S15)), a check that warns of old keyscan software, and Akai sample-disk reading | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | K2000: a service centre fits new engine EPROMs (and setup EPROMs when coming from version 1), and may move a jumper for the board revision | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| U2 | K2500, K2600: boot loader, Install System, choose the floppy or a SCSI drive, choose the `.KOS` file; the top line shows progress; it cannot be interrupted | documented (K2vx guide; [Kurzweil K2600R page](https://kurzweil.com/k2600r/)) |
| U3 | then Install Objects with the matching objects file; an OS file in the objects slot is refused as corrupt, and the other way round | documented (K2vx guide) |
| U4 | the OS and the base objects go together: K2600 OS 2.20 needs base objects 2.90 | reported ([Sweetwater](https://www.sweetwater.com/insync/kurzweil-os-base-rom-incompatibilities/)) |
| U5 | a failed or missing OS leaves the boot loader, which can install again | inferred (B2, U2) |

The 1999 K2000-series guide on Kurzweil's site describes this flash boot loader for the K2vx; Kurzweil's K2000 support page says the whole K2000 series updates by EPROM. Which K2vx units have flash is not settled here.

## Ghidra quick start

For your own session on your own copy of the K2000 OS 2.0J ([R1](https://wiki.jamtronix.com/k2000/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/k2000/ghidra-labels.csv) (20 entries for the OS image, functions and code sites: the SysEx receive code, its
header checks, the object dispatcher and remote-panel handlers, the sample dump receiver, the VAST DSP-name lookup,
the diagnostics strings), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its addresses are run-time addresses,
with the image at `0x100000`. The K2500 OS 5.01 ([R3](https://wiki.jamtronix.com/k2000/sources/index.md#R3)) and the K2600 OS 4.11 ([R4](https://wiki.jamtronix.com/k2000/sources/index.md#R4),
[R5](https://wiki.jamtronix.com/k2000/sources/index.md#R5)) were triaged, not disassembled in full; each is a Ghidra program of its own, with its own labels
file at run-time addresses: [ghidra-labels-k2500.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/k2000/ghidra-labels-k2500.csv) (4 entries: the reset pair, the boot
stub and the registers it sets up) and [ghidra-labels-k2600.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/k2000/ghidra-labels-k2600.csv) (11 entries: the same, the
serial ports, the panel scanner, the LCD and its shadow routines).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 1,048,576-byte OS ([R1](https://wiki.jamtronix.com/k2000/sources/index.md#R1)): interleave the two engine EPROMs byte by byte, HI as the even (high) byte and LO as the odd (low) byte, for a big-endian 68000 ([L1](#L1)). The 262,144-byte setup image ([R2](https://wiki.jamtronix.com/k2000/sources/index.md#R2)) is made the same way from the setup EPROMs and is not needed to read the OS. **K2500, K2600**: a `.KOS` is a set of 128 KB blocks, each with its load address before it and a checksum after it ([O1](https://wiki.jamtronix.com/k2000/file-formats/index.md#O1)–[O4](https://wiki.jamtronix.com/k2000/file-formats/index.md#O4)); place each block's 131,072 bytes at its address. K2500 5.01, `K25V501.KOS` ([R3](https://wiki.jamtronix.com/k2000/sources/index.md#R3), 1,441,884 bytes): `SYS0`, then 11 blocks, three at `0x20000`–`0x7FFFF` and eight at `0x1A00000`–`0x1AFFFFF`; 3.02 ([R6](https://wiki.jamtronix.com/k2000/sources/index.md#R6)) has nine at `0x20000`–`0x13FFFF`. K2600 4.11: `SYS2` and a three-word header in each file; `K26V411A.KOS` ([R4](https://wiki.jamtronix.com/k2000/sources/index.md#R4)) holds eight blocks at `0x20000`–`0x11FFFF`, `K26V411B.KOS` ([R5](https://wiki.jamtronix.com/k2000/sources/index.md#R5)) seven at `0x120000`–`0x1FFFFF` | code; reported, the block format ([psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed)) |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader, big-endian; base `0x100000` (see J6). Auto-analysis then finds 1,801 functions. **K2500, K2600**: `68000:BE:32:MC68020`, raw binary loader; their boot code uses `MOVEC` and `MOVES`, which a plain 68000 lacks | code |
| J3 | Memory blocks | the OS image at `0x100000`–`0x1FFFFF`, read and execute; work RAM at `0x0` (after boot); setup ROM `0x280000`–`0x2BFFFF`; PRAM `0x400000`; Calvin `0x500000`–`0x5004FF`; the two Hobbes chips at `0x600000` and `0x680000`; LCD `0x700000`–`0x700003`, low byte lane; RAM `0x780000`–`0x78FFFF`; the swap-bit register `0x7E0000` (bit 4). The CPU is a TMP68301: its on-chip serial ports, timers, interrupt controller and DMA are memory-mapped and added by hand; MIDI is on its serial port. **K2500, K2600**: one initialised block per run of blocks from J1; uninitialised blocks for the register bank at `0xFF000000`, the LCD at `0xFE000008`–`0xFE000009` and the serial registers at `0xFFFFF712`–`0xFFFFF71B` (K2600), and an overlay block named `CPUSPACE` at `0x3FF00` for the CPU-space label | code (the K2000 base, the K2500 and K2600 blocks); reported, the other K2000 blocks ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| J4 | Entry points | the reset vectors are read at `0x0` before the swap (stack `0x00020000`, start `0x12`), so they are not in a base-`0x100000` program at those addresses; the boot sets the swap bit and runs on from `0x100000` ([B4](#B4)). MAME's two-second jump through `0x80` is an emulator shortcut ([B5](#B5)). **K2500, K2600**: the image starts at `0x20000` with a 68k reset pair, initial stack `0x30000` and reset `0x20400` (K2600) or `0x20010` (K2500); the K2600's reset entry jumps to the boot stub at `0x20406`, and the two boot stubs begin with the same 108 bytes | code; reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| J5 | Where to start | the SysEx receive code `0x15B1CC`–`0x15B788` (`0x15B1CC` itself is a byte-compare helper) and its byte reader `0x15B3E8`; the branch on the ID byte at `0x15B5E4`; the **object dispatcher `0x15B788`** with the remote-panel handlers `0x101722` (button events) and `0x15D1D0`–`0x15D23C` (screen replies); the **Sample Dump Standard receiver `0x160300`**; the diagnostics strings at `0x1A5080`. **K2600**: the LCD shadow routines `0x327D8` (clear) and `0x32B90` (flush), the MIDI In data register `0xFFFFF71B`, the panel scanner `0xFF0007AA`; in both, the boot stub's register set-up | code |
| J6 | Traps | **the base is `0x100000`, not `0x0`**: the vectors sit at `0x0`, but at base `0x0` every absolute reference dangles (2,085 of them land in `0x100000`–`0x1FFFFF`, none low) and fewer functions are found. **A `cmpi` chain is not a dispatcher until its cases are read**: the one at `0x115C48` compares values from `01` to `44`, which look like K2 message types and PANEL button codes, but each case loads a DSP block-name string. **K2500, K2600**: load the blocks, not the file: a flat load leaves an 8-byte gap at every 128 KB, and a load of the K2600's code half from file offset `0x50` puts its first block `0x3C` bytes low; the words after the reset pair are not exception vectors; `0x3FF00` is reached with `MOVES` in CPU space, the way a 68340 sets its module base, so `68000:BE:32:CPU32` may suit the K2600 better | code; inferred (the 68340) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the Fixed Diags and Run Diags menus contain (K2500, K2600, K2vx); on the K2000, which tests the diagnostics run beyond those named in [D3](#D3) |
| Q2 | Which K2000 or K2vx boards, if any, have flash and the boot loader |
| Q3 | The K2000 OS versions between 1.0 and 3.87, with dates |
| Q4 | How the K2000 2.0J boot reaches the 1 + 2 + 3 menu: the power-on key scan is not traced |
| Q5 | The K2000's CPU clock: 12 MHz or 16 MHz ([N3](https://wiki.jamtronix.com/k2000/hardware/index.md#N3)) |
