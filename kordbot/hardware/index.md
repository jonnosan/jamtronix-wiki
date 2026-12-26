# ISLA KordBot: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | USB | in, out | USB (type not stated) | power, USB-MIDI, SD card as mass storage | **powers the whole unit: runs on USB alone**; no power switch |
| IO2 | MIDI In | in | 5-pin DIN | MIDI | |
| IO3 | MIDI Out | out | 5-pin DIN | MIDI | |
| IO4 | Footswitch | in | jack (size not stated) | footswitch | sends a CC |
| IO5 | Expression | in | jack (size not stated) | expression pedal | not working in KordBot+ firmware |
| IO6 | SD card | in, out | SD card slot | storage and firmware updates | |
| IO7 | 9-12V DC | in | DC barrel | power | centre positive and 9 V per [the maker's forum](https://forum.islaelectronics.com/t/kordbot-dc-power-centre-neg-or-pos/3694) (reported); voltage range as printed on the case |

Bluetooth (BLE) MIDI is wireless, with no socket. No audio sockets.

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | 24 velocity-sensitive keys, 32 mod keys (4 × 8), 12 mem pads, 8 push encoders, F1–F4, SHIFT, ALT, Tick, X, < and >, a touch strip | documented |
| H2 | Display | an LCD with 32 display themes and a brightness setting | documented |
| H3 | I/O | USB (power, MIDI, SD mass storage; no power switch), 9-12V DC input, DIN MIDI in and out, Bluetooth MIDI, SD card, footswitch jack, expression jack (unused in KordBot+) | documented |
| H4 | CPU | **STM32F405ZGT6**: Cortex-M4, 1 MB flash | reported (read off [an owner's board photo](https://eu5.dh-cdn.net/uploads/db8181/original/3X/c/5/c5b6dd3a6f0cf10c7f5d2a395a69c164966b060b.jpeg)); measured 25 Dec 2026 (its DFU name lists that chip's 1 MB sector map) |
| H5 | Lights | the 32 mod keys, F1 to F4, SHIFT, ALT, Tick and X, and the 12 pads each have one, on or off | code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F405ZGT6 | everything | flash at `0x08000000`, RAM at `0x20000000`, 64 KB of core-coupled RAM at `0x10000000` | as H4; code (the addresses) |
| C2 | static RAM, 512 KB | patterns, MIDI Tools' buffers; not cleared at a restart | `0x64000000` | reported (seen on [an owner's photo](https://eu5.dh-cdn.net/uploads/db8181/original/3X/f/3/f32e6fbef134346cf8c96dacfd1442fc8a865d0d.jpeg)); code; measured 25 Dec 2026 |
| C3 | a colour display, 320 × 240, with ILI9341-style commands (`2A`, `2B`, `2C`, and `2E` to read it back) | the screen | commands at `0x60000000`, data at `0x60010000` | code; measured 25 Dec 2026 (read back) |

No schematic was found; the Bluetooth part is not identified.

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x08000000`–`0x08007FFF` | the maker's boot loader (32 KB) | code |
| A2 | `0x08008000` up | the application, with its vector table at the start; the file of 5 Oct 2026 ends 24.9 KB before the end of the flash, and what is behind it is empty | code; measured 25 Dec 2026 |
| A3 | `0x20000000`–`0x2001FFFF` | RAM (128 KB) | code |
| A4 | `0x10000000`–`0x1000FFFF` | core-coupled RAM: the graphics library's memory | code; measured 25 Dec 2026 |
| A5 | `0x64000000`–`0x6407FFFF` | the static RAM | code |

## Software inside

| ID | Part | Tag |
|---|---|---|
| L1 | The screens are drawn with [LVGL](https://github.com/lvgl/lvgl), version 9; its source file names and assert texts are in the image, which helps a reader a great deal | code |
| L2 | The card is read with FatFs. Its "create only if new" flag has no effect in this build: asked to create a file that exists, it gives no error | code; measured 25 Dec 2026 (in an emulator running the image) |

## Sources

The maker's manual, the firmware of 5 Oct 2026, one unit, and owners' photos (details in [sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md)). No schematic.
