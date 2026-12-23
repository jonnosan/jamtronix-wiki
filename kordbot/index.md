# ISLA KordBot (KordBot+ firmware)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | ISLA Instruments (2017), now ISLA Electronics |
| I2 | Model(s) covered | KordBot: a chord, arpeggiator and (with KordBot+) 6-track sequencer controller with no sound of its own; 24 keys, a 4 × 8 grid of mod keys, 12 mem pads, 8 encoders, a touch strip, USB, DIN MIDI in/out, Bluetooth MIDI, an SD card |
| I3 | Firmware studied | **none read.** KordBot+ (manual build of 30 Sep 2026) as documented, and the maker's web firmware updater, whose JavaScript was read. The firmware file was not downloaded |
| I4 | Units examined | none for this write-up: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2017 (reported) |
| I8 | Latest official firmware | KordBot+ build of 5 Oct 2026 (documented: [islaelectronics.com](https://islaelectronics.com/support/kordbot-firmware-updater)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the KordBot+ manual's MIDI pages restated; no chart or SysEx document is published | [midi-documented.md](https://wiki.jamtronix.com/kordbot/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet studied (no firmware read) | [midi-undocumented.md](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chip family from the updater (an STM32) and an owner report (STM32F4); flash and RAM ranges from the updater's file check | [hardware.md](https://wiki.jamtronix.com/kordbot/hardware/index.md) |
| S4 | Boot and firmware update | **the update method read from the maker's updater**: WebUSB to the STM32's ROM DFU loader, a raw image written at `0x08000000`, a file check that expects two vector tables | [boot-and-firmware.md](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the SD card's folders and file types; no layout decoded | [file-formats.md](https://wiki.jamtronix.com/kordbot/file-formats/index.md) |
| S6 | Menu map | the top-level pages, Setup rows and sequencer views, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/kordbot/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The firmware is updated through the STM32's own ROM DFU loader**: [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) talks WebUSB to VID `0x0483` / PID `0xDF11` (ST's DfuSe), using [devanlai/webdfu](https://github.com/devanlai/webdfu), picks the "Internal Flash" interface and writes the file from `0x08000000` | code (the updater's JavaScript) |
| F2 | **The update file is a plain image**: the updater accepts it only if both offset 0 and offset `0x8000` start with a Cortex-M vector table (stack pointer in `0x20000000`–`0x20030000`, reset address in `0x08000000`–`0x080FFFFF`, Thumb bit set). So the file is unencrypted, with a 32 KB boot loader at `0x08000000` and the application at `0x08008000` | code (the check); inferred (the layout) |
| F3 | The published file, [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin), is 1,023,668 bytes, labelled KordBot+ released 5 Oct 2026 | documented |
| F4 | The main chip is reported as an **STM32F4** ([elektronauts thread](https://www.elektronauts.com/t/kordbot/17755?page=13)); the DFU IDs and the address ranges in F2 fit (up to 1 MB flash, 192 KB of RAM at `0x20000000`) | reported; inferred (the fit) |
| F5 | Because the ROM loader can't be overwritten, a failed update should always be recoverable by running the updater again | inferred |
| F6 | The manual documents a **Hardware Test** and a **Pad Test** under Setup > Hardware; no other test mode, SysEx, alternative firmware or reverse-engineering project was found | documented; inferred (searched 20 Dec 2026) |

## Sources

[sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
