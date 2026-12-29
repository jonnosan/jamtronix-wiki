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

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the combinations of K4 do anything on V1.00 |
| Q2 | The boot loader itself (not in the image file) |
