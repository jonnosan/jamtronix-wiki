# Akai S900: boot and firmware

## Firmware images

The OS is in two EPROMs, and from ROM version 1.2 a newer OS can be booted from floppy. ROM 1.2a was read (below,
and [sources.md](https://wiki.jamtronix.com/s900/sources/index.md#firmware-builds-read)); other versions and chip details are others' reports.

| ID | Version | Where it lives | What is reported of it | Tag |
|---|---|---|---|---|
| V1 | ROM 1.0, 1.1 | EPROMs | cannot boot an OS from floppy; to use the boot disks a unit needs the 1.2 chips | reported ([polynominal.com](https://www.polynominal.com/site/studio/gear/sampler/akai_s900), [mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |
| V2 | ROM 1.2 (1.2a, 1.2b) | two 27128 EPROMs, low and high byte, 2 × 16 KB | adds one-shot mode, the previous sample's bandwidth display, program change on/off, MIDI loudness, held voices across program changes, and boot from floppy | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)); 1.2a sizes reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| V3 | ROM 1.2c | as V2 | the last known EPROM revision; no changes listed | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| V4 | disk OS 2.0, 2.1 | system floppy | pre-trigger recording, a one-shot mode for drum machines, crossfade looping, filter envelope, automatic start point, velocity release by note on, combining two samples into a velocity crossfade, crossfade curve, velocity time skew, keygroup copy. Akai's SysEx document is written for 2.0 | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)); documented (the SysEx document's version) |
| V5 | disk OS 4.0 | system floppy | all of 2.x, plus compressed samples on disk; reported to give most S950 functions, timestretch included. Akai's last known boot disk; an image travelled with the Atari utility AkaiSeX | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [Wikipedia](https://en.wikipedia.org/wiki/Akai_S900), [mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |

No release dates are known for any version. Size and SHA-256 of the 1.2a set read are in [sources.md](https://wiki.jamtronix.com/s900/sources/index.md#firmware-builds-read).

## Interesting strings

From ROM 1.2a, the joined image ([R3](https://wiki.jamtronix.com/s900/sources/index.md#R3)); curated, not every string. Addresses are offsets in the
joined image, which is also where the OS runs (`0000:0000`, [J3](#J3)). Screen texts are stored as fixed-width
runs, one 40-character display line after another, with `*` before each field the cursor can stop on.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x04E5 | debug | DIVIDE ERROR. | shown on a divide fault, after which the code breaks (INT 3) into the trap monitor ([D1](#D1)) |
| W2 | 0x1015 | test mode | RAM OK, Bad RAM bit DK00, RAM test | the RAM test's messages; that they belong to the trap monitor's RAM test is inferred ([D2](#D2)) |
| W3 | 0x026D | menu | PROGRAMS. Scroll with knob. Select with single key … Select with two digits | the program list's help line ([menu-map S1](https://wiki.jamtronix.com/s900/menu-map/index.md#S1)) |
| W4 | 0x29C8 | menu | *01 Clear memory and load entire disk (ENT) … *08 DISK FORMAT. … *09 Load drum settings (ENT) | the DISK pages ([menu-map S50](https://wiki.jamtronix.com/s900/menu-map/index.md#S50)) |
| W5 | 0x3C8E | menu | Name of sample to be recorded … SAMPLE TYPE: Normal (1), Velocity crossfade … START WITH: any key(1), footswitch(2), audio level(3) | the recording steps ([menu-map S3](https://wiki.jamtronix.com/s900/menu-map/index.md#S3)) |
| W6 | 0x4813 | parameters | *01 … PROGRAM … *09 ENV … *11 WARP … *12 LFO. … *16 OUTPUT | the EDIT PROGRAM pages ([menu-map S25](https://wiki.jamtronix.com/s900/menu-map/index.md#S25)) |
| W7 | 0x578E | parameters | *01 … SAMPLE … *04 REPLAY MODE One shot(1), Looping(2), Alternating(3) … *12 SPLICE ORDER | the EDIT SAMPLE pages ([menu-map S12](https://wiki.jamtronix.com/s900/menu-map/index.md#S12)) |
| W8 | 0x6E78 | parameters | *01 Basic MIDI channel … *02 MIDI … TEST … *05 Control by MIDI(1) RS232(2) … RS232 Baud rate 9600 ACTUAL: | the MIDI pages; TEST is the test note ([menu-map S41](https://wiki.jamtronix.com/s900/menu-map/index.md#S41), [S42](https://wiki.jamtronix.com/s900/menu-map/index.md#S42), [S45](https://wiki.jamtronix.com/s900/menu-map/index.md#S45)) |
| W9 | 0x267E | status | Receiving sample 0123456789 over MIDI., Sending sample … over MIDI. | shown during a sample dump |
| W10 | 0x79A5 | errors | OOPS! Too many samples in memory. … OOPS! Disk is write-protected. … ENOUGH ALREADY! | the error messages |
| W11 | 0x3103 | status | FIXUPS | a disk file's default name, very likely the "fixup" file type (inferred; [file-formats E14](https://wiki.jamtronix.com/s900/file-formats/index.md#E14)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at reset the ROM occupies the top half of the address space, over RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| B2 | with ROM 1.2, a system disk in the drive at power-on is loaded and its OS run; otherwise the ROM's own OS runs | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/), [SuperOS303](https://superos303.com/doc/s900)) |
| B3 | the program can switch the ROM out (media-control port, bit 3), leaving all 1 MB as RAM, which is how a disk OS can replace it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); the purpose inferred |
| B4 | some owners found the 4.0 disk had to be loaded by hand rather than at power-on | reported ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=358772)) |
| B5 | without a disk the unit starts on MIDI channel 1, mode 1 | documented |
| B6 | a fault: all eight function lights flash; a function button returns to normal | documented |
| B7 | after a machine fault the stock OS can enter a service engineer's memory monitor | reported ([SuperOS303](https://superos303.com/doc/s900)); code (1.2a: trap vectors to a monitor, [below](#debug-monitor-on-cpu-traps)) |

## Reset: a serial program loader

The first code to run at reset (ROM `0x7F80`, reached from `FFFF:0000`) is a small loader that the manuals do not
mention.

| ID | Step | Tag |
|---|---|---|
| L1 | sets up the 8255 and reads its port B (`0x62`), the key-matrix columns | code; the port's wiring reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| L2 | port B all ones (no key down): copies the 32 KB ROM to RAM at `0000:0000` and runs it there | code |
| L3 | anything else: sets up the RS-232 port's 8251 (8 data bits, no parity, 1 stop, ×16 clock), reads a 2-byte length (low byte first), then that many bytes into RAM from `0000:0000`, and jumps to `0000:0000` | code |
| L4 | the 8251's clock is timer count 52, which gives 9,615 baud (9600) on the 8 MHz timer clock MAME gives | code (the count); inferred (the clock) |
| L5 | to enter it: hold a panel key while switching on (any key pulls a column low in MAME's model of the matrix) | inferred |

So a program of up to 64 KB can be sent over RS-232 at power-on and run in place of the ROM, with no disk and no
SysEx. Nothing checks what arrives. Untried.

## Debug monitor on CPU traps

| ID | Item | Tag |
|---|---|---|
| D1 | the image's first bytes double as the interrupt table: single-step, breakpoint, overflow and bound traps (vectors 1, 3, 4, 5) go to one routine at `0x0AED`; NMI (vector 2), the MIDI and serial receive, goes to `0x0E2D` | code |
| D2 | the routine saves every register to `0000:0100`–`0x0113` and waits for keys: one (internal code `0x0A`) runs a RAM test (`AAAA` then `5555`, reporting the bad bit), one (`0x0D`) returns to the interrupted program, one (`0x10`) calls a routine not identified | code |
| D3 | nothing in the program raises those traps on purpose: the monitor appears after a CPU fault or a breakpoint, which fits the reported service engineer's monitor (B7) | code (vectors); inferred |

No other key held at power-on is documented or reported.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | ROM: replace the two EPROMs; owners burn 1.2 images onto 27128s | reported ([R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| U2 | disk OS: keep the system disk in the drive at power-on; nothing is written to the unit, and the ROM OS returns when the disk is removed | reported ([S900FX](https://s900fx.com), [SuperOS303](https://superos303.com/doc/s900)) |
| U3 | [SuperOS-900](https://superos303.com/doc/s900) (SuperOS303, current 5.0.1): a replacement OS on a boot disk, needing ROM 1.2. Adds timestretch, zero-crossing snap, memory-sharing chops, portamento, transwave loops, live MIDI control of parameters. Removes the drum trigger board's support, the RS-232 port, compressed saves, the velocity crossfade pages and the service monitor, to keep all 464 KB of sample memory | reported ([SuperOS303](https://superos303.com/doc/s900), [matrixsynth](https://www.matrixsynth.com/2026/08/akai-s900-superos-v40-firmware-update.html)) |
| U4 | [S900FX](https://s900fx.com) (Mike Feedback, free): a boot disk that turns the S900 into a 12-bit real-time processor, line in to mix out at the set rate and filter, with no time limit | reported ([S900FX](https://s900fx.com), [matrixsynth](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html)) |
| U5 | [MADLABZ OS 5.0](https://github.com/nkrypth/madlabz-os-s900-s950) (free): a replacement OS on a boot floppy (`.hfe` and `.img`). Adds timestretch, slicing, tempo-synced LFOs, FAT12 floppies with WAV import, 33 more CCs, MIDI learn and a larger directory (98 objects); removes the RS-232 port, the service monitor, compressed samples, velocity crossfade and ensembles | reported ([nkrypth/madlabz-os-s900-s950](https://github.com/nkrypth/madlabz-os-s900-s950)) |

## Ghidra quick start

For your own session on your own copy of ROM 1.2a ([R3](https://wiki.jamtronix.com/s900/sources/index.md#R3)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s900/ghidra-labels.csv) (15 routines, tables and RAM variables, as segment-0 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | ROM 1.2a: join the low chip ([R1](https://wiki.jamtronix.com/s900/sources/index.md#R1), even bytes) and the high chip ([R2](https://wiki.jamtronix.com/s900/sources/index.md#R2), odd bytes) byte by byte into the 32,768-byte image whose SHA-256 is [R3](https://wiki.jamtronix.com/s900/sources/index.md#R3). No container | code |
| J2 | Language | Ghidra's built-in `x86:LE:16:Real Mode`, compiler spec `default`, raw binary loader; the CPU is a NEC V30, which runs 8086 code | code |
| J3 | Memory blocks | the image at `0000:0000`, where the reset code copies it and the OS runs; an uninitialised RAM block from `0000:8000` to `0000:FFFF` for the variables above the copy. At reset the ROM is also seen at `F800:0000` (mirrored up to `FFFFF`, [A2](https://wiki.jamtronix.com/s900/hardware/index.md#A2)). The I/O ports (the 8255 at `0x60`–`0x66`, the 8251 at `0x58`/`0x5A`) are not memory: Ghidra's x86 has no I/O space, so they show only as `IN` and `OUT` operands | code; reported (the ROM mirror, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| J4 | Entry points | reset at `FFFF:0000` lands on the ROM's last 16 bytes and goes to the serial loader at ROM `0x7F80` ([L1](#L1)–[L3](#L3)), which copies the image to `0000:0000` and jumps there; the interrupt table at `0x0000`: vectors 1, 3, 4, 5 to the monitor `0x0AED`, NMI (vector 2) to the MIDI receive `0x0E2D` ([D1](#D1)) | code |
| J5 | Where to start | the ring consumer `0x1C2F` and the SysEx opcode table `0x1279`; the peek, poke and call handlers `0x27F4`, `0x26E8`, `0x26F8` ([U1](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#U1)–[U3](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#U3)); the sample-dump parser `0x2108` and its gate `0x12E6`; the debug monitor `0x0AED` | code |
| J6 | Traps | Ghidra does not follow the far jump from the loader into the RAM copy, so auto-analysis stops early: start functions by hand from the J4 and J5 addresses; the image's first bytes are both the interrupt table and part of the program; some RAM variables sit inside the copied image and keep their ROM byte, so a "constant" there may be a variable | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.0, 1.1, 1.2a, 1.2b and 1.2c, and when each was issued |
| Q2 | How the ROM decides to boot from disk: which file or block it looks for |
| Q3 | Which keys reach port B at reset, and the loader's real baud rate |
| Q4 | Whether disk OS 2.0 existed beside 2.1, or 2.1 is the only 2.x disk in circulation |
