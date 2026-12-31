# Emulator II: boot and firmware

## Firmware images

Two kinds: ROMs on the board that start the machine and run the panel, and the operating system on disk.

| ID | Item | Versions known | Tag |
|---|---|---|---|
| V1 | Main boot ROM, 8 KB (IC42) | 2.1 (an EII+ chip) and 2.3, the hard-disk units' boot; both read here ([R1, R2](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)): a floppy loader with disk and memory error texts, no monitor | reported (versions: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (contents) |
| V2 | **Debug EPROM** for the same socket | an optional E-mu service ROM, run with a terminal on the RS-232 port; MAME lists a 1986 chip, part IP341, for the EII+; the image names itself version 0.00 of 4 August 1984 ([R5](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)) | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); reported (the 1986 label: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (the version text) |
| V3 | Scanner ROM, 8 KB (IC28) | 2.1 and 3.1, both read here ([R3, R4](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)); the same structure, with a dormant debug monitor in each | reported (versions: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (contents) |
| V4 | Operating system, on floppy or hard disk | 2.3, the last with a full E-mu manual (1985); 3.1 and 3.1 HD in late 1987. 3.1 needs a new scanner EPROM (3.0 in E-mu's notes, 3.1 in [MAME's list](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)), fitted by a service person | documented ([E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf): versions, scanner EPROM); reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| V5 | Boot ROM versions on a unit | under paper labels on the digital board; worth checking before adding a CD-ROM | reported ([synth-diy.org EII list archive](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11)) |

MAME's source gives each ROM's CRC and SHA-1 for checking a copy; the sizes and SHA-256 of the images read are in [sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read); no image is linked here.

## Interesting strings

From the board ROMs ([R1–R6](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)); curated, not every string. Addresses are each ROM's
own (each runs at 0); the Address column names the image.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0116 (R5) | version, date, credit | Emulator 2 Main CPU Debuggin Monitor; Version 0.00 - August 4, 1984; CRT Interface and ROM work (obviously) | the debug ROM's sign-on, spelling as in the image ([V2](#V2)) |
| W2 | 0x0181 (R5) | test mode | Checking static RAM, Static RAM error:, … Static RAM OK - Type "HE" for help | its start-up RAM check, then the prompt ([D2](#D2)) |
| W3 | 0x03F1 (R5) | debug | Set Display Fill Move CP(compare) Input Output; CAll REturn Putdisk Getdisk Test Exercise | its command list; capitals mark the letters typed ([X1](#X1)–[X11](#X11)) |
| W4 | 0x08CF (R5) | test mode | Test SYSTEM where SYSTEM is: Memory [SEGMENT], Disk DRIVE [#PASSES], Burst DRIVE, Compat DRIVE | the tests ([D5](#D5), [X9](#X9)) |
| W5 | 0x0E7D (R5) | test mode | CRC: CR1: WT: WT1: XFR:, Fatal Disk Error:, Burst Timing This Disk = | the disk test's counters and results ([D5](#D5), [D6](#D6)) |
| W6 | 0x09BE (R5) | debug | No help message written yet | the help for a command that has none |
| W7 | 0x09EC (R1), 0x0CB4 (R2) | loader | Insert Diskette | the main boot's prompt for a disk ([B1](#B1)) |
| W8 | 0x0BAB (R1), 0x0E73 (R2) | errors | Drive not ready, Write Protected, OverlayLoadError, DiskFormat Error, … NotEnufPreMemory, NotEnufVceMemory | the main boot's disk and memory errors ([V1](#V1); overlay load errors, [U5](#U5)) |
| W9 | 0x0750 (R3), 0x075B (R4) | loader | \*\*\*Emulator 2\*\*\*, Boot in Progress | the scanner ROM's start-up texts ([V3](#V3)) |
| W10 | 0x1FDD (R6) | credit | COPYRIGHT 1983 ADAPTEC INC. | the hard-disk/SCSI board ROM is Adaptec's (inferred: the controller's own firmware) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the unit starts with no sounds and no operating system: the ROMs hold only enough to scan the panel and read a disk, so a disk must be booted before it plays | documented ([owner's manual, MIDI set-up](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=127); [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)) |
| B2 | the operating system loads from disk, taking about 25 s; library disks carry it with the samples | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| B3 | modules not in memory load from the disk when chosen, so a system disk stays in the drive | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| B4 | EII+HD: the floppy drive is tested first; **with no floppy in drive 1 it boots from the hard disk**, with one it boots from the floppy | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| B5 | EII+HD: the hard disk tests itself for about 30 s, green light on, then shows its red ready light | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |

No key held at power-on is documented, in the owner's manual or the [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual).

### Diagnostic disks

E-mu's service manual describes two test disks that boot in place of the operating system:

| ID | Disk | What it does | Tag |
|---|---|---|---|
| T1 | Scanner diagnostic disk | boots fast and shows, in hex, the last key and its velocity (keys `00`–`3C`, velocity `0`–`F`), the pedal, both wheels and the four sliders (`00`–`7F`), and button presses and releases (`pp`/`rp` and a button number `00`–`1F`); each button toggles its LED, and one without an LED beeps the metronome output. Used to trim the wheels: left centred at `40`, right at about `7E` | documented |
| T2 | Memory test disk | tests all of the DRAM segment by segment and stops at the first fault, showing the address, the byte read and the byte expected | documented |
| T3 | Wheel trim check | in Real Time Control, alternate 1:1 and 1:0 while holding a key: a pitch change means the left wheel is out | documented |
| T4 | Sample offset trim | erase memory, press Sample twice to load the sample code, then adjust RT1 until the voltage at IC75 pin 1 moves less than 10 mV between Sample on and off | documented |

Scanner button numbers on the test disk: keypad 0–9 are `00`–`09`; then Dynamic Allocation `0A`, Tune `0B`, Transpose `0C`,
Filter `0D`, VCA/LFO `0E`, Voice Definition `0F`, Preset Definition `10`, Enter `11`, Real Time `12`, Disk `13`, Sample `14`,
Special `15`, footswitch 1 `16`, footswitch 2 `17`, Setup `18`, Define `1A`, Edit `1B`, Record `1C`, Play `1D`, Select `1E`,
Stop `1F` (documented). All rows: [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual).

### E-mu's debug ROM

A service EPROM that takes the main boot ROM's socket ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) offers its 1986 version, IP341, as the "diag" BIOS).
E-mu's [service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual) documents it; its texts agree:

| ID | Item | Tag |
|---|---|---|
| D1 | **Terminal**: the rear RS-232 port (DB-25, pins 1–6 and 20 wired straight through), 9600 baud, 7 data bits, 1 stop bit, no parity, auto line feed. E-mu suggested a Radio Shack Model 100 | documented |
| D2 | numbers are hex; commands end with Return; `HE` explains a command | documented |
| D3 | `S M addr data` and `S reg data` set memory or a saved register (loaded into the Z80 by `CALL`); `D M`, `D P` display; `F` fill; `M` move; `CP` compare (same segment); `I port`, `O port byte`; `CALL addr`; `RE addr` runs a routine after an NMI or `RST 38` | documented |
| D4 | `P track addr count`, `G track addr count` put and get floppy tracks: each track holds `0xE00` bytes, tracks `0`–`0x9F`, addresses `0 0000`–`7 FFFF` (the monitor works out the segment); keep above `0x8000` | documented |
| D5 | `T D drive passes` disk test with counts of CRC errors, first-try CRC errors, wrong-track errors and transfer errors (255 passes take about 8 hours); `T B` index burst timing, `0x60`–`0x70` in spec; `T C` compatibility, with a special disk; `T M [segment]` memory | documented |
| D6 | fatal disk errors: `C2` not ready or no sync, `C3` write protected, `C5` track number misread, `C6` CRC failed ten times, `C7` no drive | documented |
| D7 | `E D` formats and verifies a whole disk repeatedly; `E M` writes `AA` and `55` to one address forever; `E I`, `E O`, `E IO` exercise a port until reboot | documented |

It names itself the Emulator 2 main CPU debugging monitor, version 0.00 of 4 August 1984, and at start checks the
static RAM, reporting the address and the data written and read on a failure, before offering help (strings).

**Read from the image.** The IP341 EPROM runs from reset `0x0000` — it sits in the main-boot socket, so on a unit
fitted with it the monitor *is* the firmware. It drives the rear serial port as a plain terminal — transmit
`OUT 0x04`, receive `IN 0x00`, status `IN 0x01`, software XON/XOFF, CR turned into CR+LF — the same main-board UART
the stock boot initialises, **not** a MIDI channel. A command loop at `0x0309` walks a table downward from `0x037A`
(`0xFF`-terminated). Each entry holds a one- or two-letter token, a `hi<<8 | lo` handler and a pointer to the
command's help text: 6 bytes for a two-letter token, 5 for one letter. An unknown token prints `?`.
All fourteen handlers resolve inside the ROM (below `0x2000`) and line up with the help text one for one:

| ID | Token | Command | Handler | Body | Tag |
|---|---|---|---|---|---|
| X1 | `S` | Set | `0x0B55` | sub `M` sets memory (`0x0B84`), else sets a named Z80 register | code |
| X2 | `D` | Display | `0x09FA` | sub `M` memory, `P` 256-byte page, else the CPU registers, printed under the heading text at `0x0A8D` | code |
| X3 | `F` | Fill | `0x0C36` | START..LAST = DATA | code |
| X4 | `M` | Move | `0x0C30` | SRC DEST SIZE | code |
| X5 | `CP` | Compare | `0x0BF2` | SIZE bytes at two addresses, print the differences | code |
| X6 | `I` / `O` | Input / Output port | `0x09DA` / `0x09E9` | `IN (C)` / `OUT (C)` | code |
| X7 | `CA` / `RE` | Call / Return | `0x0ADA` / `0x0ADD` | call a routine; resume after an NMI or `RST 38` | code |
| X8 | `P` / `G` | Put / Get disk track | `0x0C5E` / `0x0C62` | shared body `0x0C6B`; track `0`–`0x9F`, 19-bit address | code |
| X9 | `T` | Test | `0x0CAB` | sub `M` memory / `D` disk / `B` burst / `C` compatibility (destructive) | code |
| X10 | `E` | Exercise | `0x104F` | sub `M` / `D` disk / `O` / `I` (destructive) | code |
| X11 | `HE` | Help | `0x037B` | lists the commands; `HElp CMD` for one | code |

**Chip swap only, confirmed in the code.** The stock main boot ROMs — 2.1 and the hard-disk 2.3 — hold a floppy
loader and the same terminal-UART initialisation, and **no** monitor code and no dispatch table at all. A stock
Emulator II therefore never enters IP341: reaching the monitor means swapping the EPROM in the boot socket (code).

**A second, dormant monitor in the scanner ROM.** The scanner ROM (both 2.1 and 3.1, the same code in each)
carries its own IP341-style debug monitor off the normal boot path; the boot code jumps over it at `0x008F` (code).

| ID | Part | Detail | Tag |
|---|---|---|---|
| SM1 | Entry | `RST 38` (`0x0038`) and NMI (`0x0066`) both jump to the register-saving fault handler `0x020C`, which ends at `0x0244` with a jump into the command loop | code |
| SM2 | Command loop | `0x0092`: prints the prompt `>`, reads a line into a RAM buffer, then walks the command table down from `0x00E2` (`0xFF`-terminated); an unknown token prints `?` | code |
| SM3 | Commands | nine, in table order: `O`, `I`, `CA`, `CP`, `D`, `F`, `M`, `RE`, `S` (the IP341's tokens without Put, Get, Test, Exercise and Help); each entry is the token and its handler, with no help-text pointer | code |
| SM4 | Display | `0x0103` is the `D` handler: `M` memory, `P` page, else a register dump in the IP341's register format | code |
| SM5 | Command line | RAM `0x8300` holds a pointer into the command line being parsed | code |
| SM6 | Serial line | bit-banged on scanner I/O port `0xDE`: receive on bit 4 (routine `0x0367`), transmit on bit 7 (routine `0x038B`); each received character is echoed | code |
| SM7 | Port `0xDE` | by the mirror masks in [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp), `0xDE` decodes to the scanner's Z80 PIO (`0x50`–`0x53`) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); code (the port number) |
| SM8 | Reachability | nothing on the normal boot path enters the monitor; whether the two PIO bits reach a connector, and so whether the monitor can be used on a running unit, is unconfirmed | inferred |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | a new operating system comes on disk; boot from it | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=30)): new functions arrive by software |
| U2 | EII+HD: Special 17 copies the hard-disk software; Special 18 backs the hard disk up | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html)) |
| U3 | **Recovery** on the hard-disk model: boot from the hard-disk software floppy, which can also reformat the drive | documented ([owner's manual, hard disk supplement](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=151)) |
| U4 | the boot and scanner ROMs are changed as chips | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp): several versions); inferred (no loader) |
| U5 | E-mu's procedure for 3.1: boot the new disk, Special 14 (Copy Software) clears memory and writes the OS to each sound disk, to avoid an overlay load error from older disks; hard-disk units use Special 17 | documented ([E-mu's OS 3.1 upgrade notes](https://web.archive.org/web/20030823192037/http://www.emulatorarchive.com:80/assets/PDF/EIIOS31.pdf)) |
| U6 | hardware changes that went with software: an E-mu change order lets a new MIDI software update run (resistor changes and pin 15 of the 2651 USART bent out of its socket), from board serial 26; others in the manual improve SMPTE input, reset after power failures, display reset timing and the RS-232 lines (1985) | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual), engineering change orders) |

## Ghidra quick start

For your own session on your own copies of E-mu's IP341 debug ROM and the scanner ROM
([R5, R3, R4](https://wiki.jamtronix.com/emulator-ii/sources/index.md#firmware-builds-read)); we publish no image. They are separate programs with the same
addresses, so each has its own labels file: [ghidra-labels-diag.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emulator-ii/ghidra-labels-diag.csv) for the debug ROM and
[ghidra-labels-scanner.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/emulator-ii/ghidra-labels-scanner.csv) for the scanner ROM, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The names are our own, from
[E-mu's debug ROM](#e-mus-debug-rom) above.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the IP341 debug ROM, 8,192 bytes, SHA-256 `6632df9a4be2a0cc84a804eede03d3a2c158357dedee67eb3eef6cf2c97f2d1e`; the scanner ROM, 8,192 bytes, 2.1 `250d16517b93cc4294d195e006e8d3c63082e29df70f9698946f98df516e35d3` or 3.1 `478cf8e0956aadf27c51c58a26f24926d4e6f2658a991877dd3d0f3aa98a6227` (the labels fit both); MAME's SHA-1s check a copy | code |
| J2 | Language | `z80:LE:16:default`, Ghidra's own, raw binary, base 0 | code |
| J3 | Memory blocks | debug ROM: ROM `0x0000`–`0x1FFF`, the main board's RAM above it, the terminal UART on I/O ports `0x00`, `0x01` (receive, status) and `0x04` (transmit). Scanner: ROM `0x0000`–`0x1FFF` and RAM `0x8000`–`0x87FF` ([A5, A6](https://wiki.jamtronix.com/emulator-ii/hardware/index.md#memory-map)); the monitor's serial line on I/O port `0xDE` | code; reported (scanner map: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| J4 | Entry points | both at reset `0x0000`. The debug ROM takes the main boot ROM's socket, so with it fitted the monitor is the whole firmware. The scanner's boot jumps over its monitor at `0x008F`; the monitor's own entry is the fault handler `0x020C`, reached by `RST 38` or NMI | code |
| J5 | Where to start | debug ROM: the command loop `0x0309` and its table, walked down from `0x037A`, and the handlers X1–X11 above, from Set `0x0B55` to Exercise `0x104F`. Scanner: the fault handler `0x020C`, the command loop `0x0092` and its table, walked down from `0x00E2`, the Display handler `0x0103`, and the serial routines `0x0367` (in) and `0x038B` (out) on port `0xDE` | code |
| J6 | Traps | nothing in the stock boot ROMs enters the debug monitor: it is reached only by swapping the chip, and the stock main boot ROMs carry only a floppy loader and error texts, with no labels file here; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) models the stock board. The Test and Exercise commands overwrite memory and disk. No image here holds MIDI code: that is in the disk-loaded OS | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | What each operating system version added between 2.3 and 3.1 |
| Q3 | Which boot ROM a given OS or option (hard disk, CD-ROM) needs |
| Q4 | Whether the scanner ROM's dormant monitor can be reached from outside: its line is bit-banged serial on scanner port `0xDE`, bits 4 (in) and 7 (out), but whether those PIO bits reach a connector is unconfirmed ([SM6–SM8](#e-mus-debug-rom)) |
