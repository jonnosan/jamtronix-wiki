# Behringer DEQ1024: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ultragraph Digital DEQ1024 user manual (English) | © 2013, 12 pages | a copy on [archive.org](https://archive.org/details/manualzz-id-1177979) | the panel, the signal configurations, the rear panel, the specifications; that there is no MIDI |
| D2 | the same user manual (Finnish edition) | © 2013, 13 pages | a printed copy | cross-checking the panel and specifications |
| D3 | Behringer DEQ1024 product page (Legacy) | retrieved 2 Jan 2027 | [behringer.com](https://www.behringer.com/en/products/0821-AAG) | that the unit is discontinued and has no firmware download; the digital-I/O feature list |
| D4 | "Behringer Ultragraph Digital DEQ1024" | 18 Sep 2003 | [mixonline.com](https://www.mixonline.com/recording/behringer-ultragraph-digital-deq1024-373160) | launch coverage (the only dated mention found; the release year is not confirmed) |
| D5 | Microchip PIC18F6621 family datasheet | DS39609 | [microchip.com](https://ww1.microchip.com/downloads/en/DeviceDoc/39609b.pdf) | what the controller part is: flash, RAM, EEPROM, package, ICSP |
| D6 | Freescale / NXP DSP56364 product page | retrieved 2 Jan 2027 | [nxp.com](https://www.nxp.com/products/DSP56364) | the DSP family and what the part number means |
| D7 | Cirrus Logic CS8416 datasheet | current | [cirrus.com](https://www.cirrus.com/products/cs8416/) | what the digital receiver is: S/PDIF and AES3 in, up to 192 kHz |

## Firmware builds read

None. No DEQ1024 firmware image or update file has been found, and the controller's flash has not been read. Images
are never in this repo.

## Tools

None used: no firmware has been read. The tools to start with, when the controller's flash is read, are in the
[README](https://wiki.jamtronix.com/deq1024/index.md) (rows I11 to I13): a PIC18 disassembler, a Motorola DSP563xx disassembler for the DSP image, and
a PICkit-class ICSP programmer to get the flash off the chip.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| P1 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) | the SysEx boot loader, firmware ciphers and upload of the Behringer [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md) and its FBQ1000 relative — a different, SHARC-based platform. Nothing on the DEQ1024, which shares no design with it |
| P2 | [dsp56300/dsp56300](https://github.com/dsp56300/dsp56300) | a working emulator and core library for the Motorola DSP563xx family, the DEQ1024's DSP line; the nearest tool for the DSP image once it is extracted |

The Behringer siblings in this repo — the [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md), [FBQ2496](https://wiki.jamtronix.com/fbq2496/index.md) and [REV2496](https://wiki.jamtronix.com/rev2496/index.md)
— are a later, SHARC-based design and do not share the DEQ1024's DSP563xx-plus-PIC architecture. The older
Ultra-Curve / Feedback Destroyer line (DSP8024, DSP1124P) used a socketed EPROM, which the DEQ1024 does not.
