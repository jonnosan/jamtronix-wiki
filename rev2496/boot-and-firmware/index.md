# Behringer REV2496: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Versions | **1.1** and **1.2**; 1.2 is the last. No release notes for either have been found. The start screen shows the version | reported; documented (the start screen) |
| F2 | Distribution | never on Behringer's site in any archived capture checked (2004, 2009); Behringer support sent the 1.2 update as a SysEx file and a raw 512 KB flash image to owners who asked (2013) | reported ([audiofanzine](https://en.audiofanzine.com/behringer/forums/t.8273,v-verb-pro-rev-2496-firmware-update-how-to.html)) |
| F3 | Where it lives | the socketed 512 KB flash ([hardware.md](https://wiki.jamtronix.com/rev2496/hardware/index.md)); flash map in [hardware.md](https://wiki.jamtronix.com/rev2496/hardware/index.md#memory-map) | documented |
| F4 | Update file | 1,218 SysEx messages `F0 00 20 32 7F 16 34 … F7` (device `7F`, model `16`, command `34`), 304 bytes each. The first and last carry display text instead of flash data (block number `FF00`): "FIRMWARE UPDATE" and "CYCLE POWER !" | code; documented (the `FF00` text block) |
| F5 | Layers, outermost first | **7/8 coding** (seven bytes, then one byte holding their top bits); **XOR with the 12-byte key `TZ'03REV2496`**, whose text shows through the zero padding of the text messages as `REV2496TZ'03…`; then a **block number** (16 bits), a **checksum** and **256 data bytes**; then a **16-bit LFSR XOR per 4 KB**, seeded by the 4 KB block's number. These are the layers of the DEQ2496 update ([deq2496/boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md)) with this unit's own key | code |
| F6 | Checksum | the DEQ2496's homebrew checksum over the 256 data bytes **without its final XOR with `0xBF`**: all 1,218 messages pass. Behringer's document calls it a CRC-8 over the block number and the data; that form does not match. The DEQ2496 V1 update uses the same form as this one | code |
| F7 | What reaches flash | the application, XOR'd with **two keys held in the boot loader, 56 and 60 bytes long**. Over the first 56 bytes their combination equals the DEQ2496 V1's key, Behringer's text `- ORIGINAL BEHRINGER CODE - COPYRIGHT 2002 - BGER/TZ - ` and a NUL; after that it differs. With both removed, it starts with a length word (`0x4BA1C`), a check word, then an **ARM exception vector table** (`ea00001b`, then `eafffffe` five times): byte for byte the opening of the DEQ2496 V1 1.4 application | code |
| F8 | Fidelity | the 76 decoded 4 KB blocks (`0x02000`–`0x4DFFF`) are **identical to the same range of the flash read from a 1.2 unit** | code |

## Interesting strings

From the 1.2 flash image ([B2](https://wiki.jamtronix.com/rev2496/sources/index.md#B2)); curated, not every string. Boot-loader rows give flash offsets, as
the rest of this folder does; the application's text is only readable once decrypted ([F7](#F7)), so its rows give
controller addresses in SDRAM, where the decrypted application runs ([J3](#J3)), its data from `0xC0200000`.
Parameter names are 6-character display fields, padded with spaces; a back-quote stands for a narrow gap.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | flash 0x0618 | loader | REV2496 BOOTLOADER V1.1 | the boot loader's name and version |
| W2 | flash 0x0630, 0x087C | loader | WAITING..., PRESS OK/TAP | update mode waiting for data ([K2](#K2)); a prompt (inferred: after a flash-type warning) |
| W3 | flash 0x0850 | loader | UNSUPPORTED FLASH TYPE!, WRITE MAY NOT WORK!, FIRMWARE DATA NOT FOUND, PLEASE UPDATE! | the boot loader's warnings |
| W4 | flash 0x1AF8 | loader | TZ'03REV2496 | the update's XOR key ([F5](#F5)), kept as text |
| W5 | 0xC0200788 | version | REV2496 V 1.2 | the application's version, shown on the start screen |
| W6 | 0xC0011238 | updater | SEQUENCE ERROR, FIRMWARE UPDATE, FAILED, FLASH ERASE, FLASH WRITE | the running application's own update screens (inferred: it takes update blocks too) |
| W7 | 0xC0001EB4 | menu | ARE YOU SURE?, INIT ALL PRESETS, USER BANK!, INITIALIZING | the factory-preset reset ([K1](#K1)) |
| W8 | 0xC0001D78 | test mode | MIDI I/O, DSP ACCESS, DSP MEMORY, CLOCK 48/96k, CLOCK 44.1/88.2k, WORD CLOCK 96k, CHECK LEDS, CHECK ALL BUTTONS/KNOBS, ADJUST VR1, ALL HW TESTS PASSED | a factory hardware test; entry not found (inferred) |
| W9 | 0xC0002654 | test mode | NO. AUDIOTEST: DIGIT. ZERO (NOISE FLOOR), SINE@1kHz (LEVEL THD+N), INPUT@96kHz SR (ALL), DIGIN XLR, DIGIN OPT., DONE -> RESTART DEVICE | the factory audio test's six steps, started from W8's end (`PRESS OK TO START AUDIOTEST`); entry not found (inferred) |
| W10 | 0xC0011D34 | algorithms | V-VERB, CONCERT HALL, CATHEDRAL, THEATER, GOLD PLATE, AMBIENCE, GATED REVERB, REVERSE REV., DELAY, XOVER DELAY, CHORUS/FLAN., PHASER, TREMOLO, COMPRESSOR | the 14 algorithm names ([hardware BB4](https://wiki.jamtronix.com/rev2496/hardware/index.md#BB4)) |
| W11 | 0xC00143A4 | parameters | ERSIZE ERDIFF ERTYPE PREDLY … CHURCH CHAPEL CATHDR CASTLE | a reverb's parameters and its early-reflection types |
| W12 | 0xC000CC14 | menu | PROGR. CONTR. SYSEX PGM+SX PGM+CC CC+SX ALL ON | the MIDI receive filter choices (inferred) |

## Boot sequence

The controller starts from the boot loader at the bottom of flash, which decrypts the application into SDRAM, checks
it and restarts into it; the application then boots the DSP over its serial link [code]
([joelanders/reflecticon](https://github.com/joelanders/reflecticon) reports the same order from running the image).
The boot loader's own texts name it and its states:
"REV2496 BOOTLOADER V1.1", "WAITING...", "UNSUPPORTED FLASH TYPE!", "WRITE MAY NOT WORK!", "FIRMWARE DATA NOT FOUND",
"PLEASE UPDATE!", "STACK FAULT, SYSTEM HALTED!" [code: strings only].

The start screen shows the model and software version, then the unit loads the memory last used [documented].

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | STORE | asks, then puts back the factory presets: **every user memory is overwritten** | documented |
| K2 | SETUP | update mode: the display waits for data; send the update file, then switch off and on | reported (owners' accounts; the boot loader's "WAITING..." fits) |
| K3 | anything else | no test mode, version screen or settings reset is documented or reported | — |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Path | hold SETUP at power-on, send the `.syx` (owners report about ten minutes), then power-cycle; the start screen then shows the new version. Owners warn against cheap USB MIDI cables | reported |
| U2 | Per 4 KB | after the sixteenth 256-byte block the unit erases and writes the 4 KB, and answers `35` with the block number and a status (0 written, 1 a block missing, 2 erase failed, 3 write failed) | documented |
| U3 | What it writes | `0x02000`–`0x4DFFF` only (76 × 4 KB). **The boot loader (`0x00000`–`0x01FFF`) is never written**, nor are the presets, combinations or settings | code |
| U4 | Recovery | since the boot loader survives, a failed update can be sent again from update mode | inferred (from U3); no failed-update reports found |
| U5 | Custom firmware | feasible in principle: every layer and both keys are known and the checksums hold, so a changed application can be packed the same way | inferred |

## Ghidra quick start

For your own session on your own copy of the 1.2 flash image ([B2](https://wiki.jamtronix.com/rev2496/sources/index.md#B2)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/rev2496/ghidra-labels.csv) (6 regions of the flash, at the address the controller sees it), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Only the boot loader is plain code in the
flash; the application must be decrypted before it can be read, and has no labels file yet.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 524,288-byte 1.2 flash image ([B2](https://wiki.jamtronix.com/rev2496/sources/index.md#B2)), raw, no container: the boot loader is its first 8 KB, in clear. The application in it is XOR'd with two keys held in the boot loader ([F7](#F7)); with them removed it starts with a length word, a check word and an ARM vector table. The update `.syx` ([B1](https://wiki.jamtronix.com/rev2496/sources/index.md#B1)) holds the same application in three more layers ([F4](#F4)–[F6](#F6)) | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:v4t` (the TA7S04's ARM7TDMI), compiler spec `default`, raw binary loader | code |
| J3 | Memory blocks | the flash image at `0xD0000000` ([M8](https://wiki.jamtronix.com/rev2496/hardware/index.md#M8)); uninitialised blocks for the on-chip registers `0xD1010000` and SRAM `0xD1030000`, the configurable logic's registers `0x10001000` (panel, LCD, SPI, DSP link) and SDRAM `0xC0000000` ([M7](https://wiki.jamtronix.com/rev2496/hardware/index.md#M7)–[M10](https://wiki.jamtronix.com/rev2496/hardware/index.md#M10)). The decrypted application is a second program, loaded at `0xC0000000`, where it runs | code |
| J4 | Entry points | the boot loader's reset at `0xD0000000`, a branch into its start-up at `0xD0000078`, which sets the stacks per mode; the boot loader then decrypts the application into SDRAM, checks it and restarts into it | code |
| J5 | Where to start | the boot loader's texts ("REV2496 BOOTLOADER V1.1", "WAITING...", "FIRMWARE DATA NOT FOUND") lead to its update receiver and its decryption; the flash map in the labels file ([M1](https://wiki.jamtronix.com/rev2496/hardware/index.md#M1)–[M6](https://wiki.jamtronix.com/rev2496/hardware/index.md#M6)) | code |
| J6 | Traps | everything above `0xD0002000` reads as noise until decrypted: only the first 8 KB disassembles; the 56-byte prefix of the combined keys is the DEQ2496 V1's text key but the rest differs, so a DEQ2496 key alone does not decrypt it ([F7](#F7)); the presets, combinations and buffers above the application are data, not code | code |

## Open questions

- Other power-on keys (a factory test, as on the DEQ2496).
- Whether the running application, not only the boot loader, accepts `34` blocks.
- What 1.1 and 1.2 changed.
- The boot loader's own update protocol (which commands it answers), and whether it can be rewritten at all.
