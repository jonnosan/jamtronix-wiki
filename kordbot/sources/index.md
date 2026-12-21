# ISLA KordBot: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | KordBot user manual (KordBot+) | firmware build of 30 Sep 2026 | [ISLA Electronics downloads](https://islaelectronics.com/downloads) ([PDF](https://files.islaelectronics.com/downloads/KordBot-User-Manual-2026-09-30.pdf)) | all documented MIDI, the panel, pages, storage |
| D2 | KordBot user guide (first firmware) | 2017 | [PDF](https://files.islaelectronics.com/downloads/KordBot_Manual_v1.pdf) | the first-generation timebase |
| D3 | KordBot firmware updater page | read 20 Dec 2026 | [the updater page](https://islaelectronics.com/support/kordbot-firmware-updater) | the update procedure; its JavaScript for the DFU IDs, the start address and the file check |

## Firmware builds read

None. The file the updater installs is [`kordbot-combo.bin`](https://islaelectronics.com/firmware/kordbot/kordbot-combo.bin)
(1,023,668 bytes, KordBot+ of 5 Oct 2026); we have not downloaded or read it.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a text search of the updater's JavaScript | the WebUSB/DFU facts |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [devanlai/webdfu](https://github.com/devanlai/webdfu) | the WebUSB DFU library the maker's updater uses |
| A2 | [elektronauts: KordBot thread](https://www.elektronauts.com/t/kordbot/17755?page=13) | owner reports: an STM32F4, the old install script |
| A3 | [Sound On Sound's review](https://www.soundonsound.com/reviews/isla-instruments-kordbot) | the hardware and ports |
| A4 | [Synthtopia: ISLA Electronics update](https://www.synthtopia.com/content/2026/05/30/isla-electronics-update-on-caladan-s2400-kordbot/) and [new firmware preview](https://www.synthtopia.com/content/2026/06/06/isla-electronics-previews-new-kordbot-firmware/) | the company's return and KordBot+ |

We found no alternative firmware, SysEx specification, schematic, teardown or reverse-engineering project. The device
is not listed on [altstrument.org](https://altstrument.org/).
