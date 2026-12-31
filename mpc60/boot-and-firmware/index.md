# Akai MPC60: boot and firmware

## Firmware images

The main program is on four socketed 64 KB EPROMs, read by the 80186 at `0xC0000`–`0xFFFFF`, each pair interleaved even and odd
bytes (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)). The panel processor has its own
program: a mask ROM inside the µPD78C11 and an 8 KB 2764 EPROM (reported: MAME). 2.14 was read here
([sources.md R1](https://wiki.jamtronix.com/mpc60/sources/index.md#R1)): its four chips, each the same as in MAME's `mpc60scsi` set, interleaved into one
262,144-byte image (code). The chips of 1.12 and 2.12 were also checked against MAME's sets, not studied.

| ID | Version | Who | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.0 | Akai | the first release, reviewed in April 1988; sample length 5.2 s, 32 samples | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| V2 | 1.12 | Akai | one of MAME's three sets | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| V3 | 2.12 | Akai | the version 3.10 replaces; MAME's default set | documented ([3.10 overview](https://www.rogerlinndesign.com/support/support-3-10-overview)); reported (MAME) |
| V4 | 2.14 | Akai | 2.12 with SCSI support; the only Akai version shipped with SCSI fitted. Read here: its text gives the version as 2.14 and the copyright as 1987–1991 | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)); reported (MAME); code (the text) |
| V5 | 3.00 | Roger Linn Design | chip labels dated 3 Nov 1995 in the installation sheet | documented |
| V6 | 3.1 (3.10) | Roger Linn Design | MPC3000 features ported back; also runs in the ASQ10 sequencer; manual dated Jan 2002 | documented |
| V7 | 3.10e | Roger Linn Design | the last 3.10 build named in owners' reports | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| V8 | 3.15 ("Vimana"), betas up to B5 | third party | built on 3.10, sold on EPROMs; adds timing values and sample tools | reported ([polynominal.com](https://www.polynominal.com/akai-mpc60/), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |
| V9 | MPC60XL | third party ([12solo](https://mfbeatz.github.io/mpc60xl/)) | an OS mod for 3.15, loaded from floppy or a Gotek, the EPROMs left unchanged; a step grid, a filter and about 30 features | reported ([MPC60XL](https://mfbeatz.github.io/mpc60xl/)) |

SHA-256 of the combined 262,144-byte program images, as published by
[mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md): 2.14
`b283eaf6fd13892c15bd2d2081d9520c0a94d3333218ebaf431e9e593ce1a165`, the image read here (reported; code), 3.10e
`951f1d702daa235e74a44246ab7a015b3acc41b42a5e47ddc19eec1faefa9c9f` and 3.15 B5
`8995715f6297a7e42ddf8f0552d8c2c28d025776ce83a3aa885b1516e717bee9` (reported; not checked here). MAME lists CRC32 and SHA-1 for each chip of 1.12, 2.12 and 2.14.

## Interesting strings

From OS 2.14 ([R1](https://wiki.jamtronix.com/mpc60/sources/index.md#R1)), the four EPROMs interleaved; curated, not every string. Addresses are physical,
with the image loaded at `C000:0000` (file offset + `0xC0000`), as in [J3](#J3). Most text is zero-terminated; the
built-in help text (near `0xCD000`–`0xD3000`) is stored as words mixed with one-byte codes above `0x80`, very
likely a word dictionary (inferred), so it is left out here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xF6EC2 | date | 11/10/91 | a date just before the banner, very likely the build date of 2.14, month first as on the [MPC3000](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#interesting-strings) (inferred) |
| W2 | 0xF6ECB | version, credit | Akai MPC60, Copyright 1987-1991, AKAI ELECTRIC CO., LTD, Version 2.14 | the start-up banner and version ([V4](#V4)) |
| W3 | 0xC0217 | credit | COPYRIGHT (C) 1983 KADAK PRODUCTS LTD. | the AMX kernel's copyright, three times in the image ([B9](#B9)) |
| W4 | 0xF6F0E, 0xFFD7E | loader | Waiting for drive to be ready ..., SYSTEM  SET, SYSTEM  ALL, SYSTEM  SYS | the power-on loading: the auto-load files and the floppy program the loader runs ([B6](#B6), [B2](#B2)); names are stored as 8 + 3 characters |
| W5 | 0xF7D54 | debug | Debug Functions, Date of this version:, Voices Off Insurance:, Help Codes:, Max HiHat Decay:, <sync> <sounds> | the engineering screen's top page ([D1](#D1)) |
| W6 | 0xF7DC1 | debug | Sync Parameters, Btempo:, Tempo:, Htempo:, Exttick:, Inttick:, Pherr:, Syncper:, Frmnum:, Syncin:, Mtccnt: | its sync page ([D2](#D2)) |
| W7 | 0xF7E9D | debug | Sound Data, 1) Sound Directory, 2) Sound Mem Allocation Map, 3) View Sound Memory, strt:, pitch:, lnk: … | its sound memory pages ([D3](#D3)) |
| W8 | 0xF806C | debug | Basebpm=, Tmpofact=, Ctccnt=, Ctct[0].tick= … Ctct[3].tmpo= | its click-track page ([D4](#D4)) |
| W9 | 0xF8176 | menu | Sounds: 1)Sample new sound, 2)Edit a sound, 3)Tune drums, 4)Echo mixer, 5)Assign mix outs, 6)Midi sample dump, 7)Audio trigger, 8)Mixer/hihat/other | the SOUNDS menu |
| W10 | 0xF7823 | menu | Midi: 1)Midi input filter, soft thru, other, 2)External drum triggering, drums chan, 3)Akai ME-35T audio/midi interface, 4)Turn All Notes Off | the MIDI menu |
| W11 | 0xF7A0F | parameters | ME-35T Trigger Interface, Sensitivity:, Capture time:, Recovery time:, 'On' time:, Velocity curve:, <Read from> <Send to> | settings for Akai's ME-35T trigger-to-MIDI unit, read from and sent to it (inferred from the soft keys) ([midi-undocumented R3](https://wiki.jamtronix.com/mpc60/midi-undocumented/index.md#R3)) |
| W12 | 0xFFE65 | errors | ============= System Error ============= Sorry, but a software bug of type … caused all memory to be lost. | the crash screen |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Reset at `0xFFFF0`. In 2.14 a small loader at `0xFE000` up runs first; in 3.10e reset leads to the application at `0xC0000` | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| B2 | **2.14 looks for `SYSTEM.SYS` on the floppy before the application starts**, loads it as an MZ executable (header checked, relocated) and runs it; with none, start-up goes on | reported ([mpc60-dev-tools, 2.14](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md)) |
| B3 | **3.10e searches the floppy for `*.SYS` during its own start-up** and runs it; starting from SCSI skips this | reported ([mpc60-dev-tools, 3.10e](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-310e.md)) |
| B4 | Roger Linn Design's utility disks work through B3: the MIDI File Convert disk replaces the normal functions until the power is cycled without it; another utility rebuilds a damaged floppy directory; they take about 20 s to start | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs), 3.1 manual) |
| B5 | Auto-load (3.1): from a floppy in the drive, the first APS file and its sounds, or up to 8 PGM files, then the first ALL file; with SCSI and no floppy, `STARTUP.APS` and `STARTUP.ALL` from partition A | documented |
| B6 | Auto-load (2.14): `SYSTEM.SET` and `SYSTEM.ALL` from the floppy | reported ([mpc60-dev-tools, 2.14](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md)) |
| B7 | The SCSI bus is scanned at power-on and a hard disk found is made active | documented |
| B8 | 2.14 at reset: `FFFF:0000` holds `BB 06 00 2E FF 2F`, `MOV BX,6` then a far jump through the pointer at `CS:0006`, which is `FE00:1C00` (`0xFFC00`, file offset `0x3FC00`). That code clears the segment registers, sets the stack to `0x2FDC`, writes the 80186's chip-select registers (I/O `0xFFA0`–`0xFFA8`) and sets up the 8255, then starts the rest. That this is the loader region B1 names is inferred from its address | code; inferred |
| B9 | The OS is built on KADAK's AMX multitasking kernel, a commercial real-time kernel: its copyright text is in the image three times | code |

**Power-on keys**: none documented or reported, and none found in the 2.14 code read so far. No test or diagnostic mode
is described in the owner's documents; a service manual exists (see [hardware.md](https://wiki.jamtronix.com/mpc60/hardware/index.md#sources)) but was not read.
The 2.14 code has an engineering screen of its own, below.

## Debug Functions

2.14 holds a screen titled "Debug Functions" (its text at file offset `0x37D54`), with pages of live values printed in the
style of a C debug print. How it is opened was not traced: no key combination is in its text, the keys reach the 80186
through the panel processor, and neither the 3.1 manual nor any other source read names it. Its page titles are the
firmware's own.

| ID | Page | What it shows | Tag |
|---|---|---|---|
| D1 | Top page | the build date, a voices-off safeguard, help codes, the longest hihat decay | code (screen text) |
| D2 | Sync Parameters | live clock and sync values: base, current and held tempo; external and internal tick counts and times; phase error and sync period; frame number and fraction; sync input state and SMPTE; an MTC counter | code (screen text) |
| D3 | Sound Data | 1) sound directory, 2) sound memory allocation map, 3) view sound memory: each sound's start, length, pitch, envelope, level, pan, output and link fields, and the allocation table (status, sound, start, length, address) | code (screen text) |
| D4 | Click track | base tempo, tempo factor, the click-track counters and four click-track entries' tick and tempo | code (screen text) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Replace the four program EPROMs; there is no loader for the resident program. Each new chip's label marks its socket; with the MPC-SCSI board fitted, it folds back to reach them | documented (installation instructions) |
| U2 | Check: the screen should show text at once on power-up; if not, power off and check the chips | documented |
| U3 | System parameters survive in battery-backed memory; OTHER, then Init PAR, puts them back to factory values | documented |
| U4 | Disk-loaded software (B2–B4) changes nothing permanent | documented; reported |

Hardware upgrades:

| ID | Upgrade | What it does | Tag |
|---|---|---|---|
| X1 | EXM003 memory board | sound memory 750 KB → 1.5 MB (13.1 → 26.2 s); later also sold by Mountain International | documented |
| X2 | Marion Systems MPC-SCSI | SCSI hard disk or Zip; needs 2.14 or 3.x | documented |
| X3 | Compact Flash reader kit (JD Wilson, SCSI Card Readers) | a CF card inside on the SCSI option, up to 780 MB; untested by Roger Linn Design | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)) |
| X4 | Floppy emulators (Gotek and similar) | used with MPC60XL; disk images 720 KB | reported ([MPC60XL](https://mfbeatz.github.io/mpc60xl/), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/compatibility.md)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether 1.x and 2.12 also run a `SYSTEM.SYS` at power-on (the 2.14 loader region is reported identical to 2.12's) |
| Q2 | What the service manual's tests are and how they are entered |
| Q3 | The full list of Akai versions between 1.0 and 2.12, and their dates |
| Q4 | How Debug Functions is opened ([D1](#D1)): from a key code the panel processor sends, a menu entry, or not at all on a shipped unit |
| Q5 | What changed between 1.12, 2.12 and 2.14 at the instruction level (the three were not compared) |

## Ghidra quick start

| ID | Row | What to do |
|---|---|---|
| J1 | Image | 2.14: interleave the four 64 KB EPROMs into one 262,144-byte file, the low 128 KB from one even and odd pair and the high 128 KB from the other, in the order of MAME's `mpc60scsi` set; follow MAME's load order by file, because the chips' IC numbers move between versions (2.14's low even chip is IC5, 2.12's is IC2) ([sources.md R1](https://wiki.jamtronix.com/mpc60/sources/index.md#R1)) (code; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| J2 | Language | `x86:LE:16:Real Mode`, built into Ghidra; the 80186 runs 8086 code (code) |
| J3 | Memory blocks | the image at `C000:0000` (physical `0xC0000`–`0xFFFFF`, file offset plus `0xC0000`); RAM `0x00000`–`0x7FFFF` and battery-backed RAM `0xBF000`–`0xBFFFF` (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)); the 80186's own peripheral registers are in I/O space at `0xFF00`–`0xFFFF` (code) |
| J4 | Entry points | reset `0xFFFF0`, an indirect far jump to `0xFFC00` ([B8](#B8)) (code) |
| J5 | Where to start | the SysEx receiver `0xDE758` ([U1](https://wiki.jamtronix.com/mpc60/midi-undocumented/index.md#U1)); the MIDI routine `0xEED76` on the two serial chips (I/O `0x0102`, `0x0120`); the Debug Functions text at file offset `0x37D54` ([D1](#D1)); all named in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mpc60/ghidra-labels.csv) (code) |
| J6 | Traps | the reset code jumps through a pointer, not to a fixed address, so follow `CS:0006`. Interleave before loading, by MAME's file order, not the IC numbers. I/O ports and RAM variables are left out of the labels: ports are in the x86 I/O space, and RAM variables are offsets in a data segment (the SysEx maker byte is at offset `0x53DB`). The code runs under the AMX kernel ([B9](#B9)), so many routines are tasks reached through it, not by direct calls. The panel's µPD78C11 has its own program, not covered, and Ghidra has no module for it (code) |
