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

## Interesting strings

From U-220 1.02 ([R1](https://wiki.jamtronix.com/u-220/sources/index.md#R1)); curated, not every string. Addresses are file offsets, which are also CPU
addresses up to `0xFFFF`; text from `0x10000` up is reached through the window ([J3](#J3), [J6](#J6)). One credit is
stored with each letter one code higher, and one block of MIDI words is stored back to front: both are shown here as
they read once decoded.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x2845 | version, date | U220 V1.02 90/02/16 1002 | the version text, dated 16 Feb 1990 ([V4](#V4)) |
| W2 | 0x20A0 | credit | Ijsplj Tbupi   Tjiojdij Tbjupi; one code lower: Hiroki Satoh   Sihnichi Saitoh | a developer credit, hidden by shifting each letter; where it is shown was not found ([Q5](#Q5)) |
| W3 | 0x10142, 0x13CA2 | status | HIGHLANDER, U MIGHT BE THE 1 | the titles of the two ROM Play demo songs ([Q5](#Q5), [menu-map S10](https://wiki.jamtronix.com/u-220/menu-map/index.md#S10)) |
| W4 | 0x1B4A2 | version | RS-PCM Sound Module | the unit's name screen |
| W5 | 0x1B2AA | loader | Roland, RolandU-110 N, Roland U-20 E, Patch CARD, Demo CARD, SysEx Demo CARD | card header texts it recognises (inferred; [file-formats C2](https://wiki.jamtronix.com/u-220/file-formats/index.md#C2), [B4](#B4)) |
| W6 | 0x1C9A2 | status | This is ROM PLAY Card., Formated for ROM PLAY. | card messages for ROM Play data (inferred) |
| W7 | 0x1C221 | test mode | ==< U-220 TEST MODE >===, 1. LCD Cont. & LED Test, 2. RAM Test … 10. Effect Test | the test mode's title and items ([T1](#T1) to [T9](#T9), [K2](#K2)) |
| W8 | 0x1C63D | test mode | 11. Memory Initialize, Press [ENTER] to Execute; 12. Factory Data Load | the memory clear inside test mode ([K3](#K3)) and a twelfth item that loads the factory data |
| W9 | 0x1B800 | errors | Key Scanner Error!, Internal Battery Low!, Illegal PCM Card!, Please, take it out., MIDI Buffer Full!, Internal Memory Error!, SysEx Check Sum Error!, SysEx Data Length Error!, MIDI Off Line! | the message table |
| W10 | 0xEF68 | status | MIDI 1 RCV CHANNEL, MIDI 2 RCV STATUS, MIDI 3 XMT CONDITION (stored back to front) | very likely the MIDI Monitor's pages (inferred; [menu-map S9](https://wiki.jamtronix.com/u-220/menu-map/index.md#S9)) |
| W11 | 0x1D05E | menu | Edit, Setup, Patch, Timbre, Rythm … Edit/Setup/M.Tune, Edit/Patch/Effect/Chorus … Data/Util/ROM Play | the menu words and the page titles, written as paths |
| W12 | 0x1BA01 | algorithms | Room1, Room2, Room3, Hall1, Hall2, Gate, Delay, CrossDelay | the reverb types, 10-character fields padded with spaces |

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
| Q5 | Where the 1.02 code shows a developer credit stored with each byte one higher (`0x20A0`); the titles "HIGHLANDER" (`0x10142`) and "U MIGHT BE THE 1" (`0x13CA2`) near it are the two ROM Play demo songs the owner's manual lists |
