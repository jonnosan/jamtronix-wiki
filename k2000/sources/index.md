# Kurzweil K2000R, K2500R and K2600R: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | K2600 Reference Guide | 1999 | [Kurzweil, K26REF.zip](https://kurzweil.com/wp-content/uploads/2019/10/K26REF.zip) | SysEx protocol, scanner diagnostics, outputs |
| D2 | K2000 Series Musician's Guide (K2vx edition), part 910204 | 1999 | [Kurzweil, K2KMAN.zip](https://kurzweil.com/wp-content/uploads/2019/10/K2KMAN.zip) | boot loader, diagnostics, SysEx |
| D3 | Kurzweil K2000 support page and FAQ | current | [kurzweil.com/k2000](https://kurzweil.com/k2000/) | OS 3.87, EPROM updates, Calvin and Janis, hard reset, file and disk support |
| D4 | Kurzweil K2500R support page and FAQ, downloads | current | [kurzweil.com/k2500r](https://kurzweil.com/k2500r/) | flash updates, boot loader, OS versions, SCSI, object RAM, the hidden Pong game and random DSP generator |
| D5 | Kurzweil K2600R support page, downloads | current | [kurzweil.com/k2600r](https://kurzweil.com/k2600r/) | specifications, OS 4.11, manuals |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | K2000 OS 2.0J, the two engine EPROMs (ENG HI and LO) interleaved into one big-endian image ([L1](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#L1)) | 1,048,576 bytes | `db0ebaf2699970dfb911031de9573898c49b38c718a2f1bd2b96eb93242481ce` | a MAME ROM set (four EPROMs, interleaved here) |
| R2 | K2000 setup v12ts, the two setup EPROMs (SU HI and LO) interleaved ([L2](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#L2)) | 262,144 bytes | `e75f9254a87dc0ac6f1046d851f50f1e8a97e9ce96c03f908df1bf05655a995f` | the same MAME ROM set |
| R3 | K2500 OS 5.01 (KDFX), `K25V501.KOS` | 1,441,884 bytes | `363cd1dd676e0e62797c434f917ba458176c6845462dd54e27f73bcbaff9c3c6` | Kurzweil's [K25V501.zip](https://kurzweil.com/wp-content/uploads/2019/10/K25V501.zip), from the [K2500R page](https://kurzweil.com/k2500r/) |
| R4 | K2600 OS 4.11, first file of the set, `K26V411A.KOS` | 1,048,656 bytes | `77f26bd9a3f0c6639f2d8a790eff2b38aaf3cc7df8aea470cb753ad7f84ba8b2` | Kurzweil's [K26V411.zip](https://kurzweil.com/wp-content/uploads/2019/10/K26V411.zip), from the [K2600R page](https://kurzweil.com/k2600r/) |
| R5 | K2600 OS 4.11, second file of the set, `K26V411B.KOS` | 917,576 bytes | `ed3a34569623117649362f5cb78e7519929b7a92e13282a221c840fae8552236` | the same zip |
| R6 | K2500 OS 3.02 (no KDFX), `K25V302.KOS` | 1,179,724 bytes | `9e2a897e05920177b65b60f69dd4927e45507990866fe949bd1ffe6a8e185956` | Kurzweil's [K25V302.zip](https://kurzweil.com/wp-content/uploads/2019/10/K25V302.zip), from the [K2500R page](https://kurzweil.com/k2500r/) |

The EPROM dumps match the CRC32 and SHA-1 values in [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp). The K2500 and K2600 OS files R3 to R6 were triaged, not disassembled in full: their `.KOS` container, boot stub and memory map ([Ghidra quick start](https://wiki.jamtronix.com/k2000/boot-and-firmware/index.md#ghidra-quick-start)).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | pdftotext | reading the guides |
| T2 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) 12.2, built-in 68000 | disassembling the K2000 OS 2.0J at base `0x100000`, big-endian; the K2500 and K2600 OS as 68020 code |
| T3 | `objdump` from [GNU binutils](https://www.gnu.org/software/binutils/), `m68k:68020` | the K2500 and K2600 boot code |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp) | K2000 skeleton driver by R. Belmont and Peter Sobot: chips, memory map, ROM labels |
| A2 | [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn) | K2000 emulator running the original OS; hardware notes and memory map |
| A3 | [psobot/k2000](https://github.com/psobot/k2000) | Python library for the whole K2 SysEx protocol, screen read included; its product ID `78` verified on a K2500 |
| A4 | [lentferj/k2kremote](https://github.com/lentferj/k2kremote) | terminal remote and LCD mirror for the K2000, and a BOOT.MAC editor |
| A5 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | sample converter with K2000 output and disk images |
| A6 | [KurzFiler](https://sourceforge.net/projects/kurzfiler/) | Java editor for KRZ, K25 and K26 files |
| A7 | [xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz) | WAV to KRZ writer; notes on the file layout |
| A8 | [c-g-dev/krz2wav](https://github.com/c-g-dev/krz2wav) | KRZ to WAV, CD image extraction |
| A9 | [dojoe/K2500-PRAM](https://github.com/dojoe/K2500-PRAM) | an open replacement for the K2500's PRAM board |
| A10 | [Chicken Systems Translator](https://www.chickensys.com/translator/) | sample format converter |
| A11 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | reads K2 CDs |
| A12 | [Sweetwater: Kurzweil OS and base ROM incompatibilities](https://www.sweetwater.com/insync/kurzweil-os-base-rom-incompatibilities/) | OS and objects pairing |
| A13 | [Wikipedia: Kurzweil K2000](https://en.wikipedia.org/wiki/Kurzweil_K2000) | models, memory |
| A14 | [Vintage Synth Explorer: K2000](https://www.vintagesynth.com/kurzweil/k2000), [K2500](https://www.vintagesynth.com/kurzweil/k2500), [K2600](https://www.vintagesynth.com/kurzweil/k2600) | dates, specifications |
| A15 | [Peter Sobot, "Patching the K2500"](https://petersobot.com/blog/patching-the-k2500/) | reading the K2500 OS in Ghidra, its update loader and checksum, and flashing a changed OS |
| A16 | [psobot's KOS packer](https://gist.github.com/psobot/bf50c2090bb0fbe5380aefaafea17eed) | unpacks and repacks `.KOS` OS files (K2500 and K2600, not the K2661); the source of the [`.KOS` layout](https://wiki.jamtronix.com/k2000/file-formats/index.md#os-file-kos) here |
| A17 | [leonardolopezchavira/kurzfiler-arm-macos](https://github.com/leonardolopezchavira/kurzfiler-arm-macos) | a native macOS rewrite of [KurzFiler](https://sourceforge.net/projects/kurzfiler/): KRZ, K25 and K26 files, with program, keymap and sample editors |
| A18 | [MAME's TMP68301 core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/m68000/tmp68301.cpp) | the K2000's CPU with its on-chip peripherals, as the krz2000 driver uses it |
| A19 | [VinSamLib](https://github.com/lentferj/VinSamLib) | same repo; reads and writes KRZ banks, a second independent KRZ parser besides krz2wav/wav2krz |
