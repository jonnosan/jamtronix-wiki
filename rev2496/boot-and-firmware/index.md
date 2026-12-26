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

## Open questions

- Other power-on keys (a factory test, as on the DEQ2496).
- Whether the running application, not only the boot loader, accepts `34` blocks.
- What 1.1 and 1.2 changed.
- The boot loader's own update protocol (which commands it answers), and whether it can be rewritten at all.
