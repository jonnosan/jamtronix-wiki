# SP-1200: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, SP-1200 service manual | part FI333 rev. B, 1987 | [Internet Archive](https://archive.org/details/emu-sp-1200-service-manual-1987_202010) | interface specification, MIDI implementation (21 May 1987), sample dump, diagnostics, theory of operation, chips |
| D2 | E-mu, SP-1200 owner's manual | part FI332 rev. E | [Internet Archive](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual) | modules, Special functions, disk operations, software copying, the cassette/MidiDisk importer |
| D3 | Rossum Electro-Music, SP-1200 documentation page | firmware 1.04 (2024) | [rossum-electro.com](https://www.rossum-electro.com/pages/documentation) | reissue firmware history, update steps, power-on keys; the 1.04 file read ([R1](#firmware-builds-read)) |
| D4 | Rossum Electro-Music, SP-1200 product page | 2026 | [rossum-electro.com](https://www.rossum-electro.com/products/sp-1200/) | reissue design, memory card, transfer disk, outputs, power |

Facts are paraphrased from these documents, not quoted. The service manual's scans have little text layer; its pages
were read from the images.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | Rossum Electro-Music SP-1200 reissue, main firmware 1.04; the image shows Main FW Rev 1.04 at `0x003C`; loaded at `0x0000` | 24,912 bytes | `49d877f6537568bafb0e250192ee239a28cb352bec5e42a99c6f2ca8206da337` | issued by Rossum as `sp1200fw.bin` inside `SP1200fw_1_04_240507.zip`, linked from its [documentation page](https://www.rossum-electro.com/pages/documentation); the same bytes are in [Lytrix/EMU-SP1200](https://github.com/Lytrix/EMU-SP1200) (`BIN files/sp1200fw.bin`), where this read began. The two copies have the same SHA-256 |

No firmware of E-mu's own units was read: their OS came on floppy, and no image of it was examined. The same repository
also holds an 8 KB E-mu ROM image marked IP362B; it is not the reissue's program and was not analysed. No emulator of the
SP-1200 is known, so nothing was checked by running the code.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Tesseract](https://github.com/tesseract-ocr/tesseract) | reading the service manual's scanned pages |
| T2 | [Ghidra](https://ghidra-sre.org/), Z80 | disassembly of R1 |
| T3 | [radare2](https://github.com/radareorg/radare2), Z80 | checking the I/O ports, the sound dump and the display code of R1 |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Wikipedia: E-mu SP-1200](https://en.wikipedia.org/wiki/E-mu_SP-1200) | history, production dates, the reissue, the filters and pitch shifting |
| A2 | [Gearnews, 4 Nov 2021](https://www.gearnews.com/rossum-sp-1200-authentic-reissue-of-the-iconic-sp-1200-sampling-drum-machine) | the reissue's announcement: memory, SD card, outputs, transfer disk |
| A3 | [Sound On Sound, Sep 2002: 30 years of E-mu](https://www.soundonsound.com/music-business/30-years-emu) | company history |
| A4 | [Sound On Sound, Oct 1987: E-mu SP1200](https://www.muzines.co.uk/articles/e-mu-sp1200/2517) | review when it was new |
| A5 | [HxC forum: SP1200 with an HxC floppy emulator](https://hxc2001.com/floppy/forum/viewtopic.php?f=14&t=714) | owners fitting floppy emulators |
| A6 | [mod_pr4x1s](https://sp1200.pr4x1s.fm/) ([altstrument](https://altstrument.org/firmware/rossum-electro-music-sp-1200/mod-pr4x1s)) | a mod of the Rossum reissue's firmware, built in the browser from Rossum's own 1.04 and run from memory only: a two-line display, count-in, pad output readout, undo |
| A7 | [altstrument: Rossum SP-1200](https://altstrument.org/devices/rossum-electro-music-sp-1200/) and the [awesome list: SP-1200](https://github.com/Lapin/awesome-music-gear-firmware#sp-1200) | both list mod_pr4x1s; none for E-mu's units |
| A8 | [altstrument: Behringer SP1200X](https://altstrument.org/devices/behringer-sp1200x/) | a clone of the SP-1200 announced with open firmware; a different machine |
| A9 | [R-Massive: E-mu SP1200 floppy extractor](https://zine.r-massive.com/emu-sp1200-floppy-extractor/) | pulls WAV samples out of HFE and raw IMG images of 3.5" DD disks |
| A10 | [R-Massive: Greaseweazle for E-mu SP1200](https://zine.r-massive.com/greaseweazle-for-emu-sp1200/) | reads SP-1200 floppies as flux with a Greaseweazle and writes HFE images |
| A11 | [numerisch/sp1200-bank-creator](https://github.com/numerisch/sp1200-bank-creator) | a macOS kit editor for Rossum `.sp12` banks and E-mu HFE v1 images |
| A12 | [Mudb0y/libmd12](https://github.com/Mudb0y/libmd12) | a C library of the SP-1200's and SP-12's audio path, built from the service manual schematics and E-mu's firmware |
| A13 | [Lytrix/EMU-SP1200](https://github.com/Lytrix/EMU-SP1200) | a schematic and parts list of the original, as a base for clones; also a copy of the reissue's 1.04 file and PAL/PROM dumps |
| A14 | [Lemus em-drums-12](https://github.com/lemus-dev/lemus/tree/main/machines/sp12) | an emulator plug-in (AGPL-3.0) of the sibling SP-12 Turbo that runs its operating system 2.6 on a Z-80 (MAME's core), with the board modelled from the service manual's schematics (reported) |
