# Behringer DEQ2496: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Ultracurve Pro DEQ2496 user manual (English) | 2013 edition | Behringer's product page offers only some languages; a dealer's copy of the English one: [adorama.com](https://www.adorama.com/col/productManuals/BEDEQ2496.pdf) | the MIDI chart, the UTILITY pages, the menus |
| D2 | DEQ2496 MIDI SysEx Implementation | V1.4, January 2004 | no longer published by Behringer; a copy is in [Rsantct/deq2496](https://github.com/Rsantct/deq2496/blob/main/doc/DEQ2496_MIDI_Implementation_V1_4.pdf) | the frame, the commands, the module/offset parameter table |
| D3 | DEQ2496 quick start guide | 2024 | Behringer's product page | panel names |

## Firmware builds read

Neither file is on Behringer's site; both are the copies owners pass around (support supplies them on request).
Check your own copy against these. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 2.5 (V2 hardware) `.syx` | 423,776 bytes | `028fdf1fb87befe38eb57c0bf2c5bedb7ec7c16f5aaa06d032a54127507dda5a` | an owners' copy, published on an owner's web page |
| B2 | 2.5 application, decoded (flash from `0x04000`, all layers removed) | 356,352 bytes | `d3b0a67c022b6c67d78c4bd597d0c615317a257e8ee40401bf38f186e5157297` | decoded from B1 as in [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) |
| B3 | 1.4 (V1 hardware) `.syx` | 389,728 bytes | `d439cc63975e610e2275cfeff6fb84e8400853a6407baff7b576b47c71a9c949` | the same owner's page |
| B4 | 1.4 application, decoded (flash from `0x02000`) | 327,680 bytes | `c83b2a43371049f005e52ad86c8548832db3b1e5f16bb9ce9d0ff042daa59ab2` | decoded from B3 |
| B5 | V2 boot loader, `V2.2` | 16,384 bytes | `4e82a04424ad59b86a36652e6d4b6104554afd9120d479c9ce9be7fef1200747` | read from the flash of one V2 unit |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2 with the Blackfin processor module [sualk/ghidra-blackfin](https://github.com/sualk/ghidra-blackfin) | decompiling the 2.5 application (884 functions), loaded at the boot stream's own addresses |
| T2 | A short Python unpacker and boot-stream reader | the layers in [boot-and-firmware.md](https://wiki.jamtronix.com/deq2496/boot-and-firmware/index.md) |
| T4 | GNU binutils and GDB for Blackfin (`bfin-elf`) | disassembling the boot loader; running parts of 2.5 in GDB's simulator |
| T5 | A small SysEx monitor of our own, in a test build of 2.5 | reading memory, registers and the boot loader on the unit (28 and 29 Dec 2026) |
| T3 | A computer sending SysEx to the unit's DIN MIDI ports | the measurements; every write read back through the edit buffer and restored |

## Prior art

| ID | Project | What it has |
|---|---|---|
| P1 | [Malvineous/behringerctl](https://github.com/Malvineous/behringerctl) and its [DEQ2496 notes](https://github.com/Malvineous/behringerctl/blob/master/doc/behringer-deq2496.md) | the hardware list and board photo, the V2 flash layout, all the firmware ciphers and the checksum, the boot loader's identity and the power-on reset keys, and the list of commands that answer with an unknown purpose |
| P2 | [Rsantct/deq2496](https://github.com/Rsantct/deq2496) | reads the RTA and meters as screen dumps; carries Behringer's SysEx document (D2) |
| P3 | [apristel/deq2496-control](https://github.com/apristel/deq2496-control) | a desktop control app with a simulator: presets, screen, boot logos and firmware over MIDI |
