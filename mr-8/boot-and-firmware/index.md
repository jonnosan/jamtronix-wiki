# Fostex MR-8: boot and firmware

## Firmware images

| ID | Fact | Tag |
|---|---|---|
| G1 | v1.21 ships as one file, `mr08_mv1.21`: Motorola S-records (S3), header text `rtest   mot`, entry `0x80000000`. It loads 0x84000 bytes of program to `0x80000000`–`0x80083FFF`, plus 24 bytes to `0xA00FC000`. The build stamp `05/07/20 V1.21` (20 Jul 2005) is in the image at `0x80044720` | code |
| G2 | The flash copy is **not** run in place. A boot copy relocates the program into SDRAM at `0x8C400000` and runs it there, which is why every internal pointer is a `0x8C4xxxxx` address. The decoded program image and its SHA-256 are listed in [sources.md](https://wiki.jamtronix.com/mr-8/sources/index.md) | code |

## Interesting strings

From v1.21, the program decoded from the S-records ([F2](https://wiki.jamtronix.com/mr-8/sources/index.md#F2)); curated, not every string. Addresses are
where the program runs after the boot copy, in SDRAM at `0x8C400000` (file offset + `0x8C400000`), as in the rest of
this folder; the flash copy of each byte is `0x0C400000` lower ([G2](#G2)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x8C444720 | date, version | 05/07/20 V1.21 | the build stamp, 20 Jul 2005 ([G1](#G1); at `0x80044720` in flash) |
| W2 | 0x8C443E3B | credit | "FOSTEX CO." | the maker's name, written as the originator in each song's edit list ([file-formats L2](https://wiki.jamtronix.com/mr-8/file-formats/index.md#L2)) |
| W3 | 0x8C444344 | loader | Initial.., Beta Version! | the start-up splash and its beta-build banner ([B3](#B3)) |
| W4 | 0x8C447444, 0x8C445588 | updater | -- Version Up --, Are You Sure?, Yes~ RECORD+YES Key, Power OFF & ON, No Ver Up File! | the card update's screens ([U1](#U1)) |
| W5 | 0x8C447690, 0x8C443CBC | errors | Flash Erase ERR!, Flash Write ERR!, Flash Verify ERR!, Can't open mot file, Illegal mot data! | update errors: the flash write, and reading the S-record (`mot`) file ([U1](#U1)) |
| W6 | 0x8C446E3C | menu | CrdFormat, Pre Roll, Post Roll, DelayType, Midi Sync, MTC Frame, Reso, Click Lvl, Init Mem … Version, CardInfo | the setup menu's short item names; the long ones (`Midi Sync Out =` …) follow at `0x8C446FA0` ([menu-map S2–S8](https://wiki.jamtronix.com/mr-8/menu-map/index.md#S2)) |
| W7 | 0x8C4455A8 | test mode | KEY PCB TEST, RED LED, GREEN LED, KEY:, Press ENTER Key! | the factory key and LED test, present but not reachable in v1.21 ([B2](#B2)) |
| W8 | 0x8C442E30 | test mode | Test Mode 1 | the factory test screen's title ([B2](#B2)) |
| W9 | 0x8C4430A8, 0x8C4442BC | debug | CF Dump  Sect:, Min, Ave, Max, General_Config = … Total_Num_Sectors_H =, A:\CF_Sct_____, CF_Acc_data.csv, A:\DrvInfo.txt | a card diagnostic: a sector dump, access times, and the card's identify data written to files on the card (inferred; entry not found) |
| W10 | 0x8C442C48, 0x8C4448DA | errors | ** ADDRESS ERROR (READ) **, ** ADDRESS ERROR (WRITE) **, ** ILLEGAL CORD **, ** ILLEGAL SLOT **, PANIC: unexpected cold start error | CPU exception and kernel failure messages (`CORD` is spelled so) |
| W11 | 0x8C446108, 0x8C480141 | debug | test.wav, mr80000.wav, test.mot | file names with no screen text beside them; their use was not traced |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The flash boot stub at `0x80000000` sets the status register and the exception vector base (VBR = `0x8C400000`), runs four initialisation routines (hardware setup and the copy of the program into SDRAM), sets the stack pointer, and jumps to the relocated `main` at `0x8C4007B8`. `main` walks a null-terminated table of seven start-up tasks at `0x8C442BE4` and enters a small multitasking kernel (scheduler at `0x8C400F40`, a task-control-block list with context switching). The MR-8's screens and modes are kernel tasks | code |
| B2 | **Power-on key combinations: none found, and a factory test mode is present but unreachable.** The image contains `KEY PCB TEST` (a red/green LED test, a key-matrix scan showing each key code with `OK`/`NG`, at `FUN_8c41fa26`), a `Test Mode 1` screen and a `Service` item. Their shared entry loop at `0x8C482a5c` is **orphaned in v1.21**: no word in the image equals that address, nothing branches or jumps to it, and the boot stub holds no pointer to it, so on this build there is almost certainly no way to reach it. It reads as factory bring-up code left in but not wired up. (A static search cannot exclude an address built by arithmetic rather than stored as a constant, so one hands-on power-on-combo check is still worth doing to be sure.) | code; inferred |
| B3 | `Beta Version!` is a boot banner, not a hidden mode: it is shown during the "Initial…" splash only when the loaded version string's 11th character is `9` (a beta build), at `FUN_8c40b886` | code |

## Firmware update

| ID | Fact | Tag |
|---|---|---|
| U1 | The MR-8 updates itself from the CompactFlash card. It looks for a file matching `mr08_mv?.*`, shows `-- Version Up --`, and on confirmation (RECORD + YES) erases and writes flash. It reports `No Ver Up File!` when the file is absent and `Flash Erase/Write/Verify ERR!` on a flash error | code |
| U2 | Recovery from a failed update was not determined off line: whether the flash boot stub is protected from erasure during an update (so a bad write could be redone) was not established from the image alone | code; inferred |

## Related models

The MR-8mkII and MR-8HD are a **different platform**: this code ported to ARM and extended, not a later SuperH build. Their shared update
(`MR8mk2_V105.zip`, v1.05, 1 Nov 2007) is an **ARM** image based at `0x60000000` — one image serves both the mkII
and the MR-8HD (both product names are in it). It keeps the same feature surface as the red MR-8 (the same MIDI
sync menu and a red/green-LED factory test) and adds a larger service and test suite (`Service Mode`, fader,
display, key and bus tests; see [the mkII/HD page](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#boot-sequence)), whose entry has
not been found. So the red MR-8's orphaned test mode (B2) cannot be judged from the siblings: they are a different
build on a different CPU.

## Custom firmware (feasibility only)

The MR-8 updates itself from the card (U1) and runs a small multitasking kernel (B1), and the tempo/MIDI-clock math
is already present (the Song-Position-Pointer converter), so a custom build could add a task cleanly. What it could
do, by cost and risk:

(MIDI clock output is **already in the stock firmware** — `Midi Sync Out = On`, see
[undocumented MIDI](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md) — so it is not a custom-firmware feature.)

| ID | Feature | How feasible | Tag |
|---|---|---|---|
| C2 | **Re-enable the factory test mode.** Add the orphaned test task (B2) to the start-up task table, or gate it on a power-on key combination. A cheap first demonstration | strong | inferred |
| C3 | **Remote panel and/or sync-slave.** Needs a hardware change first — the MR-8 has **no MIDI IN jack**, so the serial receive pin must be wired to a standard opto-isolated DIN input. Then firmware could read the screen and inject key presses over SysEx (the key-matrix scanner already exists, in the orphaned test code), and/or follow external MTC/MMC/clock | medium: needs the input mod and a receive parser, which stock firmware lacks | inferred |
| C4 | **Audio features** (new effects, a higher sample rate, more tracks, USB-audio streaming). Gated on reverse-engineering the codec/DSP audio path, which was not mapped | unknown | inferred |

Two things bound this. The card-update image may be checksummed or signed — that was not examined, and a custom
build would have to satisfy it. And anything the MR-8 *receives* (C3) needs the MIDI-input hardware change above,
since the stock unit has no MIDI IN. Re-enabling the test mode (C2) needs neither.

## Ghidra quick start

For your own session on your own copy of Fostex's v1.21 file ([F1](https://wiki.jamtronix.com/mr-8/sources/index.md)); we publish no image. The labels
file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mr-8/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | decode the S3 records of `mr08_mv1.21` ([G1](#firmware-images)) into the program they load at `0x80000000`: 540,672 bytes (0x84000), SHA-256 `cd5907b06dc08c2e51b40dc050427d61ce50608e89b750f66ed688144c260d4b`. The 24 bytes the file also loads at `0xA00FC000` are a separate block | code |
| J2 | Language | `SuperH4:LE:32:default`, Ghidra's own SuperH support, raw binary | code |
| J3 | Memory blocks | flash `0x80000000`–`0x80083FFF`, the image; SDRAM at `0x8C400000`, where the program is copied and runs (load the same image there too to read it at its run address); the 24-byte block at `0xA00FC000`; on-chip registers from `0xA4000000` ([memory map](https://wiki.jamtronix.com/mr-8/hardware/index.md#memory-map)) | code |
| J4 | Entry points | `0x80000000`, the boot stub, which copies the program to SDRAM; there the vector base is `0x8C400000` and `main` is `0x8C4007B8` | code |
| J5 | Where to start | `main` walks the start-up task table at `0x8C442BE4` (seven entries, ending in zero) and enters the small kernel at `0x8C400F40`; MIDI out is sent at `0x8C4207D2` through the on-chip serial port (`0xA4000156`); transport play `0x8C40D140`; the factory test loop `0x8C482A5C` and `KEY PCB TEST` at `0x8C41FA26` ([B2](#boot-sequence)) | code |
| J6 | Traps | nothing in v1.21 starts the test loop, so Ghidra finds no caller for it; the program is read at its SDRAM address, not its flash address, so a flash-only import leaves every call unresolved | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact SuperH part and the flash/SDRAM chips (board photos or a service manual) |
| Q2 | Whether any power-on key combination reaches the orphaned test mode on a real unit |
| Q3 | Update recovery: is the boot stub write-protected during an update? |
