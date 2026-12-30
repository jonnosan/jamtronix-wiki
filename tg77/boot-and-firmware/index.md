# Yamaha TG77: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | 27C010 EPROMs in sockets on the DM board; the service manual lists five, and units with three fitted are reported, with a gate (IC140) and jumpers J105–J110 choosing between EPROMs and a 2 Mbit mask ROM, which the schematic offers as an option | not found | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| V2 | Wave ROM | 4 MB of AWM2 waves, eight 4 Mbit ROMs on the SY77 | one | reported ([Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757)) |

This folder reads a 256 KB image of program version 1.02 ([R1](https://wiki.jamtronix.com/tg77/sources/index.md#R1)), in the CPU's byte order as it stands (code). How it maps onto the chips listed above is open (Q4). Yamaha published no version list and no image for the TG77. A prototype SY77 reviewed in 1990 carried OS 1.00 and
1.03 EPROMs (reported: [Sound On Sound, Feb 1990](https://www.muzines.co.uk/articles/sy77-the-power-behind-the-buttons/5757)).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a greeting for about two seconds, then the mode and voice of the last session | documented |
| B2 | with a low battery, "Change int Battery!" at power-on | documented |
| B3 | a unit with its program chips missing or a bad buffer lights only the backlight | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| B4 | The image holds a ROM-checksum failure message ("Fatal error,internal ROM check sum error", "Can't continue.", at `0x3E62`) and a report screen "SUM(0:0000,0:7fff) = $**" with "write $** to 0:7fff if available."; the sum covers `0:0000`–`0:7FFF`, the size of the H8/532's on-chip ROM | code (screen text); the on-chip ROM link inferred |
| B5 | The image's first 32 bytes are fill (a counting pattern), so its reset slot holds no address; the first real vectors are at `0x20` (to `0x3B18`) and `0x38` (to `0x0E77`). The start-up code is likely in the CPU's on-chip ROM, which the CPU part (HD6475328, the one-time-programmable H8/532) has ([H1](https://wiki.jamtronix.com/tg77/hardware/index.md#H1)) | code (vectors); start-up place inferred |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | on the SY77: VOICE, BANK D and 8, after power-on | a test-program menu, one owner reports, working only some of the time; TG77 keys not confirmed | not stated | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/sy77-reset-question.8001/)) |
| K2 | a key sequence, matched at `0x4B41` against 8-byte entries in a table at `0x4BDC`; which keys, and whether only at power-on, not decoded | the "Debug mode HELP" menu (string at `0x4CEC`): LRD0 (load pre2), LRD1 kill cntrl, LRD2 (init ram$..), LRD3 xmit kas out, LRD4 xmit screen, LRD5 kill ad_scan, LRD6 xmit seq out, LRD7 designers, LRD8 show title, LRD9 bye bye, M9Ex3 load pre2 | LRD2 "init ram" by its name (inferred) | code |

No TG77 test mode is documented in the owner's manual, and no outside source mentions the debug menu (K2).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in EPROMs and Yamaha documents no loader, so an update is a set of new chips | inferred |
| U2 | Back up voices, multis and the system setup to an MCD64 card or by bulk dump first: a battery change, and very probably a new program, loses internal memory | documented (battery); program inferred |
| U3 | The replacement part is a 27C010 (M5M27C101K-12 or D27C010-120) | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The TG77's program versions, how to show the version, and the last one issued; the 1.02 image holds no version text (it is formatted at run time) |
| Q2 | The TG77's test-mode keys and what its tests erase; the keys behind the debug menu's table at `0x4BDC` (K2), and where "xmit screen", "xmit kas out" and "xmit seq out" send: MIDI Out or another port |
| Q3 | Whether the TG77 has a sub-processor like the SY77's HD63701 |
| Q4 | How the program is split across the EPROMs, and which board uses the mask ROM; how the 256 KB image maps onto them, and the real start-up path (B5) |

## Ghidra quick start

All rows: code (our reading of the 1.02 image), unless a row says otherwise.

| ID | Row | What to do |
|---|---|---|
| J1 | Image | The 1.02 program image ([R1](https://wiki.jamtronix.com/tg77/sources/index.md#R1)), 262,144 bytes, used as it is: do not byte-swap it (its strings read cleanly; swapped, they don't) |
| J2 | Language | `H8:BE:16:H8520Max` (maximum mode, big-endian) from [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500), compiler `default`. A Ghidra upgrade can remove an added module: reinstall it then |
| J3 | Memory blocks | One block: file offset 0 at address 0, length `0x40000`. Far references through code pages 8 and D land in the same image, masked with `0x3FFFF` (inferred). The on-chip registers, RAM and the sound chips' ports are not in the file, and their pages are not pinned, so no labels are given for them |
| J4 | Entry points | Four-byte vectors from `0x20`: address error, trace and NMI go to `0x3B18`, `0x38` and `0x3C` to `0x0E77` and `0x0E76`; the slots below `0x20` are fill, not addresses (B5) |
| J5 | Where to start | the receive parser `0x17396`; the debug-menu key matcher `0x4B41` and its table `0x4BDC`; the debug menu text `0x4CEC`; the checksum messages `0x3E62` and `0x3E94`; the MIDI setup text (Device Number `0x3059A`, Bulk Protect `0x305AD`); the received-dump messages `0x33F58`. The full list is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/tg77/ghidra-labels.csv) |
| J6 | Traps | the reset slot is fill, not an address; the image is not byte-swapped (unlike the QSR's dump); the H8/500 decompiler is noisy, so re-read each routine from its own start; ROM bytes fill `0xA800` and `0xFE80` in a flat load, so the sound-chip and on-chip addresses the code uses (around `0xA802`–`0xA817` and `0xFF70`–`0xFF7F`) are in other pages, not yet placed |

