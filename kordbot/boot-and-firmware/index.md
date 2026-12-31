# ISLA KordBot: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Two firmware generations: the original (2017 user guide; last updates 2021) and **KordBot+** (2026), a rewrite the maker calls the final firmware, free for existing units | documented |
| B2 | The KordBot+ file is published at [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin) (1,023,668 bytes; "released 2026-10-05" on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)) | documented |
| B3 | It is a **raw flash image from `0x08000000`, not encrypted, compressed or signed**: 32 KB of boot loader, then the application at `0x08008000`. A unit's flash read out over DFU was the same byte for byte, with nothing behind it | code; measured 25 Dec 2026 |
| B4 | The maker's [downloads page](https://islaelectronics.com/downloads) also lists `kordbot_20261005.upf` for updates from the SD card. Its contents are scrambled (method not identified); its first 16,391 bytes are the same as in the 2021 `.upf` files | documented (the files); code (the comparison) |
| B5 | The firmware version is shown in Setup > About | documented |
| B6 | The flash isn't read protected: the whole of it can be read out in update mode | measured 25 Dec 2026 (one unit) |

## Interesting strings

From `kordbot-combo.bin` of 5 Oct 2026 ([B1](https://wiki.jamtronix.com/kordbot/sources/index.md#B1)); curated, not every string (the image also holds the
LVGL graphics library's file names and checks). Addresses are flash addresses, the file at `0x08000000` ([J3](#J3)):
below `0x08008000` is the boot loader, above it the application.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x08093E18 | date | Oct  5 2026 22:18:52 | the build's date and time stamp, the day of the release ([B2](#B2)) |
| W2 | 0x080AAC34 | version, credit | KordBot Plus, Firmware %.*s, islaelectronics.com, Additional chord presets courtesy of Musician Paradise, included with permission. More chord packs at | the About page ([B5](#B5), [menu-map S21](https://wiki.jamtronix.com/kordbot/menu-map/index.md#S21)) |
| W3 | 0x08005D8B | loader | Kordbot Bootloader, [BOOT] check_for_update() returned %d, forced=%d, [BOOT] jump to application..., [BOOT] Main application invalid, Please try to upgrade (MSP=0x%08x) | the boot loader's messages on its serial port ([K5](#K5), [K6](#K6)) |
| W4 | 0x08005B0A | updater | [ISLA Kordbot v1 update], bad CRC!, bad image tag!, update contains %d blocks, refusing to erase a sector used by the bootloader | the card update's reader: the tag is very likely the header of a `.upf` once unscrambled, and the CRC is on the update file, not on the application (inferred; [Q3](#Q3)) |
| W5 | 0x08005D17 | loader | [sdc ] no card, [sdc ] size %8d name %s FORCED!, [sdc ] no update files | the boot loader's look on the card for an update ([K5](#K5), [S3](#S3)); FORCED marks a forced update; what forces one is not traced (inferred) |
| W6 | 0x080AD305 | status | Mounting SD card..., If this hangs, the card or controller is stuck., Mount FAILED | the application's own card mount screen; the black screen at power-on is in the boot loader ([S3](#S3)) |
| W7 | 0x080A71E4 | test mode | HW TEST (X to exit), KEY: none, STRIP: --, BLE: %s, PAD TEST (X to exit) | the Hardware Test and Pad Test screens ([K4](#K4), [menu-map S16](https://wiki.jamtronix.com/kordbot/menu-map/index.md#S16)) |
| W8 | 0x080AB88F | parameters | Style Extension, Style Color, Style Spread, Style Bass, Style Smooth, Style Vary, Style Articulation, Style Key, Style Explore | labels of the dropped Styles mode, with "Style Pack" at 0x080A7559 ([L1](#L1)) |
| W9 | 0x080B01FB | status | ISLAINST, KordBot SD, 1.00 | the vendor, product and revision the SD card shows as a USB drive ([menu-map S20](https://wiki.jamtronix.com/kordbot/menu-map/index.md#S20)) |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | USB power switches it on (there is no power switch); it opens in the state it was last left in (play mode, settings, pads, arpeggiator, sequencer), saved automatically | documented |
| K2 | **Update mode**: hold the button in a pinhole under the unit while plugging in USB. The unit then appears as ST's DFU device (VID `0x0483`, PID `0xDF11`), which is the STM32's ROM boot loader. The screen stays dark | documented (the button, on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)); measured 25 Dec 2026 |
| K3 | Setup > Reboot restarts it, saving first | documented |
| K4 | No power-on key combination or test mode at start-up is documented; Setup > Hardware has a Hardware Test and a Pad Test | documented |
| K5 | The boot loader blanks the screen, looks on the SD card for an update, checks that the application starts with a plausible stack pointer and an odd flash address, and jumps to it. **It checks no signature or checksum** | code |
| K6 | The boot loader writes its messages to a serial port on the board, not to the screen | code |
| K7 | A SysEx message on USB also leads to update mode ([midi-undocumented.md](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md), M1) | code; measured 25 Dec 2026 |

## A black screen with an SD card in

| ID | Point | Tag |
|---|---|---|
| S1 | With some SD cards the unit never starts: black screen, no USB port, no recovery within six minutes. Without the card it starts, and the same card then works when put in while the unit is on | measured 25 Dec 2026 (one 4 GB card) |
| S2 | Owners describe the same, with no pattern in size or brand of card ([the maker's forum](https://forum.islaelectronics.com)) | reported |
| S3 | It stops **in the boot loader, before the application runs**. The card check there has waits that never end if the card doesn't answer: one without any limit for the end of a transfer (`0x08003F48`), and one whose limit is 49.7 days (`0x08003A12`) | code; inferred (which of the two it is) |
| S4 | Skipping that check cures it: with the call at `0x080054D6` replaced by "no card", the unit started with the same card in after 4 s, and the application mounted it | measured 25 Dec 2026 |
| S5 | So a card that does this isn't faulty, and formatting it doesn't help. Without a change to the firmware: start the unit first, then put the card in | inferred; measured 25 Dec 2026 (the workaround) |
| S6 | [disk0rd](https://jtx-disk0rd.jamtronix.com) makes the change of S4. The boot loader then no longer looks on the card at all, so the maker's `.upf` update from the card stops working; updating over USB still does | code; measured 25 Dec 2026 |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) runs in Chrome, Edge or another Chromium browser over HTTPS (WebUSB). On Windows the WinUSB driver must be installed once with [Zadig](https://zadig.akeo.ie/) | documented |
| U2 | It uses [devanlai/webdfu](https://github.com/devanlai/webdfu) (`dfu.js`, `dfuse.js`), chooses the interface named "Internal Flash", sets the start address to `0x08000000` and downloads the whole file | code (the updater's JavaScript) |
| U3 | Recovery: the DFU loader is in the STM32's ROM, so a failed write can be repeated from the pinhole start. The [dfu-util](https://dfu-util.sourceforge.net/) command-line tool works too | measured 25 Dec 2026 (written and read back with both ways in) |
| U4 | The first-generation firmware used an install script that owners reported did not work on macOS ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)) | reported |
| U5 | **Changed firmware runs**: with no signature or checksum to satisfy, an image with our own code in the free space behind it was written over DFU and started | measured 25 Dec 2026 |
| U6 | [disk0rd](https://jtx-disk0rd.jamtronix.com) ([source](https://github.com/jonnosan/jtx-disk0rd)) is such an addition, by the author of these pages; v1.0 is the public release. It is applied in the browser to the owner's own copy of the maker's file | measured 25 and 27 Dec 2026 |
| U7 | A write broken off part way (the cable pulled at 38%): the unit stays dark and does not appear on USB, as the boot loader finds a plausible application start and jumps into it with no sum check. The pinhole start into the ROM loader brought it back. If the computer doesn't see update mode, unplug the USB adapter and everything else on it, then try again | measured 27 Dec 2026 |

## Left in the image

| ID | Point | Tag |
|---|---|---|
| L1 | **Styles**, a genre chord mode of the 2026 beta, was [dropped before release](https://forum.islaelectronics.com/t/kordbot-plus-styles-play-mode-missing-from-f1/12604), but screens and labels for it are still in the image. F1 steps through a table at `0x080AC528` that leaves mode 3 out, and the mode-set function turns 3 into 1 (`0x08020672`). Whether the rest of the mode is complete isn't known | code |

## Ghidra quick start

For your own session on your own copy of the KordBot+ file ([B1](https://wiki.jamtronix.com/kordbot/sources/index.md)); we publish no image. The labels
file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/kordbot/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `kordbot-combo.bin` of 5 Oct 2026, the maker's file: 1,023,668 bytes, SHA-256 `9dff440bb087a93b13d405659b2564acf5e8f301f12eac634893b899cedc7600`, raw flash from `0x08000000` ([B2](#firmware-images)) | code |
| J2 | Language | `ARM:LE:32:Cortex` (STM32, Cortex-M), Ghidra's own Arm support, raw binary, base `0x08000000` | code |
| J3 | Memory blocks | one flash block from `0x08000000` holding the whole file: the 32 KB boot loader, then the application at `0x08008000` ([memory map](https://wiki.jamtronix.com/kordbot/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the boot loader's vector table at `0x08000000`; its jump to the application is at `0x080054FA`, and the application's own vector table is at `0x08008000` | code |
| J5 | Where to start | the boot loader's card wait `0x08003A12`; the `.kmb` bank reader `0x0801F750` (writer `0x080784A8`) and the `.kbs` state reader `0x080747D4` (writer `0x08078638`); the left-over Styles mode table `0x080AC528` | code |
| J6 | Traps | the boot loader checks only the application's stack pointer and an odd flash address before jumping: no signature or checksum. `0x08003F48` waits for ever on a failed card read, which is the black screen ([why](#a-black-screen-with-an-sd-card-in)) | code |

## Open questions

| ID | Question |
|---|---|
| Q3 | How a `.upf` file is scrambled |
