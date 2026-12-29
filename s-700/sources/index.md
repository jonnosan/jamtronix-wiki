# Roland S-770, S-750 and S-760: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | S-770 owner's manual (with MIDI implementation 1.00) | 1990; implementation 19 Jan 1990 | [Roland](https://cdn.roland.com/assets/media/pdf/S-770_OM.pdf) | features, modes, MIDI, sample dump |
| D2 | S-750 owner's manual | 1991 | [Roland](https://cdn.roland.com/assets/media/pdf/S-750_OM.pdf) | contents, SCSI chapters |
| D3 | S-760 owner's manual | 1993 | [Roland](https://cdn.roland.com/assets/media/pdf/S-760_OM.pdf) | compatibility with S-770/750 and SP-700 data |
| D4 | S-760 MIDI Implementation | 1.00, 18 Nov 1993 | [Roland](https://cdn.roland.com/assets/media/pdf/S-760_MI.pdf) | model ID, address map, sample-load request, sample dump |
| D5 | S-770 / RAS-770 service notes | March 1990 | [Internet Archive](https://archive.org/details/roland_S-770_SERVICE_NOTES) | chips, circuit overview, the Hacker Menu test mode, PLL checks |
| D6 | Digital Sampler Compatibility Guide (Roland Corporation U.S., SN33-5/97) | May 1997 | [an archive copy](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf) | last OS versions, drives, memory, Hacker Mode for DAT |
| D7 | S-760 product page | current | [Roland](https://www.roland.com/us/products/s-760/) | memory, OP-760-1, Akai S1000 reading |
| D8 | System downloads: S-750/S-770 2.25, S-760 2.24, SDISK | undated | [Roland US](https://www.roland.com/us/support/by_product/all/general_apps_tools/fd5600e0-0f34-4b85-acec-f2d7e7aa2abd/), [Roland](https://www.roland.com/global/support/by_product/s-760/updates_drivers/71a5ebcf-820a-446c-ace9-91c98b5b11a1/) | latest OS |
| D9 | A History of Roland Samplers | undated | [Roland articles](https://articles.roland.com/a-history-of-roland-samplers/) | release years |
| D10 | Intel MCS-96 (80C196) manuals | various | [bitsavers](https://bitsavers.trailing-edge.com/components/intel/80196/) | the CPU's instruction set, registers and vectors |

Facts are paraphrased from these documents, not quoted. The manuals and service notes are scans; values were read
with OCR.

## Firmware builds read

S-760 only; the S-770 and S-750 2.25 images were not read.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | S-760 System 2.24 (`S-760 System Disk Ver. 2.24`), a raw 1.44 MB floppy image; its OS region is `0x4800`–`0x84FFF` (526,336 bytes) | 1,474,560 bytes | `3827ed4c46fd48abbec3095266164853033141d7bd15afe8dda0050d00e073cd` | Roland's own floppy image of the system (the download in D8) |
| R2 | S-760 boot monitor, `S-760 Monitor Ver. 1.01` (the image is labelled 1.0.1); a composite, of which the upper half of the monitor is usable ([boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#V11)) | 32,768 bytes (27C256) | `40768985415c89136538195b4f836f6474cf4ff0f59dc2e6ea8502073fef8c1e` | a third-party archive of EPROM dumps |
| R3 | S-760 boot monitor, `Monitor Ver. 1.11`, a clean read of the 27C256 | 32,768 bytes | `ef3b095445bbc1213e1b7ab38dc32a12dc2a0cb6aee3a7b845ff648c1941efc6` | a third-party archive of EPROM dumps |

## Tools

Ghidra 12.2 with its MCS-96 module (`MCS96:LE:16:default`), for splitting the OS into modules and for the
disassembly; our own decoder script, which decodes the OS region straight through as MCS-96 and counts undefined
opcodes, which agrees with Ghidra byte for byte on module 0. radare2 has no MCS-96 support.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | the `S770 MR25A` filesystem, decoded and checked on nine CD-ROMs ([format notes](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)); samples to WAV |
| A2 | [NutsoSix/sector9](https://github.com/NutsoSix/sector9) | sampler plugin reading S-7xx images and floppies |
| A3 | [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) | S-760 emulator (a MAME driver, a standalone app, a plugin), clean-room boot ROM, two replacement OSes, an MCS-96 C compiler |
| A4 | [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html) | an owner's site: OS versions, S-760 power-on keys and setup mode, the boot EPROM's position (IC15, AM27C256), boot times, test disk |
| A5 | [llamamusic.com: updates archive](https://llamamusic.com/s50s550/s50s550_updates_archive.html) | legacy OS disks, ZuluSCSI boot images, the S-7xx name reader |
| A6 | [llamamusic.com: DIY page](https://llamamusic.com/s50s550/DIY_page.html) | video and mouse repairs, memory types |
| A7 | [Music Technology, December 1991: Roland S750](https://www.muzines.co.uk/articles/roland-s750-sampler/912) | the S-750 against the S-770, system 2.03 |
| A8 | [Sound On Sound, February 1994: Roland S760](https://www.soundonsound.com/reviews/roland-s760) | the S-760, OP-760-1, Akai reading |
| A9 | [Chicken Systems Translator](https://www.chickensys.com/products2/translator/index.html) | commercial converter that reads and writes Roland S-7xx |
| A10 | [Vintage Synth Explorer: Roland S-770](https://www.vintagesynth.com/roland/s-770) | overview of the series |
| A11 | [llamamusic.com: SCSI projects](https://llamamusic.com/s50s550/SCSI_and_ZIP.html) | SCSI2SD and ZuluSCSI on the S-760, its SCSI ID, and the S-750 and S-770 not powering the SCSI bus |
| A12 | [llamamusic.com: S-760 Gotek guide](https://llamamusic.com/s50s550/S-760_USBFDE.html) | a USB floppy emulator in the S-760: models, jumpers, image naming, the 1.44 MB limit |
| A13 | [Jeff Bornhoeft, "Roland Vintage Samplers" (video)](https://youtu.be/nY9BQ5vPMDw) | the S-760's system disk and boot ROM taken apart, its 80C196 CPU, and a compiler for a new OS, demonstrated |
| A14 | [llamamusic.com: S-7xx Disk Image Reader release notes](https://llamamusic.com/s50s550/s-7xx_Reader_Release_Notes.html) | the reader's handling of S-7xx filesystem metadata |
