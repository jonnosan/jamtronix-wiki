# MOTU 828mk3: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | *828mk3 User Guide* | — | [manualslib (a third-party copy)](https://www.manualslib.com/manual/454634/Motu-828mk3.html) | the connectors and MIDI IN and OUT; only some pages read |
| D3 | CDM on the 828mk3 Hybrid | 2011 | [cdm.link](https://cdm.link/28-ins-30-outs-loads-of-features-as-motus-828-meets-firewire-and-usb2/) | the Hybrid's connectors |
| D2 | MOTU firmware tech note and updater readme | — | [tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html) | how firmware is updated |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

MOTU's own download, unpacked and read off line; the updater was not run. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 828mk3 Hybrid "PC v1.01", `828mk3Hybrid.bin` | 998,296 bytes | `7242cf6230b11bfb0f81342268b002fe000dffd540949f9d952c19236cfc865d` | [MOTU's download page](https://motu.com/en-us/download-center/download/120) |
| B2 | FireWire 828mk3 v1.06, `828mk3.bin` (extracted from MOTU's v1.06 updater) | 693,612 bytes | `89b55a3409211180112454a0da4aa1ce1185be7d6ef93bd369bdc7a67456d4e8` | [MOTU's download page](https://motu.com/en-us/download-center/download/149) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | the Linux kernel source (read, not built) | the model IDs, the MIDI transport and the register offsets |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2 and short Python unpackers | splitting the update file and reading the ARM application |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Linux `snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) (Takashi Sakamoto) | the FireWire driver: audio, MIDI, clock; both 828mk3 versions in [`motu-protocol-v3.c`](https://github.com/torvalds/linux/blob/master/sound/firewire/motu/motu-protocol-v3.c) |
| A2 | [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) ([announcement](https://lists.linuxaudio.org/archives/linux-audio-dev/2021-October/038237.html)) | user-space mixer and DSP control: registers and the command-DSP protocol, with an 828mk3 model for each version |
| A3 | [alsa-project/libhinawa](https://github.com/alsa-project/libhinawa) | the FireWire transaction library A2 is built on |
| A4 | [takaswie/hinawa-utils](https://github.com/takaswie/hinawa-utils) | older Python control tools from the same author |
| A5 | [FFADO](https://en.wikipedia.org/wiki/FFADO) | an older user-space FireWire audio stack that supports MOTU units; one [report of its MIDI crashing](https://discourse.ardour.org/t/motu-828mkii-midi-issues/104556) on the earlier 828mkII |
| A6 | [Khron's Cave: MOTU 828 mk3 teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html) | the chips and the board's USB header |
| A7 | [altstrument](https://altstrument.org/) ([its data](https://github.com/philmillman/altstrument)) and the [awesome list](https://github.com/Lapin/awesome-music-gear-firmware) | list no custom firmware or tool for the 828mk3 |
| A8 | [Khron's Cave: MOTU UltraLite mk3 Hybrid, part one](https://khronscave.blogspot.com/2021/09/77-motu-ultralite-mk3-hybrid-part-one.html) | the sibling UltraLite mk3 Hybrid taken apart: the same AT91SAM7S256, an AT45DB161 flash, a TMS320C6722 DSP and a Spartan-3E XC3S500E FPGA |

We found no MOTU protocol document, firmware disassembly, update-file description, service manual or test-mode
report.
