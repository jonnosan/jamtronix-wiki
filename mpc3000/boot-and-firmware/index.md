# Akai MPC3000: boot and firmware

## Firmware images

3.12 was read here: its two 262,144-byte halves, the low (even) and high (odd) bytes, interleaved into one 524,288-byte image ([sources.md R1](https://wiki.jamtronix.com/mpc3000/sources/index.md#R1)); each half is the same as in MAME's 3.12 set. The other sizes and versions are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) lists; hashes are in MAME's driver.

| ID | Version | Chips | What is known | Tag |
|---|---|---|---|---|
| V1 | 3.0 | — | the version the May 1994 manual describes; reviewed in October 1994 | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc3000)) |
| V2 | 3.10 | two 27C020, 262,144 bytes each, low and high bytes | adds MIDI files, S1000/S3000 sample loading, several SCSI devices without a restart, MMC, MTC out, Sample Dump, faster hard disk saves | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); documented (the 3.1 update manual's features; that 3.1 is 3.10 is inferred) |
| V3 | 3.11 | as V2 | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| V4 | 3.12 | as V2 | MAME's default; the newest Akai version found | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| V5 | Vailixi 3.50 | as V2, fitted in place of Akai's | third party, EPROMs only; the version on the boot screen, more system information, sample editing while playing, more timing-correct and swing values, MIDI clock and MTC on all four outputs, a rewritten SCSI engine with a disk copier and low-level format, full use of 32 MB; fixes to MIDI input, long recordings and disk noise. The product page names Mansell Labs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), [mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)) |
| V6 | panel 1.0 | one 27C256, 32,768 bytes | the µPD78C10's program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

## Interesting strings

From OS 3.12 ([R1](https://wiki.jamtronix.com/mpc3000/sources/index.md#R1)), the two EPROM halves interleaved; curated, not every string. Addresses are
physical, with the image loaded at `0x80000` (file offset + `0x80000`), as in [J3](#J3). Most text is
zero-terminated; the drum names in W8 are 11-character fields padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xA118C | version, credit | Akai MPC3000, Copyright 1987-1996, Akai Electric Co., LTD, Version 3.12 ( | the start-up banner and version ([V4](#V4)) |
| W2 | 0xA067C | date | 03/24/97 | a date with no label beside it, very likely the build date of 3.12 (inferred) |
| W3 | 0xFB005 | credit | COPYRIGHT (C) 1983 KADAK PRODUCTS LTD. | the real-time kernel's copyright, twice in the image; the OS runs on KADAK's AMX kernel, as the [MPC60's](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#B9) does (inferred from this text and an `AMX timer` line) |
| W4 | 0xA11D3 | loader | Searching floppy for startup files..., Searching SCSI for hard disk... <Cancel>, Loading files ..., STARTUP ???????? | the power-on loading ([B2](#B2), [B3](#B3)) |
| W5 | 0xF8125 | loader | MPC-3000 BIOS 03/23/96 | a start-up line naming the low-level code and its date; it ends in a carriage return and line feed, as text for a terminal would (inferred); where it is sent was not traced |
| W6 | 0xF99C1 | errors | ============= System Error ============= Sorry, but a software bug of type … caused all memory to be lost. | the crash screen ([README F9](https://wiki.jamtronix.com/mpc3000/index.md#F9)) |
| W7 | 0xA2427 | menu | 1.A sequence, 2.All seqs & songs, 3.A sound, 4.A program, 5.All programs, 6.System parameters, 7.Load,erase,rename, 8.Load S3000 disk, 9.Copy,format,other, 0.Select disk | the disk menu's items |
| W8 | 0xA0C21 | voices | ACOUS BASS, BASS DRUM 1, SIDE STICK, ACOUS SNARE, HAND CLAP … LO WOOD BLK, MUTE CUICA, OPEN CUICA | the General MIDI drum names, used for note names (inferred) |
| W9 | 0xA0A2D | voices | HIHT, SNR1, SNR2, BASS, TOM1 … TOM4, RID1, RID2, CRS1, CRS2, PRC1 … PRC4 | 4-letter pad sound names |
| W10 | 0xA3E9C | loader | Load MPC60 SET or ST1 File, Load MPC60 SEQ File, Load MPC60 ALL File | loading the MPC60's files; their sounds are converted on loading |
| W11 | 0xA5945 | menu | <Init PAR><Rec 16 Chs><Version>, Initialize Parameter File Data | soft keys on the screen with the foot switch and free memory settings; one shows the version |
| W12 | 0xA2190 | debug | Debug Functions | a read-only diagnostics screen (build date, stack and timer counters); its drawing routine `0xB4FC0` has no caller, so it cannot be reached |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the OS runs from the EPROMs; Akai's own versions need no disk to start | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); code (3.12: no copy to RAM, code at `0x80000` up) |
| B5 | 3.12 at reset: `FFFF:0000` holds `EA 00 00 F0 FF`, a far jump to `FFF0:0000` (`0xFFF00`); that code first writes the V53's own peripheral registers (I/O `0xFFE0`–`0xFFFF`), then starts the rest | code |
| B2 | with a floppy in the drive at power-on, the first `.APS` file is loaded with its sounds; with none, up to 24 `.PGM` files; then the first `.ALL` file | documented |
| B3 | with no floppy and a SCSI hard disk, `STARTUP.APS` (with its sounds) and `STARTUP.ALL` are loaded from partition A | documented |
| B4 | with a floppy (or Gotek image) holding an OS file (`STARTUP.SYS`) in the drive at power-on, that OS is loaded and run in place of the EPROMs' own; it is looked for on the floppy only, not on SCSI | reported ([3K PLUS on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/3k-plus), [SPODMOD on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/spodmod-mpc3000xl), [Deep88](https://www.deep88.com/vibecod/mpc3000/)) |

No key held at power-on, test mode or diagnostics was found in the manual, the service manual or any other source read, nor in the 3.12 code: its only reachable service text is the crash screen's line sending the owner to a service centre. A "Debug Functions" screen is in the image (`0xA2190`), read-only diagnostics with a build date of 03/24/97, but its drawing routine (`0xB4FC0`, the string's only reference at `0xB4FC7`) has no caller: dead code (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the two OS EPROMs: Akai's only route; no Akai update disk is known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); inferred |
| U2 | third-party OS chip sets go in place of Akai's: Vailixi 3.50, [SPODMOD](https://www.mpc3000xl.com/) EPROM 1.1, and the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/)'s LS and MS pair | reported ([mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000), [SPODMOD](https://www.mpc3000xl.com/), [Deep88](https://www.deep88.com/vibecod/mpc3000/)) |
| U3 | a third-party OS on a boot floppy or Gotek image, loaded at each power-on ([B4](#B4)) and gone when the disk is removed: the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/) Floppy 1.0 (on Vailixi 3.50 only) and [3K PLUS](https://altstrument.org/firmware/akai-mpc3000/3k-plus) | reported ([Deep88](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/), [3K PLUS on altstrument.org](https://altstrument.org/firmware/akai-mpc3000/3k-plus)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a test mode exists, as on the [MPC2000](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#boot-sequence): none in 3.12's text or found in its code; the panel processor's own program was not read |
| Q2 | What changed in 3.11 and 3.12 |
| Q3 | Whether Vailixi 3.50 changes any MIDI message handling beyond what its product page lists |

## Ghidra quick start

| ID | Row | What to do |
|---|---|---|
| J1 | Image | OS 3.12: interleave the low-byte EPROM (even addresses) and the high-byte EPROM (odd) into one 524,288-byte file ([sources.md R1](https://wiki.jamtronix.com/mpc3000/sources/index.md#R1)); a far jump at file offset `0x7FFF0` confirms the order (code) |
| J2 | Language | `x86:LE:16:Real Mode`, built into Ghidra; the V53 runs 8086 code (code) |
| J3 | Memory blocks | the image at `8000:0000` (physical `0x80000`–`0xFFFFF`, the EPROMs' upper copy; [A1](https://wiki.jamtronix.com/mpc3000/hardware/index.md#A1)); RAM `0x300000`–`0x3FFFFF` and battery-backed RAM `0x500000`–`0x500FFF` lie above 1 MB, reached through the V53's extended addressing (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| J4 | Entry points | reset `0xFFFF0`, a far jump to `0xFFF00` ([B5](#B5)) (code) |
| J5 | Where to start | the MIDI receive dispatcher `0xDAE36`; the event framer `0xDCE14`, which writes the Akai ID `47`; the universal SysEx branch `0xF13AE`; the command-letter dispatcher `0xDF14A` ([C2](https://wiki.jamtronix.com/mpc3000/midi-undocumented/index.md#C2)); all in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mpc3000/ghidra-labels.csv) (code) |
| J6 | Traps | the reset vector's segment is `FFF0`, not `F000`: starting at `0xF0000` lands in an unrelated routine. The two EPROMs must be interleaved before loading. Ghidra cannot decode some V53-only instructions and warns; the listing is sound. I/O ports and RAM variables are left out of the labels: ports are in the x86 I/O space, and the RAM variables are offsets in a data segment not pinned here, which in a flat load would land on the EPROMs' lower copy. The panel's µPD78C10 has its own image, not covered (code) |
