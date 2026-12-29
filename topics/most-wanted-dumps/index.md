# Most wanted firmware dumps

Devices in this repo whose program (the OS ROM, EPROM, flash, boot ROM or system disk) has no public dump anywhere we
could find, so nobody can study their firmware yet. Each one has a folder here, written from documents, reviews and,
for some, an opened unit; what a dump would add is in the last columns. The sphere is the wiki's own: synths, drum
machines, samplers, sequencers and effects released before 2010, rack units first, then desktop units.

This repo never hosts images. A dump's **size, SHA-256 and where it came from** already help: they tell others
which build exists and let a later copy be checked. How to read each kind of chip without harming the unit (a
socketed EPROM, flash read in place with a clip, a CPU's own ROM) is in the
[starting guide](https://wiki.jamtronix.com/topics/starting-a-firmware-project/index.md#get-the-image), and its [hazards](https://wiki.jamtronix.com/topics/starting-a-firmware-project/index.md#mind-the-hazards)
come first: keep the original chips, and never unlock a protected processor, which on many parts erases the only copy.

Each device was checked on 29 Dec 2026 against four sources:

| ID | Source | What was searched |
|---|---|---|
| K1 | **collection** | the file list of the [Vintage synth & midi firmware collection](https://archive.org/details/vintage-synth-firmware-collection) on the Internet Archive, 972 files, by maker and model name |
| K2 | **MAME** | the [MAME source](https://github.com/mamedev/mame/tree/master/src/mame) for a driver and its ROM entries; `NO_DUMP` there means MAME knows the chip but has no dump |
| K3 | **maker** | the maker's product, support or download page, where one still exists |
| K4 | **archive.org** | one search of the Internet Archive per device, by model name |

A ✗ means nothing was found there; it does not prove that no dump exists (inferred). Devices whose dump turned up
during the check are not listed. Tags in the cells follow the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance); where a cell
comes from a device folder, follow its link for the evidence.

## Wanted

| ID | Device | Kind, form, year | What's needed | Where it lives | What a dump would open | Checked |
|---|---|---|---|---|---|---|
| W1 | [E-mu Morpheus and UltraProteus](https://wiki.jamtronix.com/morpheus/index.md) | synth, rack; Morpheus 1993, UltraProteus 1994 (reported: [the folder](https://wiki.jamtronix.com/morpheus/index.md#I7)) | the program chips of either model, with the version the unit shows | not known: no source names the chips; a pair of EPROMs, as on E-mu's other modules of the time, is likely (inferred: [V2](https://wiki.jamtronix.com/morpheus/boot-and-firmware/index.md#V2)) | the OS versions and how a unit shows them, the diagnostics' keys on both models, and which SysEx commands the Morpheus takes ([open questions](https://wiki.jamtronix.com/morpheus/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver · maker ✗ (E-mu's site shows only a maintenance page) · archive.org ✗, 29 Dec 2026 |
| W2 | [Behringer FBQ2496](https://wiki.jamtronix.com/fbq2496/index.md) | fx, rack; 2005 (reported: [the folder](https://wiki.jamtronix.com/fbq2496/index.md#I7)) | the boot memory read off the board, or any update file | external boot memory that the ADSP-21261 DSP loads at reset, not on the top of the board and so presumably underneath; a small 8-pin SPI flash is the usual part (documented: the DSP's boot; inferred: the chip, [F2, F3](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#F2)) | whether it has a SysEx update path or boot loader like the [DEQ2496](https://wiki.jamtronix.com/deq2496/index.md)'s, its boot mode, and what MIDI OUT sends ([open questions](https://wiki.jamtronix.com/fbq2496/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver · maker ✗ (the product page offers quick start guides only) · archive.org ✗ (manuals only), 29 Dec 2026 |
| W3 | [Akai XE8](https://wiki.jamtronix.com/xe8/index.md) | drum machine, rack; 1988 (reported: [the folder](https://wiki.jamtronix.com/xe8/index.md#I7)) | the program chip, and a photo of the board | not known: no service manual or board photo was found; its likely sibling the XR10 has a 32 KB program in its CPU's space (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)) | whether it is the XR10's design, its power-on test keys, its version, and the frame of its SysEx dump ([open questions](https://wiki.jamtronix.com/xe8/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver (the XR10's has its program; its sample ROMs are `NO_DUMP`) · maker ✗ (no legacy download page) · archive.org ✗ (sample packs only), 29 Dec 2026 |
| W4 | [Akai SG01k, SG01v, SG01p](https://wiki.jamtronix.com/sg01/index.md) | synth, rack (half-rack); 1995 (reported: [the folder](https://wiki.jamtronix.com/sg01/index.md#I7)) | the program chip of any of the three, saying which model it came from | not known: no source names the program chip; no update path is documented, so a chip change is inferred ([I10](https://wiki.jamtronix.com/sg01/index.md#I10)) | whether the three models share one program, a test mode, the SysEx header and dump layout, and an Identity Request reply ([open questions](https://wiki.jamtronix.com/sg01/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver · maker ✗ (no legacy download page) · archive.org ✗, 29 Dec 2026 |
| W5 | [Kawai XD-5](https://wiki.jamtronix.com/xd-5/index.md) | drum machine, rack; 1990 (documented: [the folder](https://wiki.jamtronix.com/xd-5/index.md#I7)) | the program ROM, with its label; 1.2 is Kawai's part HP019B (documented: [V1](https://wiki.jamtronix.com/xd-5/boot-and-firmware/index.md#V1)) | a program ROM, chip not identified (inferred: [V1](https://wiki.jamtronix.com/xd-5/boot-and-firmware/index.md#V1)); the K4's, which a reviewer likens it to, is one 27C512 at U8 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp)) | whether the board is the K4's, what the power-on keys do, where it shows its version, and whether it takes the K4 family's single-parameter SysEx ([open questions](https://wiki.jamtronix.com/xd-5/boot-and-firmware/index.md#open-questions)) | collection ✗ (the K4, K4r and other Kawai sets are there, not the XD-5) · MAME no driver · maker ✗ (factory sound banks only) · archive.org ✗ (manuals only), 29 Dec 2026 |
| W6 | [Antares ATR-1a Auto-Tune (and ATR-1)](https://wiki.jamtronix.com/atr-1a/index.md) | fx (pitch correction), rack; ATR-1 1998, ATR-1a 2000 (reported: [the folder](https://wiki.jamtronix.com/atr-1a/index.md#I7)) | the program chip of either model, saying which and the version on its start-up screen | one socketed program chip; the ATR-1 to ATR-1a upgrade was a swap of it (reported: [H1](https://wiki.jamtronix.com/atr-1a/hardware/index.md#H1)) | the CPU and DSP, the firmware version (1.3 or 1.13), SysEx beyond the documented seven, and power-on keys ([open questions](https://wiki.jamtronix.com/atr-1a/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver · maker ✗ (no longer supported) · archive.org ✗, 29 Dec 2026 |

## Programs inside the CPU

These keep their program in a mask ROM, one-time PROM or flash inside the processor, which an owner can't simply
take out and read. A dump of these usually needs a read-out mode the part may not have, or special means; the
column on reading says what is known.

| ID | Device | Kind, form, year | Where it lives | Reading it out | What a dump would open | Checked |
|---|---|---|---|---|---|---|
| C1 | [Yamaha SU200](https://wiki.jamtronix.com/su200/index.md) | sampler, desktop; 1999–2000 (reported: [the folder](https://wiki.jamtronix.com/su200/index.md#I7)) | the on-chip flash of its Hitachi H8S/2357 F-ZTAT CPU; the board has no other program memory (measured 20 Dec 2026: the chips; inferred: that the code is there, [W1](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#W1)) | the CPU's serial boot mode erases the whole flash before it takes a new program, so it can't read the old one out (inferred: [U4](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U4)) | whether the firmware carries an updater, and which serial port carries MIDI ([open questions](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#open-questions)) | collection ✗ (the SU700 is there, not the SU200) · MAME no driver · maker ✗ (no update listed) · archive.org ✗ (manuals and a sample CD only), 29 Dec 2026 |
| C2 | [Behringer FX2000](https://wiki.jamtronix.com/fx2000/index.md) | fx, rack; year not found ([the folder](https://wiki.jamtronix.com/fx2000/index.md#I7)) | most likely the on-chip flash of its STM32F10x controller: the opened unit has no EPROM, socket or parallel flash (measured 24 Dec 2026: the board; inferred: where the program is); an 8-pin part, IC14, is unread ([F1](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#F1)) | over the controller's SWD pins or ST's factory boot loader, if the flash is not read-protected; taking the protection off erases the flash, the only copy (documented: ST's PM0075, [U3 to U5](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U3)) | whether the program is in the controller's flash, what X25 and IC14 are, and whether the relatives' identify command works ([open questions](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver · maker ✗ (the product page offers manuals and quick start guides only) · archive.org ✗ (manuals only), 29 Dec 2026 |
| C3 | [Ibanez HD1000](https://wiki.jamtronix.com/hd1000/index.md) | fx, rack; 1983 (documented: [the folder](https://wiki.jamtronix.com/hd1000/index.md#I7)) | a 2 KB mask ROM inside its NEC µPD7502 CPU; no separate ROM or EPROM on the board (measured 24 Dec 2026: the chips; inferred: where the program is, [F1](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F1)) | no read-out mode, test pin or external program bus in NEC's data sheet, no EPROM version of the part, and no reader for the family (reported: NEC's data book; inferred, [F3](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F3)) | whether the CPU does anything in the pitch shifter or only runs the panel, and the power-on keys ([open questions](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#open-questions)) | collection ✗ · MAME no driver (no µPD7500-family core) · maker ✗ (no downloads for it) · archive.org ✗, 29 Dec 2026 |
| C4 | [Roland TR-626](https://wiki.jamtronix.com/tr-626/index.md) | drum machine, desktop; 1987 (documented: [the folder](https://wiki.jamtronix.com/tr-626/index.md#I7)) | inside the CPU: an HD63701Y0 one-time PROM on early units, an HD6301Y0 mask ROM from serial 823200 (documented: [V3 to V5](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#V3)) | the mask ROM parts have no simple read-out; the one-time PROM parts are EPROM-type chips that an EPROM reader with an adapter may read (inferred) | the test mode and its keys, how a unit shows which program it has, and the SysEx of the later programs ([open questions](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#open-questions)) | collection ✗ (its sound ROM is there; a file named as TR-505 firmware too, not checked) · MAME no TR-626 driver (the TR-505's CPU is `NO_DUMP`) · maker ✗ (no update was issued as a file: the CPU is the part) · archive.org ✗ (manuals and service notes only), 29 Dec 2026 |

## How to send a dump

Open an [issue](https://github.com/jonnosan/jtx-undocumented-midi-details/issues/new) or a pull request on
[jonnosan/jtx-undocumented-midi-details](https://github.com/jonnosan/jtx-undocumented-midi-details) with:

| ID | Item | Detail |
|---|---|---|
| S1 | **The hashes** | each image's size in bytes and its SHA-256, one line per chip, with the chip's position on the board (`U8`, `IC21`) and the text on its label |
| S2 | **The source** | where the image came from: read from your own unit (say how), or where you found it; for a community dump, describe it generically, never by who shared it |
| S3 | **The version** | the version the unit shows, if it shows one, and which model of a family it came from |

The image itself is never hosted here, and isn't needed: the hashes let anyone check their own copy. Contributors
are credited by GitHub handle, or not at all, as they choose ([CONTRIBUTING](https://wiki.jamtronix.com/contributing/index.md#credit)).
