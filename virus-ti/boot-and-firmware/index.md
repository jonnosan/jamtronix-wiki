# Access Virus TI: boot and firmware

## Firmware images

The image read is the OS 5.1.7.00 USB update package for the TI, TI2 and Snow: a container of files, not a flash dump.
It carries the DSP programs, preset banks, display images and the updater's own files; the control MCU's code is not
in it.

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Update package | a file for Access's Control Center software, sent over USB | OS 5.1.7.00 read: 8,569,757 bytes, 52 members: 43 display splash images, three DSP firmwares (`vti`, `vti_2`, `vti_snow`) and six updater assets (HTML, PNG, CSS) | code |
| V2 | Control MCU OS | the 8051-family MCU's own flash | not in the package; not read | code (absent from the package); reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |

### Update package layers

| ID | Layer | Contents | Tag |
|---|---|---|---|
| T1 | outer | an IFF `FORM`, without IFF's pad bytes: a `TABL` chunk, then the 52 member chunks | code |
| T2 | each DSP firmware | itself a `FORM`, of sub-chunks named `F###`, `P###` and `S###` | code |
| T3 | records | the sub-chunks unpack into 35-byte records (block ID, a big-endian segment offset, 32 data bytes), each followed by two checksum bytes. The `F` records rebuild a DSP boot image of exactly 1 MiB, the `P` and `S` records preset banks | code; the checksum's sum not solved |
| T4 | the boot image | 15 runs of words at `0x70000`: a boot program of `0x47` words for P:`0x100`, then a host-port command stream with commands `0` P, `1` X, `2` Y, `3` Y in 12-bit halves, `4` jump, the same set as the classic Virus ([B3](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#B3)). Replaying it rebuilds the DSP's memory; the jump is to P:`0x0D0C` | code; the classic set reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| T5 | the three firmwares | the TI and TI2 DSP images are byte for byte the same; the Snow's is a separate DSP firmware, and whether it differs in engine code or only in tables was not worked out | code |

The whole container decodes and re-packs to the same bytes (code). The container format and loader are also
implemented in [Gearmulator](https://github.com/dsp56300/gearmulator) (reported).

## Interesting strings

From the `vti` DSP boot image of OS 5.1.7.00 ([T3](#T3)); addresses are byte offsets in that 1 MiB image. The
panel's texts are in this DSP image, so the menus very probably run on the DSP (inferred). Curated, not every
string; each text's first character in the image is a length or code byte, left out here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0002D | version | B5.1.7.00 | the OS version |
| W2 | 0x503C0 | build | 13:32:50 11.01.2013 Friday | the build stamp: 11 January 2013 |
| W3 | 0x508FC | credit | www.access-music.de; (C)ACCESS MUSIC (at 0xE788D, after another time stamp) | the maker |
| W4 | 0x5084F | status | Virus Control, Memory Protect enabled, Starting up Virus Control..., Clock problem at SPDIF Input, function not available yet, Configuring Virus TI, Syncing Patches | the status messages for the computer link and the panel |
| W5 | 0x5055F | updater | Install update?, Import complete, ...please wait, Writing OS Update | the update and import messages |
| W6 | 0x050F3 | diagnostic | DSP not booted! | the start-up check of the DSPs |
| W7 | 0x68EFC | menu | Hidden Pages, Knob Behavior, TESTPAGE, Menu Behavior | page titles in the same list as the setup pages; what Hidden Pages and TESTPAGE show was not traced |
| W8 | 0x68FAC | menu | Copy From RAM Bank, To ROM Bank, Type of SysEx dump, Transmit... | the bank copy and dump pages |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The DSP is loaded through its HDI08 host port (X:`FFFFC0`–`FFFFC7`) with the boot program and command stream of [T4](#T4), which fill its external SRAM; the control MCU feeds the stream; where the unit keeps the DSP images between updates was not examined | code (the stream); the MCU's part inferred |
| B2 | The control MCU sees the DSP through mailboxes at XDATA `0x0000` and `0x0100`, with an inbound parameter ring at XDATA `0x0D00`; the two exchange 3-byte triples, with framing keyed on `0xF4` | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| B3 | The DSP starts at P:`0x0D0C`, sets its address attribute registers and jumps to P:`0x51F8F`, in external memory, where the synthesis engine runs ([A1](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A1)) | code |
| B4 | On boot the DSP sends the markers `F40000` and `7F0000` to the host ([X5](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#X5)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |

### Power-on keys

None known: they would be handled by the control MCU, whose code is not in the package.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The update arrives as the USB package of [V1](#V1), through Access's Control Center software. How the unit checks it, what it writes and whether a failed update can be redone were not examined | code (the package); the rest open |

### Custom firmware

| ID | Item | Result | Tag |
|---|---|---|---|
| CF1 | DSP program | fully decoded and rebuildable: the container round-trips and the engine is disassembled. A custom image would still need the record checksum ([T3](#T3)) and the update's integrity check, neither solved; no image was built | code; the checks open |
| CF2 | The whole unit | would need the control MCU's flash, which the update package lacks and [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex) says can be obtained; a far larger job | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)); inferred |
| CF3 | Practical route | custom behaviour on the host side, running the stock firmware as [Gearmulator](https://github.com/dsp56300/gearmulator)'s OsTIrus does, rather than reflashing the unit | inferred |

## Ghidra quick start

For your own session on your own copy of the OS 5.1.7.00 package ([B1](https://wiki.jamtronix.com/virus-ti/sources/index.md#firmware-builds-read)); we publish
no image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/virus-ti/ghidra-labels.csv), a first-pass file for the TI and TI2 DSP program
naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | unpack the package's `vti` firmware through the layers [T1](#T1)–[T4](#T4) to the 1 MiB boot image, then follow its host-port command stream: each P, X or Y run goes to its own address (Y runs given as 12-bit halves are joined). The package's hash is in [sources.md](https://wiki.jamtronix.com/virus-ti/sources/index.md#firmware-builds-read) | code |
| J2 | Language | `DSP56300:LE:24:default` from the [Ghidra-Rare DSP56300 module](https://github.com/aleph-void/AV-Ghidra-SLEIGH-Motorola-DSP56300/blob/ghidra-rare/GHIDRA-RARE.md) (a community module); addresses in the labels file carry their space, `P::`, `X::` or `Y::` | code |
| J3 | Memory blocks | P internal `0x0`–`0x124B` (vectors, start-up, fast handlers); unified external SRAM `0x40000`–`0x6F8BC`, the same memory seen as P, X and Y, so load the engine's runs at their addresses in each space ([A1, A2](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A1)); the DSP's registers at X:`0xFFFF80` and up ([A4](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A4)) | code |
| J4 | Entry points | the boot stream's jump command starts the program at P:`0xD0C` ([B3](#B3)); the reset vector at P:`0x2` jumps to `0xD7F`. The start-up code at P:`0xD0C` sets up the peripherals, PLL, bus control and address attribute registers, then jumps to the engine at P:`0x51F8F` | code |
| J5 | Where to start | the engine entries P:`0x51F8F` and P:`0x55253`; the host-port handler P:`0x538D0`, which the vectors at P:`0x1A`/`0x1C` call; the host port's registers at X:`0xFFFFC0`–`0xFFFFC7` and the ESAI audio port at X:`0xFFFFB0` | code |
| J6 | Traps | the engine is only in external memory once the boot stream has run, so a load of the boot image alone shows almost nothing past P:`0x124B`; the biggest run is 133,309 words at X:`0x4F000`, engine code and data together; the Snow's DSP firmware is a separate image ([T5](#T5)) and these addresses are not checked against it | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The sum behind each record's two checksum bytes ([T3](#T3)), and the integrity check the update applies |
| Q2 | Whether a failed update can be redone, and what part of the unit's flash an update leaves untouched |
| Q3 | Where the unit keeps the DSP images and presets between updates, and how the MCU reads them out at boot |
