# Yamaha QY70: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | QY70 List Book | 1997 (MIDI charts dated 24 Apr 1997) | Yamaha's manual library | the XG (`4C`) and native sequencer (`5F`) SysEx, the `5F` address table, the 147-byte SEQ blocks, the checksum rule, the identity reply, the two MIDI implementation charts |
| D2 | QY70 Owner's Manual | 1997 | Yamaha's manual library | ports, TO HOST / HOST SELECT, utility and error messages, specifications |
| D3 | QY Data Filer owner's manual | 1997 | Yamaha's manual library | the Windows/Mac librarian: bulk save and send over TO HOST or MIDI, SMF conversion |
| D4 | Yamaha XG Format Specifications | ver. 1.26, 1996 | Yamaha (the version current when the QY70 shipped) | the XG parameter model on model ID `4C` |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | QY70 main-CPU mask-ROM image, **Ver 1.10** (29 May 1997) = `XT34410` / `341MV030`, 16 Mbit | 2,097,152 | `54a21d908c3fdcd7a650f7f7a92bd89082ecfcece57e3454eb236de05c844e2a` (CRC32 `c581164b`) | dumped by [Edward d-tech](https://www.dtech.lv); read off line only. **No image is distributed here or linked** |

The sub-CPU ROM (`XT650A0`, 8 Mbit) and the wave ROM (`XT346A00`, 32 Mbit) are **not** part of this image and were
not read. No firmware image, dump or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra with the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) H8 module (`h8_300h:BE:32:advanced`) | disassembling and decompiling the Ver 1.10 main-CPU ROM (H8/3002); the [quick start](https://wiki.jamtronix.com/qy70/boot-and-firmware/index.md#ghidra-quick-start) and [labels](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qy70/ghidra-labels.csv) |
| T2 | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) 0.289 | running the ROM and logging which ROM addresses it reads as data and what it sends to the sub CPU, with the missing ready signal and the key presses supplied by a script |

## Prior art

| ID | Project / write-up | Relevance |
|---|---|---|
| R1 | [MAME `ymqy70.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymqy70.cpp) (GPL-2.0+) | the QY70 machine driver; its port map (written from the service manual) is the best cross-check for the memory map and the power-on key check. Marked not working — the sub CPU, SWP00 and wave ROM are not emulated. The SWP00 is modelled separately ([swp00.cpp](https://github.com/mamedev/mame/blob/master/src/devices/sound/swp00.cpp)), and the MU50 driver is the closest emulated relative of the QY70's sound side |
| R2 | [Paul Drongowski, "Yamaha QY-70 anatomy"](http://sandsoftwaresound.net/yamaha-qy-70-anatomy/) (sandsoftwaresound.net, 2018) | the reported service-manual chip list (the two H8/3002 CPUs, the SWP00, the ROM/SRAM parts) — cited as reported |
| R3 | [`doffu0000/qy100-toolkit`](https://github.com/doffu0000/qy100-toolkit) | Python tools and reverse-engineering notes for the QY100 (the QY70's successor, one SWX00 chip); its decoded sequencer SysEx format is reported to differ from the QY70's mainly in the machine-ID nibble of the address — a head start for decoding the QY70's `5F` blocks |
| R4 | [`yamaha-qy70/qy70-tools`](https://github.com/yamaha-qy70/qy70-tools) (GPL-3.0-or-later) | a Python command-line utility that backs up, verifies, restores and imports QY70 songs over the TO HOST serial port on Linux |
| R5 | [ryanmgilmore/schwung-qy70-editor](https://github.com/ryanmgilmore/schwung-qy70-editor) | a QY70 editor for the Ableton Move; reports from a real unit that XG (`4C`) dump and parameter requests go unanswered, while `5F` bulk dumps answer when bracketed by bulk mode on and off |
| R6 | [SukkoPera/OpenKickstartSwitcher](https://github.com/SukkoPera/OpenKickstartSwitcher) | an Amiga ROM adapter whose notes cover the 27C160, the MX29F1615 and programmers for 42-pin parts |
| R7 | [MAME's SWP00 model](https://github.com/mamedev/mame/blob/master/src/devices/sound/swp00.cpp) | the tone generator and effects chip on its own; not yet connected in the QY70 driver |
| R8 | [MAME's H8/3002 core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/h8/h83002.cpp) | the main and sub CPU |
| R9 | [orange303-afk/QY70Controller](https://github.com/orange303-afk/QY70Controller) | a plug-in (VST3, AU) that sends XG multi-part and effect parameters to the QY70; early, send only |
| R10 | [richb93/qy700-dumpscreen](https://github.com/richb93/qy700-dumpscreen) | for the QY700, not the QY70: a hidden screen-dump mode, switched on at power-up, that sends the whole LCD as SysEx on request |
| R11 | [Edward d-tech](https://www.dtech.lv) | the public main-CPU image, with its label and its test mode version display; [dtech.lv, Yamaha chips](https://www.dtech.lv/techarticles_yamaha_chips.html) also names the sound chip |
