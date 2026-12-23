# ISLA KordBot: hardware

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | 24 velocity-sensitive keys, 32 mod keys (4 × 8), 12 mem pads, 8 push encoders, F1–F4, SHIFT, ALT, Tick, X, < and >, a touch strip | documented |
| H2 | Display | an LCD with 32 display themes and a brightness setting | documented |
| H3 | I/O | USB (power, MIDI, SD mass storage; no power switch), DIN MIDI in and out, Bluetooth MIDI, SD card, footswitch jack, expression jack (unused in KordBot+) | documented |
| H4 | CPU | an STM32, from the DFU IDs its updater uses; reported as an **STM32F4** ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)) | code (the updater); reported (the family) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | STM32F4-series MCU | everything | flash at `0x08000000`, RAM at `0x20000000` | reported ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)); code (the addresses, from the updater) |

No teardown, schematic or board photo was found; the display, Bluetooth and SD parts are not identified.

## Memory map

From the maker's updater script, which checks a file before writing it (code), and what follows from it (inferred):

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x08000000`–`0x08007FFF` | a boot loader with its own vector table (32 KB) | code (a vector table is required at file offset 0); inferred (that it is a boot loader) |
| A2 | `0x08008000` up | the application, with its vector table at the start | code (a vector table is required at file offset `0x8000`) |
| A3 | up to `0x080FFFFF` | the end of the flash the check allows (1 MB); the published file is 1,023,668 bytes | code; documented (the size) |
| A4 | `0x20000000`–`0x20030000` | RAM: the range the check allows for the initial stack pointer (192 KB) | code |

## Sources

The maker's manual and updater page, and an owner report (details in [sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md)). No schematic.
