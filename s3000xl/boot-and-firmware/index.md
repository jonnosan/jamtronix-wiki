# Akai S3000XL family: boot and firmware

## Firmware images

The S3000XL's OS 2.00 ROM was read for these pages ([sources.md](https://wiki.jamtronix.com/s3000xl/sources/index.md#R1)); no copy issued by Akai was found online. The 512 KB image holds the OS in its upper 256 KB (physical `0xC0000`–`0xFFFFF`); the lower 256 KB is all `FF` (code). A 256 KB file of the OS alone also circulates; it is not the whole ROM image and doesn't match MAME's set (code).

| ID | Model | Version | Where it lives | Tag |
|---|---|---|---|---|
| V1 | S3000XL | 1.06, 1.50, 2.00 | a 512 KB ROM | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| V2 | CD3000XL | 2.00 | a 512 KB ROM | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| V3 | S2000 boot ROM | "ver 1.0" and "ver 1.5" in MAME; the service manual's parts list names "S2000 V1.02" | a 32 KB EPROM, IC12 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V4 | S2000 OS | 2.00, the last; no other version listed | a file named `OS`, type `0x63`, 256 KB, on floppy or hard disk | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V5 | S3200XL | not stated; it has the XL's 4 Mbit system ROM | — | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| V6 | OS 2.00 | carries the internal number `0x11` (17) in the S2000's file, and an S3000XL reports `00 11` in STAT | — | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)); the same number, inferred |

The S2000's OS image has no plain 8- or 16-bit checksum, ends in about 159 symbol names, and holds the SCSI inquiry text and a
set of flash-card messages (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)).

## Interesting strings

From the S3000XL's OS 2.00 ROM ([R1](https://wiki.jamtronix.com/s3000xl/sources/index.md#R1)); curated, not every string. Addresses are physical, file offset
plus `0x80000`, as in the rest of this folder ([J2](#J2)). Screen texts are broken up by bytes `0x80`–`0x8F` that very
probably place the text on the LCD (inferred), and end in `0xFF`.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xC6978 | version | AKAI EMI, S3000XL SAMPLER, 2.00 | very probably the SCSI inquiry answer: maker, product, version, as the S2000's ([midi-undocumented R1](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#R1)); inferred |
| W2 | 0xC0500 | errors | Error - Invalid Hardware Configuration, stack overflow | start-up and run-time faults |
| W3 | 0xC625C | loader | OPERATING SYSTEM XX.XX | the OS as an item to save or load, with its version filled in (inferred) |
| W4 | 0xF68CD | test mode | Testing Memory..., okay, FAILED!!!, testing XX Mword | the wave memory test's screens ([K4](#K4), [K2](#K2)) |
| W5 | 0xFA639 | test mode | SHORTED ADDR?, R/W ERRORS, NO CARD ?, NOT TESTED | memory test results per bank (inferred) |
| W6 | 0xFCA36 | debug | AX SI CS ZCSOAPDIT BX DI DS CX BP ES BRK DX SP SS IP; GO LINE STEP Bcyc BPon Boff ADDR | a CPU debugger screen: the registers, the flags, and keys to run, step, set breakpoints and look at or change memory; the same code as the S1000's ([s1000 W5](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#W5)); not called directly and not in the boot vectors, but the panel's dispatch is indirect, so a hidden page may still reach it; how is not known |
| W7 | 0xFCBF7 | debug | REPNZ, REPZ, PUSHA … [BX+SI], ROLRORRCLRCRSHLSHR | an x86 instruction-name table, very probably the debugger's disassembler (inferred) |
| W8 | 0xF65E0 | errors | No Flash ROM fitted!, ERROR - Flash ROM is not formatted!, Warning - Flash jumpers incorrectly set, Flash ROM format completed. | flash-card messages ([K4](#K4)) |
| W9 | 0xC6475 | menu | DESTROY ALL FLASH ROM DATA ??, COPY FLASH SAMPLE TO WAVERAM?, Arrange FlashROM to do SAVE? (0xC71F0) | flash-card prompts ([file-formats M2](https://wiki.jamtronix.com/s3000xl/file-formats/index.md#M2)) |
| W10 | 0xFD554 | menu | MIDI SONG PLAY, BAR BEAT TEMPO, LOAD MIDI-FILE (DOS-FD) (0xFD5CF) | the Standard MIDI File player ([file-formats M5](https://wiki.jamtronix.com/s3000xl/file-formats/index.md#M5)) |
| W11 | 0xF9418 | test mode | MIDI NOTE TRANSMIT TEST | a page that sends a test note (inferred) |
| W12 | 0xF6210 | status | ME-35T MIDI IN & OUT MUST BE CONNECTED! | a page that needs Akai's ME-35T trigger-to-MIDI unit attached (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | S2000: the 32 KB boot chip runs at `F800:0000`, copies itself to RAM, and waits on the LCD's busy flag (it hangs with no LCD fitted) | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| B2 | S2000: it loads the first 256 KB of the OS file to `5000:0000`, copies it to 0 and jumps to `0:0050`; no checksum check was found. Loading from floppy takes about 30 seconds | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| B3 | S2000: the OS can be saved to a hard disk (GLOBAL, the format page, then SAVE, System) and then starts from it with no floppy in the drive; it searches for an Akai SCSI disk at start-up | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| B4 | S3000XL: with no OS floppy in the drive, a disk OS at SCSI ID 5 starts in place of the ROM's; tried with ROM 1.50 | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| B5 | The OS reads the memory boards' identity at start-up, as on the S3000 ([S3000 family](https://wiki.jamtronix.com/s3000/boot-and-firmware/index.md#boot-sequence)) | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| B6 | S3000XL 2.00: the reset vector (`FFFF:0000`) jumps far to `E41E:0000`; the OS block at `C000:0000` starts with a jump over its header to `C000:0053`, which clears interrupts and the direction flag, sets DS, ES and SS to 0 and SP to `0x300`, and installs far vectors. The OS then runs from the ROM; nothing copies it to RAM | code |

### Hidden modes

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | S2000: hold PAGE UP while switching on | wave memory test | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K2 | S3000XL, CD3000XL: after booting, MARK/# and NAME together (every LED lights), then +/< | wave memory test | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K3 | S3200XL | not described; probably as K2 | inferred |
| K4 | S3000XL 2.00: the memory test's screens ("Testing Memory...", at `0xF68CD`) and flash-card service messages ("Flash ROM is not formatted", a format-completed message, a header error) are in the image | what calls them was not traced | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **S2000**: the OS comes from a floppy (or a saved copy on a hard disk) at each start, so an update is a new OS disk. Akai's stock OS 2.00 is the last | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| U2 | **XL models**: replace the 512 KB ROM, or start a disk OS (B4). Nothing writes to the ROM, so removing the disk returns the stock OS | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| U3 | **LA S3000XL** ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)): an extended OS made in the browser from the owner's OS 2.00 (a disk the unit saved its OS to, or a 512 KB ROM image), written as a hard-disk image for a SCSI emulator at ID 5. Adds a record page with rates from 7 to 44.1 kHz and 4 to 16 bits, zone setting from a MIDI keyboard, hit detection, printed reverb and delay | reported ([LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| U4 | **Rosetta OS** ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS); older floppy-only version [yuyoi/Akai-S2000-Rosetta-OS-Legacy](https://github.com/yuyoi/Akai-S2000-Rosetta-OS-Legacy)): a patch kit for the owner's S2000 OS 2.00 floppy, booted from a floppy emulator. Effects on the voice chip's delay line without an EB16, a lab SysEx, 64 KB of extra code loaded after boot, and with added hardware a colour screen and a phone panel over SCSI | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)) |
| U5 | Hardware: SIMMs, FMX008 flash, EB16 effects, IB304F filter, IB208P outputs and digital I/O (S2000) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), [Wikipedia](https://en.wikipedia.org/wiki/Akai_S3000)) |

## Ghidra quick start

All rows: code (our reading of the S3000XL's OS 2.00 ROM), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | S3000XL OS 2.00, the whole 512 KB ROM (524,288 bytes; SHA-256 in [sources.md](https://wiki.jamtronix.com/s3000xl/sources/index.md#R1)), not the 256 KB OS-only file |
| J2 | Language | `x86:LE:16:Real Mode` (built into Ghidra), loaded at `8000:0000`, so a physical address is `0x80000` plus the file offset |
| J3 | Memory blocks | ROM `0x80000`–`0xFFFFF` (the OS in `0xC0000`–`0xFFFFF`; the lower half is `FF`); RAM `0x00000`–`0x7FFFF` and `0x180000`–`0x1FFFFF` ([hardware.md](https://wiki.jamtronix.com/s3000xl/hardware/index.md#memory-map)). The chips are in the x86 I/O space ([Chips](https://wiki.jamtronix.com/s3000xl/hardware/index.md#chips)) |
| J4 | Entry points | reset `FFFF:0000` → `E41E:0000` (physical `0xE41E0`); the OS block's start `C000:0000` → `C000:0053` ([B6](#B6)) |
| J5 | Where to start | the MIDI receive: the ring buffer is emptied at `0xD6D80` and each byte parsed at `0xD6D9C`; SysEx bytes go through `0xD6E17` to the handler named at RAM `0x7C76`; the state handlers lie in `0xD7000`–`0xD8C00`; the command check for `47`/`46` is at `0xD402B`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s3000xl/ghidra-labels.csv) |
| J6 | Traps | the code runs from ROM, so don't load it as a copy in RAM; don't seed the blank lower half; analysis from reset finds only part of the code (the SysEx code in segment `D000` was read as flat 16-bit code); the RAM labels assume DS = 0, as the start-up code sets it; the I/O ports are not in the labels file, since they are in the x86 I/O space |

## Open questions

| ID | Question |
|---|---|
| Q1 | How the XL's ROM decides between its own OS and a disk OS: by version, or whenever a disk OS is found |
| Q2 | What changed between 1.06, 1.50 and 2.00 |
| Q3 | Whether the S2000's boot chip can start an OS from a flash card |
| Q4 | Whether 2.00 has service pages beyond the wave memory test, and how the flash-card service path is reached |
