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

## Open questions

| ID | Question |
|---|---|
| Q1 | What the second header field is (a checksum over the image, probably) |
| Q2 | How the loader decides to stay in update mode after `03 30`'s reset, and what it does with the filler bits |
