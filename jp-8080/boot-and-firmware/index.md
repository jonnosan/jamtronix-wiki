# Roland JP-8080: boot and firmware

From a read of two builds, JP-8000 1.05 (the main target) and JP-8080 1.04 (cross-checked), and from the documents and projects named in each row. The two models share one firmware family: the same internal codename (`JD-4 VER1.00 '96`), the same interface string tables and the same self-test (code). Addresses are the JP-8000 1.05 image's unless a row says otherwise. Builds are in [sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read).

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | one image at address 0 of the H8/3002: 512 KB on the JP-8000; on the JP-8080, 1 MB of program space (reported) and a 917,504-byte image read (`0xE0000`), so whether the top 128 KB is blank or was not read is open; plain code and data, with no wrapper, packing or encryption; the self-test names a flash ROM, and the code holds strings for exchanging the ROM | JP-8000: 1.05 the last; JP-8080: 1.04 the newest named | image read: code; 1 MB reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)); 1.05 documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)); 1.04 reported ([jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)) |
| V2 | Factory sounds | inside the program image: the patches, then the performances (JP-8000); the JP-8080 keeps its performances apart | | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/rom.cpp)) |
| V3 | ESP programs | loaded by the H8/3002 into the ESPs' host windows; where in the image they sit was not examined | | inferred |
| V4 | Layout of the JP-8000 image | vector table `0x000000`–`0xFF`, program from `0x000200` to about `0x80000` (code, preset, wavetable and parameter data; about a quarter is code), string, menu and preset tables from about `0x50000` | 1.05 | code |

## Interesting strings

From the JP-8000 1.05 image ([B1](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read)); curated, not every string. Addresses are the
image's own (it runs at 0, [J3](#J3)). Screens are two 16-character lines stored as one 32-byte string; lists are
fixed-width fields padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x68924 | version | JD-4 VER1.00 '96 | the internal codename the JP-8000 and JP-8080 share (see the top of this page) |
| W2 | 0x75A93 | credit | Introduce, JP-8000 Staff, Thanks! | the title screens of the credits ([Q5](#Q5)); how they are called up is not found |
| W3 | 0x75B99 | credit | Producer T.Arakaki, Team Leader Y.Numaguti, Spec Manager T.Shintani, Software T.Kishimoto, Software N.Tsuji, Software K.Nogami, Hardware K.Kusunoki, Hardware Y.Sugahara, Hardware Mr.YF, Manual C.Mori, Special Thanks to Kazz | the credits, one 32-character screen each |
| W4 | 0x2CB1 | updater | JP-8000 Updater, Ready to update, [Play SMF], Update IPL block, Check Sum:, Now updating, [Keep power on], Completed, [Play next SMF], CAN'T update!! | the updater's screens ([U4](#U4), [U5](#U5)); "Update IPL block" suggests an update can also rewrite the boot block (inferred; recovery is open, [U7](#U7)) |
| W5 | 0x2C20 | updater | Erase your data!, Sure? [REC/EXIT], Data not enough!, Canceled., [Power off], Your data erased | the updater's erase prompts ([U4](#U4)) |
| W6 | 0x2DDC | errors | FlashROM error, or circuit error, Check MainBoard,or exchange ROM., Call Service | the self-test's failure screens ([B3](#B3)) |
| W7 | 0x75D04 | test mode | CPU DSP SRAM BAT | the power-on self-test's result line ([B3](#B3), [menu-map S13](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#S13)) |
| W8 | 0x75D25 | test mode | [1] MIDI Test WAITING, [2] Sw&LED Test (43) … Factory Preset [WRITE] | the factory test pages ([K1](#K1), [menu-map S14](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#S14)); a second set, from [1] A/D Test, [2] MIDI Test, sits at 0x7668E |
| W9 | 0x7646C | test mode | AN0 NG, AN1-0 NG … AN7-7 NG | the A-D page's per-channel failure words ([menu-map S14](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#S14)) |
| W10 | 0x7537E | status | 1:Prologue, 2:Labyrinth, 3:Shadow, 4:Tornado, 5:Feedbacker, 6:Volcano, 7:Marine Snow, 8:RPS /Bonus Trk | the demo songs' names ([menu-map S12](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#S12)) |
| W11 | 0x75180 | algorithms | SUPER CHORUS SLW … FLANGER SLOW … JET PHASING, TWISTING, FREEZE PHASE 1 … PANNING L->R … SPACE ECHO | the multi-effects types, 16-character fields |
| W12 | 0x74631 | parameters | OFF, MODULATION:CC01, BREATH:CC02 … HOLD1:CC64 … PHASER:CC95, EXCLUSIVE | the control-change names, very likely for assigning a controller (inferred), 16-character fields |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The CPU starts in advanced mode, big-endian: the reset vector at 0 (`00 00 02 00`) sends it to `0x200`; the interrupt vectors jump through trampolines at `0x4000`; the battery SRAM keeps user data across power-off | code; battery documented |
| B2 | From `0x200` the reset code runs a power-on self-test and updater routine (at `00161C`), then the main program (at `004100`); the updater is reached through this path | code |
| B3 | The self-test checks CPU, DSP, SRAM and battery and shows each as OK or NG; on a failure it shows a flash ROM error, a call-service message or a low-battery warning | code |
| B4 | The reset code latches the panel key matrix as it stands at power-on (16 bytes at `0x20581A`); this snapshot decides whether the factory test opens (K1, K2) | code |
| B5 | With blank SRAM the unit reports damaged memory and makes no sound until a factory reset is run | reported ([jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)) |
| B6 | Power Up Mode chooses whether it starts on performance U-11 or the last one used | documented |

### Power-on keys

None documented or reported. The demo songs are SHIFT + EXIT, not a power-on key (documented). The code has two key combinations that open the factory test, known only as positions in the key matrix (scan row and bit): which buttons they are has not been worked out.

| ID | Keys held at power-on | Result | Tag |
|---|---|---|---|
| K1 | the keys at row 0 bit 0, row 2 bit 4 and row 3 bit 4 of the key matrix | factory test menu (the routine at `036F6C`) | code |
| K2 | the keys at row 0 bit 0 and row 0 bit 2 | factory test menu (the routine at `037EB2`) | code |

The factory test's pages are in [menu-map.md](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#states): MIDI, Sw&LED, Bend, Ribbon, A-D (an NG per converter channel), Hold, LCD and Sound Test, with Card and Input Test on the JP-8080, and a Factory Preset/Reset page that rewrites the user area on WRITE (code); whether it rewrites the whole area or a chosen range was not read.

### Other hidden content

An `Introduce` screen of developer credits sits in the JP-8000 image at `0x75A93` (code); how it is called up was not found.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | JP-8000: Roland's operating system 1.05 is a standard MIDI file of SysEx, played from a sequencer (or Roland's SMF update application on a PC) into MIDI In; the readme with it gives the steps | documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)) |
| U2 | JP-8080: Roland's support pages list no update; no update route is documented | documented (none listed) |
| U3 | Back up the user area with a bulk dump (ALL) or to a SmartMedia card before any update or reset | documented (the dump and card) |
| U4 | The updater is in the JP-8000's boot code, beside the self-test: its strings are `JP-8000 Updater Ver.`, `Erase your data!`, `[Power off]` and `Your data erased` | code |
| U5 | The update comes in Roland's DT1 framing, the same as parameter data: `F0 41 dev 00 06 12`. The receiver (at `001346`) drains the MIDI receive buffer, matches the header, stores the payload from `0x210000`, keeps a running byte checksum at `0x200000`, and refuses a size of `0x80000` or more. The JP-8080's size limit was not checked; its `0xE0000` image is larger than this one | code |
| U6 | The exact condition that selects the updater over a normal start (a key at power-on, an arriving update, or a flag in SRAM), the address and length layout of the update stream, and the checksum's exact algorithm were not worked out | open |
| U7 | Recovery from a failed update is not established: the read did not determine whether the boot and updater code sit in a part of the program that an update leaves alone | open |
| U8 | The strings read are the JP-8000's; whether the JP-8080 1.04 build carries the same updater was not checked | open |

## Custom firmware

| ID | Point | Tag |
|---|---|---|
| CF1 | The OS is meant to be replaced: the code has strings for exchanging the ROM, and the updater (U4, U5) takes a new one over MIDI | code |
| CF2 | No encryption or signature was seen: the image is plain code and data | code |
| CF3 | The delivery format is known in outline: DT1 `F0 41 dev 00 06 12`, payload to `0x210000`, below `0x80000` bytes on the JP-8000 (the JP-8080's limit not checked), a byte checksum | code |
| CF4 | The CPU is an H8/3002 (H8/300H family) in advanced mode, big-endian; [Ghidra](https://github.com/NationalSecurityAgency/ghidra)'s H8 support (12.2) decompiles the code cleanly, and a build would use `h8300-elf` with `-mh` (H8/300H), not `-ms` | CPU reported; the decompile code |
| CF5 | Not solved and not tried: the stream's address and length layout, the checksum algorithm, and whether the updater checks anything beyond a plain checksum. No image was built | open |
| CF6 | The sound engine runs on the ESPs, whose instruction set was worked out by giulioz and The Usual Suspects ([39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps), [JE-8086 notes](https://theusualsuspects.io/technical/je8086)); [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/esp) ships a bit-accurate ESP interpreter; the ESP programs were not analysed in this read | reported; the gap open |

So a custom H8/300H build looks feasible in principle; the open points in CF5, and recovery from a failed update (U7), stand between it and a unit.

## Ghidra quick start

For your own session on your own copy of the JP-8000 1.05 image ([B1](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read)). The labels
file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/jp-8080/ghidra-labels.csv) (13 routines, tables, RAM and I/O addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The JP-8080 1.04 image (B2) loads the
same way, but its addresses differ and it has no labels file; its SysEx header is at `0x4E5DB`.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 524,288-byte JP-8000 1.05 EPROM image ([B1](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read)); plain code and data, no wrapper, packing or encryption ([V1](#V1)), loaded as it is | code |
| J2 | Language | `h8_300h:BE:32:advanced` with compiler spec `default`, from the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) H8 module (Ghidra has no H8 of its own); raw binary loader. The H8S language `h8s:BE:32:advanced`, a superset, also decompiles it cleanly | code |
| J3 | Memory blocks | the image at `0x000000`–`0x07FFFF` (ROM); battery SRAM `0x200000`–`0x23FFFF`; the ESP host windows `0x400000`–`0x40FFFF`; the key scanner and LCD `0x600000`–`0x600005`; the H8's on-chip registers and RAM `0xFFFC00`–`0xFFFFFF` ([memory map](https://wiki.jamtronix.com/jp-8080/hardware/index.md#memory-map)) | code; reported (the I/O map) |
| J4 | Entry points | the vector table at `0x0`–`0xFF` (32-bit entries, advanced mode): reset `0x200`; the interrupt vectors go through `JMP` trampolines at `0x4000`; from reset, the self-test and updater `0x161C`, then main `0x4100` ([B1](#B1), [B2](#B2)) | code |
| J5 | Where to start | the MIDI parser `0x4C12` and its receive ring `0x20042E`; the SysEx header `0x2C1A` and the OS-update receiver `0x1346` ([U5](#U5)); the SysEx transmit builder `0x5308`; the factory test routines `0x36F6C` and `0x37EB2` behind the power-on key snapshot `0x20581A` ([K1, K2](#K1)) | code |
| J6 | Traps | the interrupt vectors point at trampolines, not handlers: follow each `JMP` at `0x4000`; from about `0x50000` the image is string, menu and preset tables, and about three quarters of it is data ([V4](#V4)), so start from the entry points rather than a linear sweep; the JP-8080 image is a different build: none of these addresses carry over | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The program chip on each model, socketed or not |
| Q2 | How the updater is entered, its stream layout and checksum, and whether the JP-8080 build has it (U6, U8) |
| Q3 | Which panel buttons are the factory test's key-matrix positions (K1, K2); the Sw&LED test's key table or a unit would settle it |
| Q4 | Whether a failed update can be recovered from (U7) |
| Q5 | How the `Introduce` credits screen is called up |
