# Arturia MiniBrute 2S: boot and firmware

## Firmware images

Arturia distribute **one update file for both the MiniBrute 2 and the MiniBrute 2S**. The file is
`minibrute2_Firmware_Update_<version>.led`; the latest is `1.0.18.73` (Feb 2018), and `1.0.12.37` is an earlier
build. Sizes and SHA-256s are in [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md).

The `.led` is plain ASCII hex, two characters per byte, no line breaks. Decoded, it is 80 records:
`<length, 2 bytes, high byte first> 68 74 DA 44 <payload> <checksum, 2 bytes, low byte first>`. The length counts everything after
itself. The checksum is the two's complement of the byte sum of everything between the length and the checksum. All 80 verify in both
builds. (code)

| ID | Records | Payload | Tag |
|---|---|---|---|
| R1 | 68, length `0x081C` | `09 <addr24> 00 00`, `0A 00 00 00 08 00`, 2048 data bytes, `0B <addr24> 08 00`, four zero bytes; addresses `0x004000` to `0x025800` | code |
| R2 | 11, length `0x0010` | an address only, `0x026000` to `0x02B000`; by their form "erase this page" | code; inferred |
| R3 | last, length `0x0828` | page `0x02B800`, all `0xFF` but its last two bytes, then closing `0D` and `0E` fields | code |

The image starts with a Cortex-M3 vector table at `0x08004000`. Code and constants end at `0x08025DD0` (about 135.5 KB; `0x08025F08` in
`1.0.12.37`), and the covered range ends at `0x0802BFFF`. The two bytes at `0x0802BFFE` are an **image checksum**: the 16-bit two's
complement, low byte first, of the byte sum of `0x08004000` to `0x0802BFFD`, with empty bytes as `0xFF`. It is `0x71E2` in `1.0.18.73`
and `0xD074` in `1.0.12.37`. (code)

## Interesting strings

From the 1.0.18.73 update, its records unpacked to the flash image as [J1](#J1) says ([FW1](https://wiki.jamtronix.com/minibrute-2s/sources/index.md#firmware-builds-read));
curated, not every string. Addresses are CPU addresses in the flash (image offset + `0x08004000`). The display has four
characters, so its words are packed back to back in four-character fields, with no terminator. There is no build
date or version text in the image ([firmware update](#firmware-update)).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x08022994, 0x080229AC | version | Arturia MiniBrute 2S; Arturia MiniBrute 2 | the two model names, picked by the PC15 strap ([boot sequence](#boot-sequence)); likely the USB product name (inferred) |
| W2 | 0x080229C0 | status | Rst , Calb | the display words of the two power-on erases ([P1](#P1), [P2](#P2)) |
| W3 | 0x08025B88 | status | Arturia, AUDIO Config, AUDIO Interface, MIDI In, MIDI Out | USB descriptor strings: maker, configuration, interface and the two MIDI ports (inferred) |
| W4 | 0x08025C24 | version | Arturia MiniBrute mkII xxx | a second product-name string, with a placeholder `xxx`, beside a USB string descriptor (inferred) |
| W5 | 0x08022B90 | parameters | Velo, Pres, 1V, 2V, 5V, 8V, Sin, Tri, Saw, Sqr, SnH, Ptch, Gate, Mod, Volt, Env, Lfo, BnkA … BnkD | display words for the settings: CV sources and ranges, waveforms, banks |
| W6 | 0x080230A8 | menu | Hold, Qnt8, Qnt4, Qnt2, Qnt1, Q1/2 … 1/32, Up, Down, Inc, Exc, Rand, Ordr, UpX2, DnX2, Gate, 1PPS, Korg, 24PQ, 48PQ | the label table: quantise grid, arpeggiator modes and clock types ([file-formats](https://wiki.jamtronix.com/minibrute-2s/file-formats/index.md#label-table)) |
| W7 | 0x08023114 | menu | None, Chro, Funk, Boya, Coun, Blue, Motu, Gold | the demo-pattern names at the end of the label table; `Gold` is new in 1.0.18.73 ([menu-map S26](https://wiki.jamtronix.com/minibrute-2s/menu-map/index.md#S26)) |

## Boot sequence

The reset vector is `0x0800DD2D`; `main()` is at `0x0800B84C`. It reads a strap on pin PC15 to learn the model, loads settings, patterns
and chain, reads the keys once, and shows the version (`1.0.18`) on the four-character display. (code)

On the 2S two key combinations are tested at that moment (`0x0800BDD6` to `0x0800BE7C`). **Neither asks first.**

| ID | Held at power-on | Display | What it erases | Tag |
|---|---|---|---|---|
| P1 | **SAVE + COPY + PASTE + ERASE** | `Rst ` | all 64 patterns, the chain and the settings; the settings return to their defaults, the factory patterns do not come back | code; untried |
| P2 | **16 + 32 + 48 + 64** (page buttons) | `Calb` | the pad calibration; all pads fall back to one common threshold. Patterns and settings are kept | code; untried |

The MiniBrute 2 has a power-on reset of its own (`0x0802289C`) with the same erase as P1. (code)

## Firmware update

The update is installed with the MIDI Control Center over USB (documented). The application does not program itself. **The message
`F0 5A 57 6E 28 3C 4E 44 F7`, and command `26` of the SysEx protocol, erase the flash page at `0x0803F800` and write the eight bytes
`FF 95 3A A3 55 5A A5 AA` there**; the application then carries on and never reads them (`0x0802088C`) (code). The likely reading is a
request to a resident bootloader, in the 16 KB below `0x08004000`, to take an update at the next power-on (inferred). **Don't send
either to try it.**

The application also writes its own flash for the USB serial text and the calibration (`0x08020908`). No signature check was found in
the application; what the bootloader checks is not known, as it is not in the file. (code)

**Version between builds:** the two builds differ across the whole image. The version is held as constants: `1, 0, 0x12` where it is put
on the display, and `49 12 00 01` in the Identity Reply, for 1.0.18.73. There is no build date. The label table gains one entry, `Gold`.
(code)

## Ghidra quick start

For your own session on your own copy of 1.0.18.73 ([FW1](https://wiki.jamtronix.com/minibrute-2s/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/minibrute-2s/ghidra-labels.csv) (10 routines, data and I/O addresses; all 10 import once the J3 blocks exist),
loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Addresses are for 1.0.18.73.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `minibrute2_Firmware_Update_1_0_18_73.led`, 287,184 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md#firmware-builds-read). Decode the ASCII hex to bytes, then walk the 80 records ([above](#firmware-images)): put the 2,048 data bytes of each R1 record at `0x08000000` + its 24-bit address, and fill the rest of `0x08004000`–`0x0802BFFF` with `0xFF`. The result is 163,840 bytes starting at `0x08004000`; its checksum at `0x0802BFFE` should hold | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (Thumb-2), compiler spec `default`, raw binary loader. The MCU is STM32F1-class ([I9](https://wiki.jamtronix.com/minibrute-2s/index.md#I9)) | code; inferred (the MCU family) |
| J3 | Memory blocks | flash: the image at `0x08004000`; SRAM `0x20000000`–`0x2000BFFF` (stack top `0x2000C000`); one uninitialised page at `0x0803F800` (0x800 bytes) for the update marker; I/O blocks for the peripherals the labels name: SPI2 `0x40003800`, USB `0x40005C00`, USART1 `0x40013800`, FLASH `0x40022000` ([hardware.md](https://wiki.jamtronix.com/minibrute-2s/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the vector table at `0x08004000`: initial SP `0x2000C000`, reset `0x0800DD2D`, the default handler `0x0800DD75`; `main()` `0x0800B84C` | code |
| J5 | Where to start | the SysEx dispatch `0x08010498` with its write and read handlers `0x080102F4` / `0x08010200`; the receive state machine `0x08010DBC` (jump table `0x08010DD0`); the Identity Reply builder `0x080117B4`; the power-on key tests at `0x0800BDD6`; the LED driver `0x0800F914`; the key shift registers read at `0x0801BCCC`; the label table `0x080230A8` ([hardware.md](https://wiki.jamtronix.com/minibrute-2s/hardware/index.md#memory-map)) | code |
| J6 | Traps | the decoded `.led` is not the flash: every 2 KB record carries its own header and trailer, so loading the decoded bytes, or stripping only a leading header, shifts and corrupts every address; unpack the records as J1 says. The 16 KB below `0x08004000` (likely the bootloader) is not in the file, so nothing there resolves. One image serves both models: the MiniBrute 2's paths (its reset `0x0802289C`) are live code, chosen by the PC15 strap. The decompiler loses track in the SysEx dispatch's jump tables; read those with a plain Thumb disassembly | code; inferred (the bootloader) |

## Open questions

| ID | Question |
|---|---|
| Q1 | What does the resident bootloader do with the marker, and what does it check in a file? |
| Q2 | Do P1 and P2 behave as read? Both are destructive |
