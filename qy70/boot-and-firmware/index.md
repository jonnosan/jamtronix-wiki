# Yamaha QY70: boot and firmware

From the Ver 1.10 main-CPU ROM and [reported service-manual facts](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/). The QY70's main program is a **mask ROM**: it
cannot be reflashed, so there is no in-field firmware path. **Nothing here has been tried on a unit**, including
the key combination.

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Main program | a single **mask ROM** (`XT34410` / `341MV030`), 2 MB / 16 Mbit, a 42-pin `27C160`-class device **in a socket** on the main board. There is **no update loader** in the image: a mask ROM cannot be rewritten | code; measured 24 Dec 2026 (the marking and the socket) |
| F2 | Sub CPU | a separate ROM (`XT650A0`, 8 Mbit) carries the sub-CPU firmware; it was not available to read | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F3 | Wave ROM | a separate ROM (`XT346A00`, 32 Mbit) holds the SWP00's PCM; not part of the main image | reported ([service manual, via Drongowski](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/)) |
| F4 | Distribution | there is no owner-installable firmware file: the OS ships only on the socketed mask ROM | code; measured 24 Dec 2026 (the socket); inferred |
| F5 | Version studied | the image's version string and test-mode text read **MAIN ROM Ver 1.10, 29 May 1997**. The sub CPU reports its own version when asked ([hardware](https://wiki.jamtronix.com/qy70/hardware/index.md), K5) | code |

## Interesting strings

From the Ver 1.10 main ROM ([B1](https://wiki.jamtronix.com/qy70/sources/index.md#B1)); curated, not every string. Addresses are the CPU's, which equal
offsets in the image (it runs at `0x000000`, bytes in CPU order). Names are fixed-width fields, 8 characters for
voices and effects, 20 for the jobs.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x00101e | credit, date | HI8-3H V2.1 (c) Hitachi, Ltd. 1995. | the real-time kernel's version and copyright ([B1](#B1), [hardware H1](https://wiki.jamtronix.com/qy70/hardware/index.md#H1)) |
| W2 | 0x0066c6 | version, date | LM  0341SQ, MAIN ROM Ver=1.10 '97.05.29 QY70 Copyright (c) YAMAHA 1997 | the version text ([F5](#F5)), after a Yamaha bulk-dump header naming `0341SQ` (inferred: a block that carries the version) |
| W3 | 0x0d34bc | test mode | `**QY70 TEST**` AUTO, MANUAL, MIDI; [F1]:AUTO, [F2]:MANUAL, [F3]:Factory Set, [NO] or [YES] ? | the test mode's headings and its main menu ([E1](#E1), [E2](#E2)) |
| W4 | 0x0d358c | test mode | 01: RAM R/W, 02: RAM Battery, … 13: Factory Set, 14: Exit | the test list ([L1](#L1)–[L14](#L14)) |
| W5 | 0x0d369f | test mode | SUB  CPU Ver=, OK, NG, [+1]:Next, [SONG], [PATTERN], … [OCT DOWN], [OCT UP] | the sub CPU's version line ([hardware K5](https://wiki.jamtronix.com/qy70/hardware/index.md#K5)), results and the key names of the panel test |
| W6 | 0x0d393c | test mode | Select Mac, Select PC_1, Select PC_2, Select MIDI | the HOST SELECT test's settings ([L8](#L8)) |
| W7 | 0x0b330e | debug | testtesttest, display number xxx, cursor number  xxx, Error xxx | words that look like a developer's screen test; entry not found (inferred) |
| W8 | 0x0c9c4f | voices | Silence, GrandPno, BritePno, El.Grand, HnkyTonk, E.Piano1, … Celesta, Glocken, MusicBox, … DrawOrgn, PercOrg | the voice names, 8 characters each |
| W9 | 0x0bb298 | algorithms | NO EFECT, HALL 1, HALL 2, ROOM 1, … STAGE 1, PLATE, WHITE RM, TUNNEL, CANYON, … CHORUS 1, CELESTE3, FLANGER2, SYMPHNIC, … DISTORT, AMP SIM, 2BAND EQ | the effect types, 8 characters each (spelling `EFECT` as in the image) |
| W10 | 0x0c0802 | menu | ModifyVelocity, Crescendo, Shift Clock, Chord Separate, Erase Event, CreateContinuousData, … Clear Song, … Undo Impossible! | the jobs |
| W11 | 0x00c610 | parameters | 24Quantize, 12Quantize, 06Quantize, 24 Drunk, 16AcidJazz, 16Batucada, 16 HipHop, … 12 Ashanti, … 08JzBallad | the play-effect groove templates (inferred), named with their grid (24, 16, 12, 08) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The main CPU starts from the mask ROM at `0x000000` and brings up the HI8-3H kernel | code |
| B2 | It checks the battery-backed work RAM for the marker `0x51593758`. If the marker is wrong, if Factory Set was armed in test mode, or if OCT DOWN, OCT UP and the leftmost black key (F#) are held, user memory is erased without a question | code |
| B3 | At power-on it reads the key matrix at `0x480000` for three combinations: SONG + PATTERN + ▶▶ (test mode, checked first), OCT DOWN + OCT UP + leftmost F# (erase), OCT DOWN + OCT UP + leftmost white key, E (turns on the screen dump, **which can overwrite stored songs and styles**: [menu map](https://wiki.jamtronix.com/qy70/menu-map/index.md), H16) | code; reported (the matrix read, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| B4 | If the test-entry condition is met — either the key combination, or the test-entry flag at `0x600ee1` set by the SysEx message — the firmware starts in **TEST** mode; otherwise it starts normally | code |

### Factory test mode

The firmware has a full factory **TEST** mode with its own screens (headed `QY70 TEST`, with AUTO / MANUAL / MIDI
sub-modes). Its menu, read from the strings at `0x0d358c`, offers these items [code]:

All rows: code (the test-menu strings at `0x0d358c`), unless a row says otherwise.

| ID | No. | Item |
|---|---|---|
| L1 | 01 | RAM R/W |
| L2 | 02 | RAM Battery |
| L3 | 03 | Power Battery |
| L4 | 04 | LCD Check |
| L5 | 05 | LED Check |
| L6 | 06 | Panel Switch |
| L7 | 07 | MIDI (IN/OUT) |
| L8 | 08 | HOST SELECT |
| L9 | 09 | TO HOST |
| L10 | 10 | WAVE ROM |
| L11 | 11 | PCM SIN 1kHz L |
| L12 | 12 | PCM SIN 1kHz R |
| L13 | 13 | Factory Set |
| L14 | 14 | Exit |

Test mode also displays the SUB CPU version and a key-name readout for every panel key. **Factory
Set** erases user memory: from the main menu with no question, and as test 13 it is armed as soon as it opens, so answering NO
doesn't stop the next start from erasing. RAM R/W writes to 30 test addresses and puts each value back [code].

### Two ways into test mode

| ID | Entry | Detail | Tag |
|---|---|---|---|
| E1 | Power-on key combination | hold **SONG + PATTERN + ▶▶ (forward)** while switching on. From the test screen, the **Factory Set** item is the service factory-reset. (A second combination, OCT DOWN + OCT UP + the leftmost F#, erases user memory at once; it doesn't enter test mode [code; reported: [QY-70 FAQ](https://www.emmerling.it/xp-30/downloads/The_Yamaha_QY-70_FAQ.pdf)].) | reported ([Yamaha's FAQ](https://faq.yamaha.com/usa/s/article/U0003450), [MAME](https://github.com/mamedev/mame/pull/16906)) |
| E2 | Over MIDI | send `F0 43 10 18 5A 00 F7`. The handler sets the test-entry flag at `0x600ee1` and reboots; the next boot comes up on the test mode's MIDI screen | code; **untested on hardware** |

E2 is an undocumented service path found in no maker document or other project. Because test mode can run RAM-write
tests and Factory Set, treat it as **destructive until proven otherwise**: if ever tried on a unit, confirm only
far enough to see the test screen, and run no write or Factory-Set item.

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | **none**. The main program is a mask ROM with no loader; it cannot be reflashed | code |
| U2 | Custom firmware | possible in principle by **swapping the main ROM chip**, which is in a socket, so no soldering is needed. A replacement would be a programmed 42-pin 16 Mbit EPROM of the `27C160` class. **Nobody here has tried it on a unit**; the table below has what is known. The sub-CPU and wave ROMs are soldered surface-mount parts whose contents have not been read | measured 24 Dec 2026 (the socket and the soldered ROMs); inferred (the rest) |
| U3 | User data | user songs/patterns/phrases live in battery-backed SRAM and are saved/restored over MIDI or TO HOST as the native `5F` sequencer bulk format — this is data, not firmware | documented; code |

### What a replacement main ROM has to satisfy

| ID | Point | Finding | Tag |
|---|---|---|---|
| X1 | ROM self-check | **none found**. The start-up path clears RAM, reads the key matrix and sets up the chips; nothing in it sums or sweeps the ROM. Run in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp), a normal start read about 0.6% of the ROM as data, and an image with a changed version text and a filled blank area reached the same SONG screen. The emulation has no sub CPU and the runs were 45 seconds long, so a later check is unlikely but not ruled out | code; inferred (from the emulated runs) |
| X2 | Pinout | the main ROM's 42 pins carry the same signals as an M27C160's ([ST datasheet](https://retrocdn.net/images/c/c1/M27C160_datasheet.pdf)). `BYTE`/VPP (pin 32) is tied to +5 V, so the ROM is read 16 bits at a time | documented (service manual drawing, datasheet) |
| X3 | Speed | the firmware selects the CPU's two-state access for the ROM area, the faster of its two settings; a part rated 100 ns or faster is a sensible choice | code; inferred (the rating) |
| X4 | Byte order | even addresses are on D8 to D15. Programmer software often wants each byte pair swapped: reading the original chip and comparing shows which way round | code; inferred |
| X5 | Electrically erased part | the MX29F1615 (42-pin DIP flash) is described as a pin-compatible 27C160 replacement | reported ([SukkoPera/OpenKickstartSwitcher](https://github.com/SukkoPera/OpenKickstartSwitcher)) |


## Ghidra quick start

For your own session on your own copy of the Ver 1.10 main ROM ([B1](https://wiki.jamtronix.com/qy70/sources/index.md#firmware-builds-read)). The labels
file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qy70/ghidra-labels.csv) (the SysEx dispatch, the whole `5F` command set and its RAM, the boot
checks and the memory map), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 2,097,152-byte main-CPU mask-ROM image, Ver 1.10 ([B1](https://wiki.jamtronix.com/qy70/sources/index.md#firmware-builds-read), SHA-256 there); plain code and data, no wrapper or packing, loaded as it is. The bytes run in CPU order (even address first); a dump read off the chip with each byte pair swapped has to be swapped back, which the version text `Ver 1.10` shows at a glance ([X4](#X4)) | code; inferred (the swap) |
| J2 | Language | `h8_300h:BE:32:advanced` with compiler spec `default`, from the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) H8 module (Ghidra has no H8 of its own); raw binary loader, base 0. The H8/3002 runs in advanced mode, 24-bit addresses | code |
| J3 | Memory blocks | ROM `0x000000`–`0x1FFFFF`, the image; RAM `0x200000`–`0x21FFFF` (user memory) and `0x600000`–`0x607FFF` (battery-backed work RAM); I/O: the sub-CPU port `0x400000`, the LCD controller `0x440000`–`0x440001`, the key latch `0x480000`; on-chip RAM and registers `0xFFF000`–`0xFFFFFF` ([memory map](https://wiki.jamtronix.com/qy70/hardware/index.md#memory-map)) | code; reported (the I/O roles, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp)) |
| J4 | Entry points | the vector table at `0x000000`, 32-bit entries up to `0x000100`, reset first; the program starts at `0x000100`. The HI8-3H kernel starts the tasks, so follow the reset path into the kernel set-up | code |
| J5 | Where to start | the SysEx receive handler `FUN_03ccbc` and its model test at `0x03ce1c`; the `5F` dispatcher `FUN_05ce14`, which reads the parse buffer at `0x605276`; the bulk-mode gate `0x600ee4` and its setter `FUN_05ddbc`; the checksum emitter `FUN_05d294`; the test-mode entry at `0x03ce52`; the power-on key check `0x05b8bc` ([N1 to N13](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md#N1), [B3](#B3)) | code |
| J6 | Traps | the setup and all-data requests go through one-instruction thunks (`0x05df7a`, `0x05df7e`), so follow the jump; the dispatcher reads a different byte for bulk dumps (message byte 6) than for the rest (byte 4); the codes queued at `0x606849` (`17`, `18`, `2A`–`2D`) are internal tokens, not MIDI bytes, framed by the routine behind the table at `0x13ce`; the 147-byte block size is never a constant, only the count bytes `01 13`; above about `0x0D6000` the image is voice-name tables and sequencer data, so don't let a linear sweep disassemble it | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Confirm the SysEx test-mode entry (E2) on a unit — observe the screen only, run no write/Factory-Set item |
| Q2 | Read the MAIN and SUB ROM versions off a unit via the test screen; is it the 1.10 studied? |
| Q3 | Map the sub-CPU ROM (`XT650A0`) and the SWP00 command path. The main CPU's side of the link is in [hardware](https://wiki.jamtronix.com/qy70/hardware/index.md), K1 to K8 |
| Q4 | Does the three-key start for the screen dump work on a unit ([midi-undocumented.md](https://wiki.jamtronix.com/qy70/midi-undocumented/index.md), U6)? |
| Q5 | Does a `27C160`-class part holding an unmodified image start a unit, and then one holding a changed image (X1 to X5)? |
