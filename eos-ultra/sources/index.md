# E-mu EOS Ultra series: sources

Most of what this folder says about the inside of EOS 4.70 comes from
[rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) (A1 below), hardware-confirmed there on an E4 Ultra and
not re-derived here; this folder collates and links it, checks the headline facts against the 4.70 image (R1, R2) and ties it
to the Classic EOS read in [e6400](https://wiki.jamtronix.com/e6400/index.md) and [emulator-iv](https://wiki.jamtronix.com/emulator-iv/index.md).

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, *EOS Technical Documents* | FI11039 Rev. A, 1999 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_technical_documents.pdf) | Ultra parts list and schematic SK10485, memory charts, Ultra boot diagnostics and bus loop, the software history to 4.10 |
| D2 | E-mu, *Emulator 4 Ultras comparison chart* | 1999, 2 pp. | [E-mu's download page, via the Wayback Machine](http://web.archive.org/web/19991127122959/http://www.emu.com:80/download/ultracomparison.pdf) | models, standard and optional features, option numbers |
| D3 | E-mu, *Remote Preset Editing via MIDI SysEx* | Draft #30, EOS 4.00, 17 Feb 1999 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_remote_sysex.pdf) | header, identity member codes |
| D4 | E-mu, *EOS 4.0 operation manual* | 422 pp. | [audiofanzine](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf) | CPU RAM; the models EOS runs on |
| D5 | E-mu, *EOS 4.7 Operation Manual Addendum* | FI12529 Rev. A | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_4.7_addendum.pdf) | EOS FAT, installing 4.7, RFX plug-ins |
| D6 | E-mu, *E-Loader Operation Manual* | Rev. A | [manualmachine.com](https://manualmachine.com/emu/eloader/17787080-operation-manual) (answers scripts with 403) | the OS over MIDI, Enter at power-on |
| D7 | E-mu's download server: `EOS410UL.EXE`, `eos402ul.zip`, `EOS_V461.EXE`, `FLASHPRP.EXE` | captures of 2001 and 2013 | Wayback Machine: [4.10](http://web.archive.org/web/20010622011006/http://www.emu.com:80/download/EOS410UL.EXE), [4.02](http://web.archive.org/web/20130206044251/http://www.emu.com/download/eos402ul.zip), [4.61](http://web.archive.org/web/20010723152804id_/http://www.emu.com:80/download/EOS_V461.EXE), [Flash Prep](http://web.archive.org/web/20010622011552id_/http://www.emu.com:80/download/FLASHPRP.EXE) | release names; the files were not downloaded for this page |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None of these files are in this repo. Check your own copy against the SHA-256.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | **EOS 4.70** (Ultra; the main subject) | E-mu's EOS 4.70 update image: the 1.44 MB OS floppy, header name `EOS v4.70` | 1,474,560 | `275bbaa9cd0d564f5cdcee0123b71dc7e71e5e6eea4424fc79925b57a28e114b` | E-mu's EOS 4.70 update image; no copy of E-mu's own download page for it was found |
| R2 | EOS 4.70, decompressed (from R1) | the raw OS image, loaded at `0x20000` | 1,965,696 (`0x1DFE80`) | `b2f40bd9a9c513abb92455938565f900c0343adfa9475d8b1fa4d36b049a0af3` | R1, unpacked as in [boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#J1) |

EOS 4.61 (Ultra), the Ultra Flash Prep and the Primary Loader 01f05 were compared with the Classic OS in the
[E6400 folder](https://wiki.jamtronix.com/e6400/sources/index.md#firmware-builds-read), with their sizes and SHA-256.

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | Our own Python script | the LZ77 unpacker for R1, written from the format in [boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md#M6); checked by the header checksum |
| T2 | Ghidra 12.2, language `68000:BE:32:Coldfire` (stock) | the reset code and strings of R2 |

## Prior art

The Classic EOS, read and tried on a unit, with Ultra images compared, is in this repo's [E6400 folder](https://wiki.jamtronix.com/e6400/index.md).

| ID | Project | What it covers |
|---|---|---|
| A1 | [rfidmusic/EOS-4.71-beta](https://github.com/rfidmusic/EOS-4.71-beta) | an unofficial EOS 4.71-beta2 for Ultras, built as a patch to the owner's 4.70 (E-mu's code is not distributed); its [TECHNICAL.md](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/docs/TECHNICAL.md), [eos_sysex.md](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/eos_sysex.md) and [disk_units.md](https://github.com/rfidmusic/EOS-4.71-beta/blob/main/notes/disk_units.md) are the source of this folder's memory map, editor and remote SysEx addresses, parameter table and disk-unit architecture; also the image format, the ASCII keyboard, 4.70's bugs, Ghidra scripts |
| A2 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor and front panel, worked out on an E4XT Ultra with 4.70 |
| A3 | [chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) | a macOS front-panel app; notes from an E5000 |
| A4 | [midimachines, "Talking SysEx with E-MU Ultra" (2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the remote panel's session and key messages, captured on an Ultra |
| A5 | [emu.tools](https://www.emu.tools/) (Ray Bellis) | a web E-Loader (OS over MIDI), a bank viewer, and [e-remote](https://www.emu.tools/#/e-remote), a browser front panel |
| A6 | [nkrypth/eosflash](https://github.com/nkrypth/eosflash) | unpacks E-mu's Classic and Ultra firmware writers and writes floppies |
| A7 | [Sound On Sound, August 1999: Emu E4XT Ultra](https://www.soundonsound.com/reviews/emu-e4xt-ultra) | review: EOS 4.01, effects, ports, price |
| A8 | [Sound On Sound, November 1999: Emu E5000 Ultra](https://www.soundonsound.com/reviews/emu-e5000-ultra) | review: what the E5000 lacks, options |
| A9 | [Sound On Sound, May 2002: Emu RFX32](https://www.soundonsound.com/reviews/emu-rfx32) | the RFX-32 card and the E4 Platinum; EOS 4.5 and 4.61 |
| A10 | [Vintage Synth Explorer: E-mu Emulator IV](https://www.vintagesynth.com/emu/emulator4) | the Ultra models |
| A11 | [soundprogramming.net: E-Mu E4 Platinum](https://soundprogramming.net/samplers/e-mu/e-mu-e4-platinum/) | the Platinum's year |
| A12 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | the Ultra range |
| A13 | [jake9050/emuCtrlr](https://github.com/jake9050/emuCtrlr) | a Ctrlr panel editor for EOS samplers, written on EOS 3.00b and reported to run on later versions up to 4.7 |
| A14 | [jenlun/iso_to_samplers](https://github.com/jenlun/iso_to_samplers) | turns Akai, E-mu and Roland sample CDs into E4B banks on E-mu SCSI disk images for an E6400 Ultra, or one FAT disk for EOS 4.7 and later |
| A15 | [altstrument: E6400](https://altstrument.org/devices/e-mu-e6400/) and the [awesome list: E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | both list Classic EOS items only; neither has an entry for the Ultra models |
