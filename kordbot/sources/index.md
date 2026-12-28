# ISLA KordBot: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | KordBot user manual (KordBot+) | firmware build of 30 Sep 2026 | [ISLA Electronics downloads](https://islaelectronics.com/downloads) ([PDF](https://files.islaelectronics.com/downloads/KordBot-User-Manual-2026-09-30.pdf)) | all documented MIDI, the panel, pages, storage |
| D2 | KordBot user guide (first firmware) | 2017 | [PDF](https://files.islaelectronics.com/downloads/KordBot_Manual_v1.pdf) | the first-generation timebase |
| D3 | KordBot firmware updater page | read 20 Dec 2026 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) | the update procedure; its JavaScript for the DFU IDs, the start address and the file check |

## Firmware builds read

| ID | File | Bytes | SHA-256 | From |
|---|---|---|---|---|
| B1 | `kordbot-combo.bin`, KordBot+ of 5 Oct 2026 | 1,023,668 | `9dff440bb087a93b13d405659b2564acf5e8f301f12eac634893b899cedc7600` | [the maker's updater](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin) |
| B2 | `kordbot_20261005.upf`, the same for the SD card (not decoded) | 1,016,552 | `2aea2e1c20b97755da6582fb72cc1b7f4741581da1e8fc73166b9d6a851b4837` | [the maker's downloads page](https://islaelectronics.com/downloads) |

One unit was examined, on 25 Dec 2026: its flash held B1 byte for byte.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | reading B1 |
| T2 | [Unicorn](https://github.com/unicorn-engine/unicorn) | running parts of B1 in an emulator: the file loader, the card code |
| T3 | [dfu-util](https://dfu-util.sourceforge.net/) | reading and writing the flash of the unit |
| T4 | a text search of the updater's JavaScript | the WebUSB/DFU facts |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [devanlai/webdfu](https://github.com/devanlai/webdfu) | the WebUSB DFU library the maker's updater uses |
| A2 | [elektronauts: KordBot thread](https://www.elektronauts.com/t/kordbot/17755?page=13) | owner reports: an STM32F4, the old install script |
| A3 | [Sound On Sound's review](https://www.soundonsound.com/reviews/isla-instruments-kordbot) | the hardware and ports |
| A4 | [Synthtopia: ISLA Electronics update](https://www.synthtopia.com/content/2026/05/30/isla-electronics-update-on-caladan-s2400-kordbot/) and [new firmware preview](https://www.synthtopia.com/content/2026/06/06/isla-electronics-previews-new-kordbot-firmware/) | the company's return and KordBot+ |
| A5 | [altstrument.org: KordBot](https://altstrument.org/devices/isla-kordbot/) | the custom-firmware directory's entry, which lists [disk0rd](https://altstrument.org/firmware/isla-kordbot/disk0rd) |

Apart from our own [disk0rd](https://github.com/jonnosan/jtx-disk0rd) we found no alternative firmware, SysEx specification, schematic, teardown or reverse-engineering project. [altstrument.org](https://altstrument.org/devices/isla-kordbot/)
lists disk0rd alone.
