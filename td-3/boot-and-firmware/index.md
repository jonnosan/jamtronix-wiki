# Behringer TD-3: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| W1 | Releases | 1.1.1 (Apr 2019), 1.2.1, 1.2.3, 1.2.4, 1.2.5, 1.2.6 (Mar 2020), 1.3.7 (Mar 2021) | reported (the maker's cloud listing, via [utajum/SynthHUB](https://github.com/utajum/SynthHUB)) |
| W2 | Distribution | `.syx` files in Music Tribe's public download bucket; Behringer's SynthTribe app fetches and sends them | code (the files download without a login); reported |
| W3 | Model code | `P0DTD`, in the update header and in the `04` reply | code; measured 15 Dec 2026 |

### The update file

| ID | Message | Contents | Tag |
|---|---|---|---|
| U1 | `F0 00 20 32 00 01 0A 03 30 F7` | first: switch the unit to its loader | code (the file) |
| U2 | `… 0A 0A …` | header: `00`, the image length as four 7-bit groups least significant first (1.3.7: 45,764), a second 28-bit field (1.3.7: 0x43442E; probably a checksum, not identified), `P0DTD` and `TD-3` (each zero-terminated), then the version as three bytes | code (the file) |
| U3 | `… 0A 0B …`, one per 256 image bytes | `00`, the block number as two 7-bit groups (low first), `00 00`, then **512 payload bytes carrying 256 image bytes** | code (the file) |

**The payload packing is unusual: one nibble per wire byte, in bits 2–5, high nibble first.** Bits 0, 1 and 6
of every wire byte are filler. None of the common seven-into-eight packings gives anything but noise. What
settled it: the header's length divided by the block count is exactly 256, so the 512 wire bytes carry two
bytes per image byte; and over the whole payload bits 0, 1 and 6 are set about half the time while bits 2–5 are
biased the way code is. Decoded this way the image starts with a valid Cortex-M vector table and contains the USB
device descriptor (VID 0x1397, PID 0x1226). 1.2.6's file decodes the same way. The image is not encrypted [code].

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The loader occupies the first 10 KB of flash and starts the application at 0x08002800 (vector table: stack 0x20001A20, reset 0x08002A91) | code |
| B2 | **Early in start-up the application checks the flash protection and, if the chip is not already at read-protection level 1, programs the option byte at 0x1FFFF800 to 0xBB (level 1) and resets.** So after a unit's first boot its flash, loader included, can't be read with a debugger. It never sets level 2 (0xCC, permanent). In 1.2.6 and 1.3.7 | code |
| B3 | 1.3.7 reads a strap pin (GPIO B bit 15) once, which selects between two internal tables and enables the CC 74 output (one image for two board variants, inferred). 1.2.6 doesn't read it | code |
| B4 | No power-on key combination for update mode is known; the loader is entered from the running application with `03 30` | code; reported |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U4 | Entering | SysEx `03 30` (accepted with **any** Behringer model bytes). The application sets a flag, makes two calls through function pointers in RAM, waits 100 ms and resets the processor (AIRCR). How the loader knows to stay in update mode is not in the application | code |
| U5 | In update mode | all LEDs lit; the USB PID changes to 0x1227; each block is acknowledged | reported |
| U6 | Downgrades | owners report sending older `.syx` files with general SysEx tools, and recovering units left in the loader by sending 1.2.4 | reported |
| U7 | Custom firmware | the format above is complete except the second header field; the loader can't be read to see what it checks. Not attempted | code; inferred |

## Ghidra quick start

For your own session on your own copy of 1.3.7 ([B1, B2](https://wiki.jamtronix.com/td-3/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/td-3/ghidra-labels.csv) (11 routines, RAM and I/O addresses of the application, and three EEPROM
regions), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Its addresses are for
1.3.7; 1.2.6 is a different build.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 45,764-byte application of 1.3.7 ([B2](https://wiki.jamtronix.com/td-3/sources/index.md#firmware-builds-read)), decoded from the maker's `.syx` ([B1](https://wiki.jamtronix.com/td-3/sources/index.md#firmware-builds-read)): take the `0B` blocks in order, and from each one's 512 payload bytes take bits 2–5 of every byte as a nibble, high nibble first, giving 256 image bytes; cut the result to the header's length ([U2](#U2), [U3](#U3)); check the SHA-256 | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:Cortex` (the GD32F350's Cortex-M4), raw binary loader, little-endian | code |
| J3 | Memory blocks | the image at `0x08002800`, to `0x0800DAC3`. Uninitialised: RAM `0x20000000`–`0x20001FFF`; the option bytes at `0x1FFFF800`; the peripherals the labels and [the memory map](https://wiki.jamtronix.com/td-3/hardware/index.md#memory-map) name, at least `0x40000000` (timer 1), `0x40012C00` (timer 0), `0x40013800` (USART0, DIN MIDI), `0x40022000` (flash controller) and `0x48000400` (GPIO B). The serial EEPROM is not memory-mapped (it is on I2C, bus address 0xA0): for its three labels, add an overlay block named `EEPROM` from `0x0000` to `0x31FF`, which only holds the names ([the EEPROM map](https://wiki.jamtronix.com/td-3/file-formats/index.md)) | code |
| J4 | Entry points | the Cortex-M vector table at `0x08002800`: initial stack `0x20001A20`, reset `0x08002A91` (Thumb, so the code is at `0x08002A90`); the default handler, a branch to itself, at `0x08002AAA` | code |
| J5 | Where to start | the flash-protection check `0x080077A0` ([B2](#B2)); the calibration message `0D` at `0x0800AB20` ([T15](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T15)); the factory-jig calibration routine `0x08003144` ([T16](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#T16)); the reset function pointers in RAM at `0x20000008` and `0x2000001C` used by `03 30` ([U4](#U4)) | code |
| J6 | Traps | the payload packing is one nibble per wire byte, not a seven-into-eight packing: every other decoding gives noise; the loader (`0x08000000`–`0x080027FF`) is in no update file and a unit's flash can't be read once it has booted ([B2](#B2)), so calls below `0x08002800` go nowhere; 1.3.7 reads a strap pin and picks one of two tables ([B3](#B3)), 1.2.6 doesn't | code |

## Interesting strings

The decoded application image holds **one** printable string; the USB device descriptor's text (manufacturer,
product) is not among them, so it lives in the loader (`0x08000000`–`0x080027FF`), which no update file carries.

| ID | Address | Text | What it is | Tag |
|---|---|---|---|---|
| S1 | `0x08003884` | `metalorAfoxmailDcom` | The 19-byte fixed pattern the test-mode EEPROM read-back self-test writes to 0x3FC0 and reads back ([test mode](https://wiki.jamtronix.com/td-3/midi-undocumented/index.md#test-mode-50-01)). Literal bytes (`A` = 0x41, `D` = 0x44), used only as recognisable test data; it reads like an obfuscated developer address `metalor@foxmail.com` (foxmail.com is a Tencent webmail). The image's only reference is the self-test | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the second header field is (a checksum over the image, probably) |
| Q2 | How the loader decides to stay in update mode after `03 30`'s reset, and what it does with the filler bits |
