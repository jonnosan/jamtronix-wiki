# ISLA KordBot: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | Two firmware generations: the original (2017 user guide; last updates 2021) and **KordBot+** (2026), a rewrite the maker calls the final firmware, free for existing units | documented |
| B2 | The KordBot+ file is published at [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin) (1,023,668 bytes; "released 2026-10-05" on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)). We did not download it | documented |
| B3 | The file is a raw flash image from `0x08000000`: [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) accepts it only if offsets 0 and `0x8000` both start with a Cortex-M vector table, and writes it unchanged. So it is **not encrypted or signed**, and "combo" = the boot loader and the application together | code (the updater's JavaScript); inferred (the reading) |
| B4 | The maker's [downloads page](https://islaelectronics.com/downloads) also lists `kordbot_20261005.upf` for KordBot+, and older `.upf` and `.dfu` files: a second container (`.upf`, for an SD-card or app update path) whose format is not known | documented (the files); not decoded |
| B5 | The firmware version is shown in Setup > About | documented |

## Boot sequence

| ID | Point | Tag |
|---|---|---|
| K1 | USB power switches it on (there is no power switch); it opens in the state it was last left in (play mode, settings, pads, arpeggiator, sequencer), saved automatically | documented |
| K2 | **Update mode**: hold the button in a pinhole under the unit while plugging in USB. The unit then appears as ST's DFU device (VID `0x0483`, PID `0xDF11`), which is the STM32's ROM boot loader | documented (the button, on [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater)); code (the IDs) |
| K3 | Setup > Reboot restarts it, saving first | documented |
| K4 | No power-on key combination or test mode at start-up is documented; Setup > Hardware has a Hardware Test and a Pad Test | documented |

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) runs in Chrome, Edge or another Chromium browser over HTTPS (WebUSB). On Windows the WinUSB driver must be installed once with [Zadig](https://zadig.akeo.ie/) | documented |
| U2 | It uses [devanlai/webdfu](https://github.com/devanlai/webdfu) (`dfu.js`, `dfuse.js`), chooses the interface named "Internal Flash", sets the start address to `0x08000000` and downloads the whole file | code (the updater's JavaScript) |
| U3 | Recovery: the DFU loader is in the STM32's ROM, so a failed write can be repeated from the pinhole start | inferred |
| U4 | The first-generation firmware used an install script that owners reported did not work on macOS ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)) | reported |
| U5 | A custom firmware would be possible in principle: the image is plain, the chip is a common ARM part, and the loader can't be bricked. No alternative firmware exists that we could find | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Is the 32 KB at the start of the file a boot loader of ISLA's own (for SD-card updates, say), and what does it do before jumping to `0x08008000`? |
| Q2 | Which STM32F4 part exactly (flash and RAM sizes)? |
| Q3 | What a `.upf` file is (the application alone, wrapped for the 32 KB boot loader?) and how it is installed |
