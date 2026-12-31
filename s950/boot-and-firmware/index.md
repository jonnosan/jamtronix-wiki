# Akai S950: boot and firmware

## Firmware images

The OS is in two EPROMs; the S900's disk-booted updates are built in (documented; reported:
[Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)). All three were read
([sources.md](https://wiki.jamtronix.com/s950/sources/index.md#firmware-builds-read)).

| ID | Version | Where it lives | What is reported of it | Tag |
|---|---|---|---|---|
| V1 | 1.0a | two 32 KB EPROMs, low and high byte | early units; among the most common | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [polynominal.com](https://polynominal.com/akai-s950)) |
| V2 | 1.2a | as V1 | the other common version | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [polynominal.com](https://polynominal.com/akai-s950)) |
| V3 | 1.2b | as V1 | needed for the IB-109 SCSI board | reported ([polynominal.com](https://polynominal.com/akai-s950), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) (as its SCSI set)) |

No release dates are known. Size and SHA-256 are in [sources.md](https://wiki.jamtronix.com/s950/sources/index.md#firmware-builds-read).

## Interesting strings

From 1.0a, the joined image ([R1](https://wiki.jamtronix.com/s950/sources/index.md#R1)); curated, not every string. Addresses are offsets in the joined
image, which are also the runtime addresses (`0000:0000`, [J3](#J3)). Screen texts are stored as fixed-width runs,
one 40-character display line after another, with `*` before each field the cursor can stop on.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x9FAF | version | AKAI S950 1.0  xxxx Kwords installed … AKAI professional | the start-up screen; the memory size is filled in at `xxxx` ([B1](#B1)) |
| W2 | 0x0513 | debug | DIVIDE ERROR. | a divide fault's message; divide faults go to the trap monitor ([D1](#D1)) |
| W3 | 0x1153 | test mode | 45 46 47 48 … 49 50 51 … L1 L2 L3 … H4 H5 H6, Bad IC##, RAM test, RAM OK | the trap monitor's RAM test: the 2-character chip names it reports, then its messages ([D2](#D2)) |
| W4 | 0x02A6 | menu | PROGRAMS. Scroll with knob. Select with single key … Select with two digits | the program list's help line |
| W5 | 0x1ED0 | menu | *HDunit1 *Park_ *Rename Floppy … *01 VOLUME … *02 *Clear mem & load disk (1), … Load disk (2), Clear prev (3) | the DISK pages, hard disk included ([menu-map S12](https://wiki.jamtronix.com/s950/menu-map/index.md#S12)) |
| W6 | 0x19BB | menu | *01 ME35T Audio trigger to MIDI unit *Send settings _ *Read settings _ | the UTILITY page for the ME35T ([menu-map S6](https://wiki.jamtronix.com/s950/menu-map/index.md#S6)) |
| W7 | 0x5172 | parameters | *01 … PROGRAM … *02 *MIDI prog … *03 KEYGROUP … *Put_ *Get_ … *05 *Soft sample | the EDIT PROGRAM pages ([menu-map S5](https://wiki.jamtronix.com/s950/menu-map/index.md#S5)) |
| W8 | 0x799F | parameters | *14 STRETCH *New name NEW SAMPLE *200% *D-time 1000 *Auto D_ *Mon1/pol2 2 *Do_ | the time-stretch page of EDIT SAMPLE ([menu-map S4](https://wiki.jamtronix.com/s950/menu-map/index.md#S4)) |
| W9 | 0x131D | parameters | *01 Basic MIDI channel … *02 MIDI … TEST … *05 Control by MIDI(1) RS232(2) … RS232 Baud rate 9600 | the MIDI pages; TEST is the test note ([menu-map S7](https://wiki.jamtronix.com/s950/menu-map/index.md#S7), [S8](https://wiki.jamtronix.com/s950/menu-map/index.md#S8), [S11](https://wiki.jamtronix.com/s950/menu-map/index.md#S11)) |
| W10 | 0x9B29 | errors | OOPS! Too many samples in memory. … OOPS! Disk is write-protected. … ENOUGH ALREADY! | the error messages, as on the S900 |
| W11 | 0x47BE | status | Waiting for digital leader | shown while waiting for incoming data; which input is not traced |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the ROM OS starts and announces the machine and its memory | reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| B2 | a disk in the drive at power-on is loaded automatically | documented |
| B3 | a bootable system disk takes over from the ROM OS; removing it and switching off and on again brings the ROM OS back | reported ([S950FX](https://s950fx.com)) |
| B4 | without a disk the unit starts on MIDI channel 1, omni on | documented |

## Reset: a program loader on the MIDI port

The first code to run at reset (ROM `0xFF80`, reached from `FFFF:0000`) is a loader the manuals do not mention, the
same in 1.0a, 1.2a and 1.2b.

| ID | Step | Tag |
|---|---|---|
| L1 | reads the 8255's port B (`0x62`), the key-matrix columns | code; the port's wiring reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| L2 | all ones (no key down): copies the 64 KB ROM to RAM at `0000:0000` and runs it from `0000:0040` | code |
| L3 | anything else: resets the 6850 that serves MIDI (and RS-232), sets it to 8 data bits, no parity, 1 stop, ÷16, reads a 2-byte length (low byte first) and that many bytes into RAM from `0000:0000`, then jumps to `0000:0040` | code |
| L4 | its clock is timer count 8; the baud that gives depends on the timer's input clock, not settled | code (the count); open |
| L5 | to enter it: hold a panel key while switching on | inferred (MAME's model of the matrix) |

The S900 has the same loader on its RS-232 port ([S900](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#reset-a-serial-program-loader)).
Untried.

## Debug monitor on CPU traps

| ID | Item | Tag |
|---|---|---|
| D1 | the image's first bytes double as the interrupt table: divide, single-step, breakpoint, overflow and bound traps (vectors 0, 1, 3, 4, 5) go to one routine (`0x0BA6` in 1.0a and 1.2a, `0x0BA7` in 1.2b); NMI, the port's receive, goes to `0x0F61`, which stores each byte in a ring | code |
| D2 | the routine saves every register to `0000:0100`–`0x0113` and waits for keys: one (internal code `0x0A`) runs a RAM test that names a bad chip (L1–L6, H1–H6, IC45–IC51) or says the RAM is good; one (`0x0D`) returns to the program; others toggle a mode (`0x0F`), call a routine (`0x10`), and take hex digits into an address (`0x20`) | code |
| D3 | nothing in the program raises those traps on purpose: the monitor appears after a CPU fault or a breakpoint, as the S900's | code (vectors); inferred |

No other key held at power-on is documented or reported.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the two EPROMs (1.2b for SCSI) | reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| U2 | boot a system disk; nothing is written to the unit | reported ([S950FX](https://s950fx.com)) |
| U3 | [S950FX](https://s950fx.com) (Mike Feedback, free): a boot disk that makes the S950 a real-time 12-bit processor of its line input, with the sample rate and filter changeable live and an option to switch off the anti-alias filter | reported ([S950FX](https://s950fx.com), [matrixsynth](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html)) |

No Akai boot disk for the S950 is known.

## Ghidra quick start

For your own session on your own copy of the 1.0a image ([R1](https://wiki.jamtronix.com/s950/sources/index.md#firmware-builds-read)); we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s950/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two 1.0a chips joined: 65,536 bytes, SHA-256 `068205e03a3e2a9919c62c3f61e2ba46ac0e52267a1ff052b3407ad57a51fbe1` ([R1](https://wiki.jamtronix.com/s950/sources/index.md#firmware-builds-read)); the labels are 1.0a's | code |
| J2 | Language | `x86:LE:16:Real Mode`, Ghidra's own; the V30 runs it as an 8086 | code |
| J3 | Memory blocks | the whole image at `0000:0000`: at reset the ROM is copied there unchanged and run, so runtime addresses equal image offsets. Before the copy the same ROM answers at `F000:0000`; the shared 6850 serial chip carries MIDI and RS-232 | code |
| J4 | Entry points | reset reaches the loader at `0xFF80` ([the loader](#reset-a-program-loader-on-the-midi-port)); its normal path copies the ROM to segment 0 and runs `0x0040`. Vectors 0, 1, 3, 4 and 5 go to the monitor at `0x0BA7`; NMI, the serial receive, to `0x0F61` | code |
| J5 | Where to start | the SysEx poke `0x9306` and call `0x930c` ([U10, U11](https://wiki.jamtronix.com/s950/midi-undocumented/index.md#U10)) and the receive buffer `0x9d7a`; the trap monitor `0x0BA7` ([monitor](#debug-monitor-on-cpu-traps)) and its RAM test `0x10BA`; for a remote panel, the key-code variable `0x9194` and the screen text near `0x7b62` | code; inferred (`0x7b62`) |
| J6 | Traps | the peek handler (`0e`) is pinned only in the S900's image, so it is not labelled here; `0x7b62` is approximate; `0x12e6`, the sample-dump gate, comes from the shared S900 and S950 reading and was not re-pinned in 1.0a. The monitor runs on a fault or breakpoint only: nothing enters it on purpose | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.0a, 1.2a and 1.2b, and when |
| Q2 | How the ROM recognises a bootable disk |
| Q3 | Which keys reach port B at reset, and the loader's baud rate |
