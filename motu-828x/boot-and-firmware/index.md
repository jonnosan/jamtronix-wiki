# MOTU 828x: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Where it lives | the application in the microcontroller's flash, above a 16 KB boot loader (not in the file); the FPGA's configuration and the DSP's program in the serial flash | code; inferred (loader) |
| B2 | Image read | the v1.03 update, `828x.bin`, 1,231,644 bytes ([sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md)) | code |
| B3 | Later releases | whether a build after v1.03 exists was not checked | — |

## Boot sequence

Not traced. The ARM loads the FPGA configuration and boots the DSP from the serial flash with a TI boot script, as
on the mk3; the detail was not followed for the 828x [inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Method | MOTU's firmware updater application, run on a computer | documented ([MOTU tech note](https://motu.com/techsupport/technotes/firmware), [readme](https://cdn-data.motu.com/downloads/audio/MOTU_Audio_Interface_Firmware_README.html)) |
| U2 | File format | the mk3's MOTU container: a header (magic, size, a byte sum of all that follows, a version word `0x001038FF` = v1.03, a build word), then **three** sections each with its own header — ARM application (for flash from `0x4000`), one FPGA bitstream, and the DSP program (compressed, unpacking to a TI AIS boot image). The mk3 Hybrid had four sections, with **two** FPGA bitstreams | code (the checksums) |
| U3 | Checks | every byte sum in the file verifies; no signature was seen. Whether the boot loader, which is not in the file, checks more is not known | code |

## Ghidra quick start

For your own session on your own copy of v1.03 ([B1](https://wiki.jamtronix.com/motu-828x/sources/index.md#firmware-builds-read)); the labels are for its ARM
application. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/motu-828x/ghidra-labels.csv) (3 addresses: the application's base, SRAM and
the peripheral base), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `828x.bin` v1.03, 1,231,644 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md#firmware-builds-read). Past the 24-byte file header comes the first section's `0x1c`-byte record header, so the ARM application is file offset `0x34`, `0x3C000` bytes: the 245,756-byte application and its 4-byte sum, loaded at `0x4000`. The other two sections (FPGA bitstream, DSP program) are not ARM code ([U2](#U2)) | code |
| J2 | Language | Ghidra's built-in `ARM:LE:32:v4t` (the AT91SAM7S256's ARM7TDMI), compiler spec `default`, raw binary loader; auto-analysis finds about 1,800 functions | code; reported (the part, from the mk3 teardown) |
| J3 | Memory blocks | flash: the application at `0x4000`–`0x3FFFF` (the boot loader below `0x4000` is not in the file); SRAM from `0x200000` (64 KB on this part); an uninitialised I/O block from `0xFFFA0000` to `0xFFFFFFFF` for the peripherals ([hardware.md](https://wiki.jamtronix.com/motu-828x/hardware/index.md#memory-map)) | code; reported (the part) |
| J4 | Entry points | the application's ARM exception vectors at `0x4000`, linked as on the 828mk3 | code; inferred (as on the mk3) |
| J5 | Where to start | the MIDI driver, which hands FPGA register numbers `0x74`–`0x77` to the SPI helper at `0x17378`–`0x173BC`; the debug menu and HID debug-port strings ("DEBUG MENU", "V1HD") lead to the panel and debug code | code |
| J6 | Traps | the FPGA's registers are not memory-mapped: the ARM reaches them over SPI, so look for register numbers passed to the SPI helper, not I/O addresses; the application is the same size as the 828mk3 Hybrid's but a different build, so mk3 addresses do not carry over; the DSP program is a separate, compressed image for another processor | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the boot loader checks anything beyond the file's byte sums |
| Q2 | A recovery or boot-loader mode, and how it is entered |
| Q3 | The exact serial-flash density, and the Spartan-6 register map |
