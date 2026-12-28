# Akai S5000 and S6000: boot and firmware

## Firmware images

OS v2.14 was read off line ([sources.md](https://wiki.jamtronix.com/s5000/sources/index.md#firmware-builds-read)); addresses in this folder are file offsets
in the v2.14 image, read as relative code structure ([L7](#L7)). The other versions below are known from documents and reports.

| ID | Version | Date | What is known | Tag |
|---|---|---|---|---|
| V1 | 1.00 | 1998 | the version reviewed; 1.01 followed, fixing the sustain pedal and the second MIDI port | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| V2 | 2.0 | 25 Aug 2000 | support for the IB-S56USB board and ak.Sys | documented ([OS 2.0 announcement](https://archive.org/details/akai-s-5000-s-6000-release-announcement-os-v-2.0-s-56k-v-20-8-25-2000)) |
| V3 | 2.1x | 2001 | more ak.Sys support and a disk browser | reported ([Harmony Central](https://www.harmonycentral.com/news/uncategorized/akai-s5000s6000-v21-offers-extensive-new-features-r7634/)) |
| V4 | 2.12 | 11 Oct 2001 | a maintenance release after 2.11a, with no change to operation | documented (Akai's V2.12 notes, copy at [manualmachine.com](https://manualmachine.com/akai/akaiprofessionals6000/27244599-akai-s5000-s6000-v212-operating-system-upgrade); seen in an excerpt) |
| V5 | 2.14 | not found | the last Akai release; both third-party systems build on it. A maintenance release fixing a crash on MIDI Continue, by the release note that comes with it; the image read here | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)); reported (the release note); code (the image) |
| V6 | MADLABZ OS 2.15 | Dec 2026 | third party: 50 fixes, built from a rebuilt source of 2.14 whose functions compile 97 % byte-identical to Akai's | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| V7 | S56K Expanded Edition V1.2 | Nov 2026 | third party: auto sampling and auto looping added to 2.14; the version field still reads 2.14 | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) |

The image is one 1,048,576-byte file for both models, written to flash (reported:
[Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)).

### The OS v2.14 image

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Size, start | 1,048,576 bytes (1 MiB). The first word is `0x00000400`; an ASCII banner at `0x10` calls the file a self-loading, MS-DOS-compatible recovery disk for the "AKAI S4000/S6000" | code |
| L2 | What it is | the whole file is the self-loading OS, not a disk with a filesystem: there is no FAT volume in it to extract files from. The `FAT12`, `FAT16`, `FAT32`, `NO NAME`, `AKAI PRO` and `S5000DISK-A` strings are the OS's own constants for handling DOS disks (`S5000DISK-A` is the volume label it writes to DOS media), and an `MZ` at `0x36898` is data that happens to read that way: its header fields are meaningless and no executable follows | code |
| L3 | Layout | a header at `0x0`; a 386 interrupt descriptor table at `0x400` ([hardware.md](https://wiki.jamtronix.com/s5000/hardware/index.md#interrupts)); a dense code and data block from about `0x8000` to `0x98000`; a resource and string region from about `0xa0000` to `0xe8000` | code |
| L4 | Packing | none: the code block is plain, uncompressed 32-bit x86 code. "Self-loading" means it copies itself to RAM | code |
| L5 | Build | a debug build of a C/C++ program: source paths `c\common.c`, `c\alloc.c`, `c\diskcmd.c`, `c\diskdma.c`, `c\dosdisk.c`, `c\cpluslib.c`, `c\dos_boot.c` and `cpp\new_del.cpp` (DOS-style paths, a C++ runtime), and the markers `**DebugSegment**`, `Debug exception` and `Untested` | code |
| L6 | Names | internal codename `AKAI S56K`; product strings `AKAI S5000`, `AKAI S6000`, `AKAI S5000 Midi Stereo Digital Sampler`, `AKAI S6000 Midi Stereo Digital Sampler`, `AKAI Professional M.I. Corp`, `AKAI EMI`; `S4000   BINFAT12`, the OS file's 8.3 name and the FAT type label on a DOS recovery disk | code |
| L7 | Addresses | addresses in this folder are file offsets in the image. Read as relative x86-32 structure, the code is consistent: functions, `call rel32` targets and jumps within a function resolve when a file offset is taken as the address. Relative control flow does not depend on the load base, and the interrupt table's offsets are relative to a segment, so neither fixes the load base. The code base is not 0: at file offsets `0x8940c` and `0x89421`, which the SysEx dispatcher uses as table addresses ([X6](https://wiki.jamtronix.com/s5000/midi-documented/index.md#X6)), the image holds code, not tables. The string section is placed: it loads at virtual = file − `0x97998`, found by assert and string-pointer clustering (under that delta 140 immediates in the code land on string starts, against 34 for the next candidate; the `ak.Sys` string at file `0xf0f16` is then virtual `0x5957e`). That delta applies to the string section only: it puts virtual `0x8940c` past the end of the image, so the code section and the opcode value table lie in sections with other deltas. The code section's delta, where the opcode value table sits, and the run-time load base are not established | code |

### Tasks in the OS

The OS runs on a real-time kernel with named task control blocks (`TCB_`), queues (`QCB_`), resources (`RCB_`) and a
mailbox (`TMB_`). The names are in the image; what each task does is read from its name, except where another row
says so.

| ID | Group | Names | Tag |
|---|---|---|---|
| K1 | Start, editing, control | `TCB_STARTUP`, `TCB_EDIT`, `TCB_CONTROL`, `TCB_DISPATCH`, `TCB_XDISPATCH`, `TCB_AUX1`, `TCB_LEDFLASH` | code |
| K2 | Sound and samples | `TCB_WAVESCRUNGE`, `TCB_WAVECOMPACT`, `TCB_FILTER`, `TCB_FXSERVICE`, `TCB_DBSR`, `TCB_VBSR` | code |
| K3 | MIDI | `TCB_MIDI`, `TCB_MIDIMONITOR`, `QCB_MIDIMONITOR`, `RCB_MIDI`, `RCB_MIDITX` | code |
| K4 | SysEx pipeline | `TCB_SYSEX` and `TCB_SYSEXMONITOR` feed `QCB_SYSEX`; `RCB_SYSEXPROC` processes, `RCB_SYSEXREPLY` replies ([midi-documented.md](https://wiki.jamtronix.com/s5000/midi-documented/index.md#X4)) | code |
| K5 | MIDI song files | `TCB_SMFPLAY`, `TCB_SMFSERVICE`, `QCB_SMFSERVICE` ([midi-documented.md](https://wiki.jamtronix.com/s5000/midi-documented/index.md#Y2)) | code |
| K6 | USB | `TCB_USB`, `TCB_USB_MIDITX`, `TCB_USBMONITOR`, `RCB_USBTX` ([midi-undocumented.md](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#the-aksys-usb-surface-in-os-214)) | code |
| K7 | PC host | `TCB_PCOMMAND` with `RCB_PCDEBUG` and `RCB_PCKEY`: the channel the ak.Sys editor-librarian uses | code; inferred (its use by ak.Sys) |
| K8 | Disks, memory | `TCB_SCSI_BACKUP`, `RCB_SCSI`, `TMB_SCSI`, `RCB_MALLOC` | code |

### Test surface in the image

| ID | Item | What it is | Tag |
|---|---|---|---|
| T1 | `MEMORY TEST`, `Testing SIMM memory slots…`, `SIMMs memory test complete` | a memory test of the SIMM slots, reached from a menu | code |
| T2 | `TEST TONE` | a test tone, reached from a menu | code |
| T3 | `RCB_PCDEBUG`, `**DebugSegment**`, `Debug exception`, `TCB_SYSEXMONITOR`, `TCB_USBMONITOR` | a developer debug surface, separate from the menus | code |

The memory test and test tone are user pages reached from the menus, not a gated service mode. There is no hidden
service mode: no key held at power-on and no service SysEx was found. The handlers behind these pages and monitors
were not traced.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on, an OS file found on a floppy is booted instead of the one in flash; the boot screen shows its version | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md), [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| B2 | the floppy-booted OS then asks whether to write itself to flash (Write Flash OS); NO runs it for this session only | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| B3 | without a floppy, the OS in flash starts | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| B4 | **how B1 works**: a message in the image describes a signature at the start of sector 0 of a recovery disk: when the boot block in the flash ROM is intact and such a disk is in the drive at power-up, the boot block finds the signature and runs the OS code from the disk's sectors 1, 2, 3 and on instead of the code in flash. The boot block is not in the 1 MiB image; the image is the payload it loads from such a disk | code (the message in the image) |
| B5 | the OS runs in 32-bit protected mode, with its own interrupt descriptor table ([hardware.md](https://wiki.jamtronix.com/s5000/hardware/index.md#interrupts)) | code; inferred (from the table) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | **floppy**: copy the OS file to a floppy (as a file, not a disk image), insert it and switch on, then answer YES to Write Flash OS. Don't switch off while it writes | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), floppy updates) |
| U2 | **USB**: from OS 2.0, with the IB-S56USB board, Akai's ak.Sys OS Loader writes a new OS; ak.Sys 1.70 works only with OS 2.10 or later | documented (ak.Sys 1.70 user's guide, copy at [manualmachine.com](https://manualmachine.com/akai/aksys/14938673-operators-manual); seen in an excerpt, not read in full); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-z8), ak.Sys as an OS updater) |
| U3 | a third-party Windows updater also writes the OS over USB, and checks the file's SHA-256 against the images it knows (2.14 and its own) | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| U4 | recovery: going back to a stock OS is the same procedure with a stock OS floppy | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)) |
| U5 | the OS update can replace stored settings | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |

Since a floppy-booted OS can run without being written to flash (B2), and the code that looks for it is a boot block that the OS
image does not contain (B4), an OS that fails in flash can be started again from a floppy as long as the boot block
is intact (inferred). Whether Write Flash OS or the ak.Sys loader ever rewrites the boot block was not found.

### Custom builds

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Route in | a custom OS could plausibly be delivered the same way, as a recovery disk booted by the flash boot block (B4), apparently without rewriting the boot block; written to flash only if the user answers YES (B2). Whether a normal flash update ever rewrites the boot block is not established ([Q2](#Q2)) | code (the message); inferred (the route) |
| C2 | Toolchain | the code is plain 32-bit x86 (L4); Ghidra's built-in `x86:LE:32` language covers it. The OS was built with Watcom ([P1](https://wiki.jamtronix.com/s5000/hardware/index.md#P1)) | code; reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), the compiler) |
| C3 | Existing builds | MADLABZ OS 2.15 and S56K Expanded Edition already install this way ([V6](#V6), [V7](#V7)) | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) |

## Ghidra quick start

For your own session on your own copy of OS 2.14 ([R1](https://wiki.jamtronix.com/s5000/sources/index.md#R1)). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/s5000/ghidra-labels.csv) (47 routines, tables and globals), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its addresses are **file offsets**: the run-time load base is not pinned yet (J6).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 1,048,576-byte OS image, loaded as it is: the whole file is the self-loading OS that the flash boot block loads from the recovery disk, not a disk volume | code |
| J2 | Language | Ghidra's built-in `x86:LE:32:default`, raw binary loader, base 0, so Ghidra addresses equal file offsets | code |
| J3 | Memory blocks | 32-bit protected-mode code, one flat image: a header at `0x0`, a 386 interrupt descriptor table at `0x400` (8-byte gates, selector `0x48`), code and data from about `0x8000` to `0x98000`, read-only data and strings from about `0xa0000` to `0xe8000`. A PC-architecture x86 with no fixed peripheral map to create | code |
| J4 | Entry points | no clean reset vector to seed from: the gates at `0x400` hold the interrupt handlers; seed analysis from the SysEx receive parser `0x84502` and the `5E` processor `0x8d4dc` | code |
| J5 | Where to start | the SysEx receive parser `0x84502` (its manufacturer check at `0x845ca`), the `5E` processor `0x8d4dc`, frame decode `0x8d510`, subcommand classify `0x8d557`, the switch at `0x8d6b6` with its value table `0x8940c` and jump table `0x89421`, the reply builder `0x869ec`, the MIDI file player `0x288c0`, and the ak.Sys mode setup `0x911c8` with its table `0x572ce`; the 17 handler routines are in the labels file | code |
| J6 | Traps | the run-time base is not 0 and not yet known (one candidate offset proved false), and the string section has its own offset, run-time = file − `0x97998`; the `5E` jump table points into the middle of handlers, so the subcommand byte values are still unknown; a linear sweep loses sync on data, so disassemble each handler from its own start | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The main processor's part number (32-bit x86, [hardware.md](https://wiki.jamtronix.com/s5000/hardware/index.md#P1)) and the voice-engine chip |
| Q2 | Whether a flash update ever rewrites the boot block (B4), and what the boot block checks besides the sector-0 message |
| Q3 | Dates of 2.13 and 2.14, and what changed in each |
| Q4 | Whether any key held at power-on does something |
| Q5 | The handlers behind the memory test, the test tone and the debug surface (T1 to T3) |
