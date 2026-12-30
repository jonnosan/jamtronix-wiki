# Roland U-220 and U-110: boot and firmware

## Firmware images

| ID | Version | Unit | Chip | Tag |
|---|---|---|---|---|
| V1 | 1.00, 1.01, 1.02 (1.02 dated 16 Feb 1990) | U-220 | IC8, 128 KB: 1.01 on an HN27C101 EPROM, 1.02 on an LH530847 mask ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp), [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| V2 | 2.00, 2.03 | U-110 | IC9, 64 KB; 2.03 seen as an LH531467 mask ROM on a footprint marked 27C512 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp), [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/SYSTEM-DESIGN.md)) |
| V4 | 1.02 read here: 131,072 bytes, version text `U220 V1.02 90/02/16 1002` at `0x2845` ([R1](https://wiki.jamtronix.com/u-220/sources/index.md#R1)) | U-220 | one 128 KB image, no interleave | code |
| V3 | 1.03, 3.03 | U-20 keyboard (sibling) | 128 KB (M5M27C100P for 1.03) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |

Each image holds one factory patch and the tables that descramble cards; the U-220's factory patches came on a card and
come back by SysEx (reported: [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)).
The U-110's program EPROM also holds its factory patch set in its top 8 KB (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | U-220: the reset entry `0x2080` holds `FA E7 7C 00` (disable interrupts, jump to `0x2100`); start-up at `0x25BC`, main loop `0x27E7` | code (1.02); reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| B4 | U-220: start-up tests the data-card window with patterns and reads both card slots' headers; loads the effects DSP's 256-word program from the EPROM at `0x1A000` (window bank `94`) | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)); code (the DSP load, 1.02) |
| B2 | U-110: reset at `0x2080` | reported |
| B3 | either unit rereads a card when its detect line changes, while running | reported |

### Power-on keys and test modes

As [llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html) gives them (reported); it takes the U-220's initialise steps (K3) from Roland's service notes:

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | U-110: DEC + INC held at power-on | test mode; shows the ROM version; DEC + INC together step through the tests (battery check the fourth) | not stated for the U-110 | reported |
| K2 | U-220: JUMP + VALUE ▲ for ROM Play mode, then MARK + JUMP + ENTER | test mode; shows the ROM version; MARK + JUMP + EXIT leaves | test mode does a soft reset | reported |
| K3 | U-220 test mode: MARK + PART ◀◀ to 11, Memory Initialize, ENTER, VALUE ▲ | clears memory | yes | reported |
| K4 | U-110: PART + EDIT held at power-on | reloads the factory sounds | yes | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/roland-u-110-initializing-restoring-factory-settings/)) |

### U-220 test mode (1.02)

The menu as its text stands in the 1.02 image, from `0x1C221` (in the upper half, shown through the window):

All rows: code (screen text, 1.02); the keys that reach it are K2 (reported).

| ID | Item | What its text says |
|---|---|---|
| T1 | 1. LCD Cont. & LED Test | display contrast and the lamp |
| T2 | 2. RAM Test | read/write, and the battery voltage |
| T3 | 3. PCM Card Test | the card slots |
| T4 | 4. PCM ROM Test | wave ROMs A to F |
| T5 | 5. Switch Test | the panel keys |
| T6 | 6. MIDI Test | MIDI OUT looped to IN |
| T7 | 7. DAC MSB Adjust | "Adjust VR1": a trimmer set while the test runs |
| T8 | 8. and 9. Sound Test (1), (2) | two sound tests |
| T9 | 10. Effect Test | the effects DSP |
| T10 | messages | "Verify Error!", "Exit Test Mode" |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | a chip change: no loader or update file is documented | inferred |
| U2 | a custom build goes in the same socket; the emulators ([Ostrich 220](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-220), [U220-Emulator](https://github.com/rjburrows/U220-Emulator), [U110-Emulator](https://github.com/rjburrows/U110-Emulator)) run a stock image unmodified and are the place to try one | inferred |
| U3 | back up with a bulk dump first; on the U-220 the factory patches exist only as SysEx once memory is cleared | reported ([llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html)) |

## Ghidra quick start

| ID | Row | What it says | Tag |
|---|---|---|---|
| J1 | Image | U-220 1.02, 131,072 bytes, one EPROM image (no interleave), SHA-256 in [R1](https://wiki.jamtronix.com/u-220/sources/index.md#R1); load the whole file: the menus, text and the DSP program are in its upper half | code |
| J2 | Language | Ghidra's built-in `MCS96:LE:16`, compiler `default` | code |
| J3 | Memory blocks | CPU `0x2000`–`0xFFFF` = file `0x2000`–`0xFFFF` (no code banking); file `0x0000`–`0x1FFF` is not mapped. Registers `0x0000`–`0x00FF`; the window `0x0800`–`0x0FFF` shows what `0x1000` selects (`10` LCD, `30` keys, `40` effects DSP, `60` PCM chip, `70` card, `80`–`9F` the file's upper half at `0x10000` + 2 KB × (bank & `1F`)); RAM `0x1002`–`0x1FFF` | code; reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| J4 | Entry points | reset `0x2080` (to `0x2100`); the vectors at `0x2000` point to `PUSHF; LJMP` stubs: high-speed input 0 `0x2130` (the LCD queue), software timer `0x218B`, serial `0x224E` (MIDI), external interrupt `0x22DD` (PCM chip) | code |
| J5 | Where to start | the labels in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/u-220/ghidra-labels.csv); the serial interrupt `0x224E` (receive ring through the window); the SysEx header builder `0x4221` and checksum `0x424B`; the channel-message table `0x45E6`; the test-mode text `0x1C221`; the DSP program load `0xBB10`; the key matrix through window bank `30` | code |
| J6 | Traps | the upper half (`0x10000`–`0x1FFFF`: menus, text, tables, the DSP program) is reached only through the window: don't disassemble it as code. The `0x22DD` vector was taken from the analysis and the emulator's notes, not decoded byte by byte | code; reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between the versions |
| Q2 | Whether IC8 and IC9 are socketed on every board |
| Q3 | The full list of test-mode items on the U-110 (the U-220's is T1–T10) |
| Q4 | Where the 1.02 code tests the power-on keys that open the test mode (K2) |
| Q5 | Where the 1.02 code shows a developer credit stored with each byte one higher (`0x209E`); the titles "HIGHLANDER" (`0x10140`) and "U MIGHT BE THE 1" (`0x13CA2`) near it are the two ROM Play demo songs the owner's manual lists |
