# Akai MPC60: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roger Linn and David Battino, *MPC60 Software Version 3.1 Operator's Manual* | revision of 22 Jan 2002, 241 pp. | [Roger Linn Design](https://cdn.prod.website-files.com/5ad24a891dee8925107423d0/5e6a62824b8ea67027e11b8f_mpc60_v310_manual.pdf) (also at [polynominal.com](https://www.polynominal.com/akai-mpc60/assets/files/akai-mpc60-manual.pdf)) | the MIDI charts, specifications, file contents, menus, auto-load, options |
| D2 | Roger Linn, *Version 3.10 Software Upgrade, Installation Instructions* | revision of 8 Jan 2004, 5 pp. | [Roger Linn Design](https://cdn.prod.website-files.com/5ad24a891dee8925107423d0/5e7295e2c00fb72aa5cf7fb0_MPC60_v310_installation_instructions.pdf) | the EPROM swap; the 3.00 chip labels |
| D3 | Roger Linn Design, *MPC60 Version 3.10 Software* (overview) | web page | [rogerlinndesign.com](https://www.rogerlinndesign.com/support/support-3-10-overview) | what 3.10 adds; that it replaces 2.12; price and chips |
| D4 | Roger Linn Design, *MPC 3.10 FAQs* | web page | [rogerlinndesign.com](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs) | version notes, SCSI and memory checks, utility boot disks, the CF kit |
| D5 | Roger Linn Design, *Legacy products* | web page | [rogerlinndesign.com](https://www.rogerlinndesign.com/support/support-legacy-products) | support status |
| D6 | Akai, *MPC60 service manual* (with the memory expansion board) | 65 pp. | listed at [ManualsLib](https://www.manualslib.com/manual/997884/Akai-Mpc-60.html); not read | — |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | OS 2.14, the four 64 KB program EPROMs interleaved (each pair even and odd bytes; low pair, then high pair) | 262,144 | `b283eaf6fd13892c15bd2d2081d9520c0a94d3333218ebaf431e9e593ce1a165` | the chips of MAME's `mpc60scsi` set, each matching MAME's SHA-1; the same image hash [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md) publishes |
| R2 | OS 2.12, the four program EPROMs interleaved as R1 | 262,144 | `8b417a93500e7bcb7a623cb56e7c74f92b7cb0eb5136547719c57ddb70c32114` | the chips of MAME's `mpc60` set (2.12); hashed, not read beyond identification |
| R3 | OS 1.12, the four program EPROMs interleaved as R1 | 262,144 | `3ccc414d5ef757be6012cb4401e70a0879019ab2b93c690a2ebc5c249dd70225` | the chips of MAME's `mpc60` set (1.12); hashed, not read beyond identification |

The 1.12 and 2.12 chips and the panel processor's two ROMs were checked against MAME's SHA-1 too, and not studied. The
other versions and chip sizes on these pages are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)
lists, with its hashes; the published hashes of other people's 3.10e and 3.15 images are in
[boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#firmware-images).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra, built-in `x86:LE:16:Real Mode` | reading 2.14 ([Ghidra quick start](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#ghidra-quick-start)) |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME mpc60 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) | the MPC60 with and without SCSI, sets 1.12, 2.12 and 2.14; chips, memory and I/O maps; marked not working |
| A2 | [MAME L4003 sound chip](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp) | the voice registers and outputs of the MPC60's sound chip |
| A3 | [gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools) | a toolkit for programs loaded from floppy (`.SYS`), with research notes on 2.14, 3.10e and 3.15 B5: boot, memory, files, timing, image hashes |
| A4 | [MPC60XL](https://mfbeatz.github.io/mpc60xl/) ([mfbeatz/mpc60xl](https://github.com/mfbeatz/mpc60xl)) | by 12solo: a free floppy-loaded OS mod for 3.15, and a Windows editor |
| A5 | [fatbit1/MPC60-LDK](https://github.com/fatbit1/MPC60-LDK) | an Arduino MIDI add-on that plays MPC60 sounds chromatically through the Note Variation slider |
| A6 | [Music Technology, April 1988: Akai MPC60](https://www.muzines.co.uk/articles/akai-mpc60/1079) | review of version 1.0 |
| A7 | [Sound On Sound, November 1991: Akai/Linn MPC60 II](https://www.muzines.co.uk/articles/akai-linn-mpc60-ii/7524) | review of the MPC60-II |
| A8 | [Sound On Sound: Akai MPC60 Revisited](https://www.soundonsound.com/music-business/akai-mpc60-revisited) | retrospective |
| A9 | [Wikipedia: Akai MPC](https://en.wikipedia.org/wiki/Akai_MPC) | history, date, designers |
| A10 | [Vintage Synth Explorer: Akai MPC60](https://vintagesynth.com/akai/mpc60) | specifications; the MPC60-II's year |
| A11 | [polynominal.com: Akai MPC-60](https://www.polynominal.com/akai-mpc60/) | overview, converters, the 3.15 OS |
| A12 | [mpc-forums.com](https://www.mpc-forums.com/) | owners' forum: 2.12, 2.14, 3.10 and 3.15 discussions (answers scripts with 403; not read in full) |
| A13 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads `.SET` files and floppy images, mainly samples and names (read only) |
| A14 | [antoniograzioli/VintageEmulatorStudio](https://github.com/antoniograzioli/VintageEmulatorStudio) | a plug-in (AU, VST3) built on MAME that includes the MPC60 among its machines |
