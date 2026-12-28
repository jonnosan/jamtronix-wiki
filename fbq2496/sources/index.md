# Behringer FBQ2496: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Feedback Destroyer Pro FBQ2496 user manual (English) | July 2013 edition, 15 pages | Behringer's; a dealer's copy: [gear4music.com](https://r2.gear4music.com/media/21/219254/download_219254.pdf) | the panel, the menus, the MIDI controller table, the specifications |
| D2 | Analog Devices, ADSP-21261 SHARC datasheet | current | [analog.com](https://www.analog.com/en/products/adsp-21261.html) | the part number, package, on-chip ROM and boot modes |
| D3 | Analog Devices, EE-231: booting the ADSP-2126x from SPI flash | Rev. 2 | [analog.com](https://www.analog.com/media/en/technical-documentation/application-notes/EE.231.Rev.2.08.07.pdf) | the SPI-flash boot |
| D4 | [BEHRINGER FBQ DESTROYER 2496 REPAIR](https://www.youtube.com/watch?v=ZhZ46HVf6Nw) (Gel TV, YouTube) | — | a repair video, the only footage found with the lid off | the chips on the top side of the board: the DSP's marking, relays, crystals, jacks, the unpopulated pads |
| D5 | gearspace, "Audio interfaces and their AD/DA chips listed", page 22 | — | [gearspace.com](https://gearspace.com/threads/audio-interfaces-and-their-ad-da-chips-listed.542009/page-22) | the CS4272 codec |
| D6 | seventrumpet.com, resetting the Feedback Destroyer Pro / DSP1124P | — | [seventrumpet.com](https://seventrumpet.com/resetting-behringer-feedback-destroyer-pro-dsp-1124p/) | a power-on reset reported for the FBQ family |
| D7 | Analog Devices, ADSP-2126x SHARC Processor Hardware Reference | revision 5.1, April 2013 | a copy at [docs.ampnuts.ru](https://docs.ampnuts.ru/analog.com.datasheet/adsp-21261/related_data/ADSP-21262_hwr_rev5.1.pdf); Analog Devices' own is linked from the [ADSP-21261 page](https://www.analog.com/en/products/adsp-21261.html) | the internal memory map, the vector table, the boot modes, the parallel port |

## Firmware builds read

None. No FBQ2496 firmware image or update file has been found. Images are never in this repo.

## Tools

None used: no firmware read, no unit examined.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) and its [DEQ2496 notes](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) | the DEQ2496's SysEx boot loader, firmware ciphers and upload; the FBQ1000's firmware with the same keys. Nothing on the FBQ2496 |
| P2 | [DIYAudio, "DEQ2496 firmware hacking"](https://www.diyaudio.com/community/threads/deq2496-firmware-hacking.348676/) | custom-firmware options for the DEQ2496, from the behringerctl author: uploading works, the boot loader is the recovery area, and the DSP code is the hard part |
| P3 | [AV NIRVANA, "Bug in the FBQ2496 MIDI loader"](https://www.avnirvana.com/threads/bug-in-the-fbq2496-midi-loader.3522/) | owners and the author of [REW](https://www.roomeqwizard.com/), which sends its filters to the unit by control change: the 601-step frequency scale, and filters measured landing on other frequencies than sent |
| P4 | [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc) | a Ghidra processor module for the ADSP-214xx SHARC with a loader for Analog Devices boot streams; the nearest disassembler found for this chip's instruction set |
| P5 | [REW: communicating with the DSP1124P and FBQ2496](https://www.roomeqwizard.com/help/help/html/bfdcomms.html) | REW's own help page on sending its filters to the FBQ2496 over MIDI, with the unit's MIDI set-up |

The siblings' update formats, hardware and MIDI are in this repo's [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md) and [REV2496](https://wiki.jamtronix.com/rev2496/index.md)
folders.
