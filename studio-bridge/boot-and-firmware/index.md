# Studio Bridge: boot and firmware

## Firmware images

| ID | Item | Detail | Tag |
|---|---|---|---|
| F1 | Releases | V1.00 (first) and V1.01 (2 Apr 2026: fixes a white-screen start-up hang and a key lock-up after the DATE/TIME screen) | documented (release notes) |
| F2 | Image file | `StudioBrg_0018.101`, 2,525,216 bytes, inside TASCAM's update zip | code |
| F3 | Header | a 0x20-byte header: magic `M24R_A`; build number; date (big-endian year, month, day); file size (big-endian 32-bit) | code |
| F4 | Obfuscation | the image is **not plain**: every byte is passed through one **fixed 256-entry substitution table** (a byte-for-byte remap, the same for every position — no compression, no per-position key). Undo it and the file is an ordinary Blackfin LDR boot stream. The table belongs to the vendor's tooling, not the image | code |
| F5 | Format underneath | a **Blackfin LDR boot stream**: 16-byte block headers (block-code sign byte, header checksum, flags, DMA code, a 32-bit target address, a 32-bit byte count, an argument), little-endian, 1,728 blocks that tile with no gap, the last one carrying the final flag. Every header's 16 bytes XOR to zero, which is the check that the de-substitution is right | code |
| F6 | Version on the unit | read over USB (control id `31`): V1.00, build 17, 19 Aug 2024 | measured 14 Dec 2026 |

**Why it looks un-decodable at first:** a plain `strings` on the raw file finds nothing, because the substitution
moves ASCII out of its range. Run the file through the table and the whole debug-built source tree, the menu text
and the command names appear. The substitution table can be recovered from TASCAM's own update tool (which must
hold it to build an update file); the table is not reproduced here.

## Memory map (from the LDR block targets)

The LDR headers give each block's load address, so the runtime map falls straight out [code]:

All rows: code (the LDR block headers).

| ID | Region | Load address | What |
|---|---|---|---|
| M1 | L1 instruction SRAM | 0xFFA00000 | fast code: the RTOS and drivers (no USB/MIDI command handling) |
| M2 | L1 data SRAM | 0xFF800000 | small data, jump tables, string constants |
| M3 | SDRAM (application) | 0x00001000–0x001D88BC | ~1.9 MB: the whole application (≈3,900 functions), strings, tables |
| M4 | SDRAM BSS | 0x001D88BC on | zeroed |
| M5 | font data | 0x0666C004, 0x066A9580 | ~507 KB of LCD glyph/font bitmaps (no code; the text renderer picks a font bank here) |
| M6 | L2 SRAM data | 0xC808xxxx | ~60 KB of initialised data and globals |
| M7 | DDR type tag | 0x07FFFFF0 | a `TEAC`-tagged word at the top of SDRAM holding the SDRAM part type, read at boot and shown in the test mode (`1G ES` / `1G PR` / `2Gbit`) |

The debug build carries `__FILE__`/line asserts, so the source paths (`..\src\uquest\...`) name the modules.

## Interesting strings

From V1.01 ([R2](https://wiki.jamtronix.com/studio-bridge/sources/index.md#R2)); curated, not every string. Addresses are run addresses in the SDRAM application
block, after the byte substitution is undone ([F4](#F4), [J6](#J6)); the raw file shows none of this text.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x001D5588 | version | TASCAM Studio Bridge | the product name; also `Model:Studio Bridge` at 0x001AFC08 on the test mode's VERSION screen |
| W2 | 0x00116338 | updater | PROGRAM UPDATE, No Update File, F/W UPDATE, COMPLETE, PLEASE POWER OFF | the SD-card update screens ([K2](#K2), [U1](#U1)) |
| W3 | 0x001B03C0 | test mode | TEST MODE | the factory test mode's title ([K1](#K1)) |
| W4 | 0x001AF188 | test mode | AUDIO1, AUDIO2, VOLUME, CARD, SWITCH, VERSION, MIDI, TEST MENU | some of the test menu's item names ([T1](#T1)–[T11](#T11)) |
| W5 | 0x001AF254 | test mode | Hello world! | the MIDI check's test message: sent out, and the 13 bytes received are compared with it ([T11](#T11)) |
| W6 | 0x001AFBA0 | test mode | VERSION Check, Dest :%02d, SN:%s, [REC]:DistClear, DistClear Done ! | the VERSION screen ([T10](#T10)); REC there zeroes two stored values and saves them. What "Dist" stands for is not known (inferred) |
| W7 | 0x001AF59C | test mode | RTC Check, [REC]:D/T Startup | the clock test ([T6](#T6)) |
| W8 | 0x001BE3D9 | loader | CREATED BY: Diamond Deployment Tool 3.4, CREATION DATE: Wed Sep 16 14:23:42 2015, LCMXO2-2000ZE, …DR-800D_CPLD.jed | the header of an embedded Lattice MachXO2 programming image; a second one at 0x001C3F19 is dated Fri Sep 18 21:22:07 2015. The project name points to a CPLD design carried over from another TASCAM product (inferred) |
| W9 | 0x001D4115 | loader | SSPI Embedded(tm) V%s 2012 | Lattice's slave-SPI programming library, so the firmware can program that CPLD itself (inferred) |
| W10 | 0x00139900 | parameters | MAKER, MODEL, FW VER., LATITUDE, LONGITUDE, SOURCE, INPUT LV, LOW CUT, LIMITER, … AD FILTER | recorded-file metadata field names (a `bext` tag sits nearby), with GPS fields the unit has no use for: code shared with TASCAM's field recorders (inferred) |

## Boot sequence

The boot ROM/loader (not in the file) loads the LDR blocks, then the application runs. Early in init the firmware
reads the held front-panel keys and, on certain combinations, enters a hidden mode (below). The application does
**not** construct addresses in the loader's own destination range, so the scatter-load is done by that external
loader, not by code in this image [code].

## Power-on key combinations

Held while the unit is switched on, specific key combinations enter hidden modes. Read from the boot combo matcher
in the V1.01 image, which compares the held keys against a table and rejects the combo if other keys are also down.
The key-identity mapping is cross-checked by the update combo matching TASCAM's documented Model 24 procedure.

| ID | Hold at power-on | Mode | Tag |
|---|---|---|---|
| K1 | **track 1 REC + track 2 REC** | **factory test mode** | code; **measured 15 Dec 2026** (entered a `TEST MODE` screen) |
| K2 | **STOP + REW** | firmware update (reads the SD card `UTILITY` folder; shows `No Update File` if none) | code; matches the documented Model 24 update combo |
| K3 | **STOP + REC + REW** | firmware downgrade | code; matches a reported Model 12 combo |
| K4 | PLAY + MENU; REC13 alone; (with an internal flag set) REC13 + REC15 | further entries in the table of combinations. Nothing in V1.01 was found to ask for the first two; what V1.00 does with them isn't known | code |

### The factory test mode (K1)

A full production-test suite with its own display task and a 12-item menu (navigate with the transport/dial, ENTER
to run a test). Read from the firmware and entered on a unit [code; measured 15 Dec 2026]:

All rows: code; measured 15 Dec 2026 (entered on a unit).

| ID | Menu item | Tests |
|---|---|---|
| T1 | AUDIO1, AUDIO2 | audio paths |
| T2 | VOLUME | a level check |
| T3 | CARD | the SD card |
| T4 | USB | USB on/off |
| T5 | LCD | the display |
| T6 | RTC | the real-time clock |
| T7 | ROM | an EEPROM read/write test |
| T8 | SWITCH | a key test: shows each control pressed, by name |
| T9 | BG | the backlight |
| T10 | VERSION | model, firmware version, serial, date, time |
| T11 | MIDI | a MIDI send/receive test |

The main screen is a live monitor: the current key by name, the encoder value, an LED field, the SD-card presence
and ADC type, and the SDRAM part type. **The ROM test writes the EEPROM and the CARD test can write the card** —
viewing the menus is harmless, running those two is not.

## Firmware update

| ID | Topic | Detail | Tag |
|---|---|---|---|
| U1 | SD-card route | hold STOP + REW at power-on; the unit reads a firmware file from the card's `UTILITY` folder and shows a `PROGRAM UPDATE` screen | code; documented (the family's update guide) |
| U2 | USB route | the USB control channel carries firmware-update commands (write-start, data transfer, data check, status), which TASCAM's Update Manager drives. **Never send these** | code |
| U3 | What the app refuses | the running application logs-and-ignores most of the control channel; the update path is a distinct set of commands | code |
| U4 | Recovery | no recovery path beyond the two update routes was found in the code | code (none found) |

## Ghidra quick start

For your own session on your own copy of V1.01 ([R2](https://wiki.jamtronix.com/studio-bridge/sources/index.md)); we publish no image and not the substitution table
(F4). The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/studio-bridge/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `StudioBrg_0018.101` from TASCAM's V1.01 zip: 2,525,216 bytes, SHA-256 `ee320b2bcd888625fbdf69f0443860a409569048476b4cc968a8577e40e25b18` ([R2](https://wiki.jamtronix.com/studio-bridge/sources/index.md)). Undo the byte substitution (F4), drop the 0x20-byte header (F3), then split the LDR stream into its blocks (F5) | code |
| J2 | Language | Blackfin, from the [Ghidra-Rare module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-AnalogDevices-Blackfin/blob/ghidra-rare/GHIDRA-RARE.md) (a community module; Ghidra has no Blackfin of its own) | code |
| J3 | Memory blocks | one block per LDR target, at the addresses its header gives ([memory map](#memory-map-from-the-ldr-block-targets)): the application in SDRAM `0x00001000`–`0x001D88BC`, L1 code `0xFFA00000`, L1 data `0xFF800000` (and `0xFF900000`), L2 data near `0xC808xxxx`, the DDR tag `0x07FFFFF0` | code |
| J4 | Entry points | the boot loader that unpacks the stream is not in the file; the L1 boot routine is `0xFFA00A2C`, and the application runs in SDRAM from `0x1000` | code |
| J5 | Where to start | the power-on combo matcher `0x0009784C` with its key lists `0x001B0AA8` and the scanner ids `0x001B0434` ([K1](#power-on-key-combinations)); the factory test task `0x00094C7C` and its 12-item menu table `0x001AF1E0`; the transport state machine `0x0003FFD0`; the set-serial screen `0x0005B3AC` and the parameter block near `0xC809FE90` | code |
| J6 | Traps | labels are at run addresses after decoding, not file offsets; the raw file shows no strings until the substitution is undone. Command `3A` writes the parameter block to flash, and `29` reboots the unit: read them, never send them ([C6, C9](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md#C6)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the combinations of K4 do anything on V1.00 |
| Q2 | The boot loader itself (not in the image file) |
