# MOTU 828es: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | KVR Audio news, MOTU 828es | 27 Sep 2017 | [kvraudio.com](https://www.kvraudio.com/news/38634) | release year; the AVB networking |
| D2 | MOTU 828es specifications | — | [motu.com](https://motu.com/products/proaudio/828es/specs.html) | the I/O shape, converters and networking MOTU claims |
| D3 | MOTU Pro Audio AVB Web API and OSC API | — | [MOTU AVB manuals](https://motu.com/en-us/download-center/) | the device's documented control surface |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

MOTU's own CDN download, carved and read off line; no vendor program was run. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | MOTU AVB 1.3.4+157 for 828ES and 8PreES, `.update` | 15,139,200 bytes | `4208fe8b3c710c68862cab69ccfc5ebfe18c7810ed063e642b6928cb3c8db7dd` | MOTU's CDN, [`…/AVB/firmware/io/180604/MOTU AVB 1.3.4+157 for 828ES and 8PreES.update`](https://cdn-data.motu.com/downloads/audio/AVB/firmware/io/180604/MOTU%20AVB%201.3.4%2B157%20for%20828ES%20and%208PreES.update) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | short Python (a signature sweep and `zlib`) and `strings` | mapping the container, carving the kernel and ext2 root filesystem, and reading chip and board identities |
| T2 | the embedded U-Boot environment (read from the image) | the flash partition map, the memory map and the boot and network-update paths |

A fuller read (the `MOTUAVBController` ELF in Ghidra as ordinary ARM-Linux userland, the MIDI path, the C674x DSP
blob, the Altera `.jbc`) is a next pass, not done here.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Linux DaVinci / OMAP-L1 machine support](https://github.com/torvalds/linux/tree/master/arch/arm/mach-davinci) | the SoC family and the mainline board/driver code this firmware is built on |
| A2 | [Drumfix/motu-avb-usb](https://github.com/Drumfix/motu-avb-usb) | a Linux USB audio driver for the MOTU AVB series: class-compliant mode (24 channels) and a vendor mode (64/32/24 by rate) chosen through the datastore's `host/mode` |
| A3 | [delbeke/motujs](https://github.com/delbeke/motujs) | a JavaScript library for the AVB datastore and OSC API, from MOTU's document |
| A4 | [alexanderson1993/Motu-Control](https://github.com/alexanderson1993/Motu-Control) | a JavaScript client of the HTTP/JSON API that long-polls the mixer and channel state |
| A5 | [ChristopherJohnston/motu_server](https://github.com/ChristopherJohnston/motu_server) | a server that emulates an AVB interface's datastore (ETags, the 15 s long poll, writes, range clamping), with notes on what a real 1248 does beyond the document |
| A6 | [coral/motu-avb-api](https://github.com/coral/motu-avb-api) | Rust wrappers for the HTTP interface: discovery, channel banks, trims |
| A7 | [Hecsall/motu_simple_control_panel](https://github.com/Hecsall/motu_simple_control_panel) ([Tauri version](https://github.com/Hecsall/motu-simple-control-panel-tauri)) | unofficial desktop control panels over the datastore API |
| A8 | [bitfocus/companion-module-motu-avb](https://github.com/bitfocus/companion-module-motu-avb) | a Bitfocus Companion module for MOTU AVB interfaces |
| A9 | [Silhm/motu-mcu-control](https://github.com/Silhm/motu-mcu-control) | drives the mixer from a Mackie Control surface, from MOTU's OSC document |
| A10 | [kepikoi/avb-bridge](https://github.com/kepikoi/avb-bridge) | a MIDI proxy app for MOTU AVB interfaces |
| A11 | [FW//RADAR: MOTU 828es](https://fwradar.com/p/motu-828es) | a firmware tracker's page: MOTU's latest release 1.4.8 (July 2026) and its notes |
| A12 | [Bonsembiante, "Reverse engineering a dead MOTU audio interface"](https://bonsembiante.hashnode.dev/reverse-engineering-a-dead-motu-audio-interface-to-detect-its-failure) | an UltraLite AVB, which shares this firmware: its serial console, U-Boot log, SPI flash dump and the flash layout found by binwalk |
| A13 | [VincentLoy/motu-828es-linux](https://github.com/VincentLoy/motu-828es-linux) | Linux (PipeWire, Rust) support for the 828es over USB with measured behaviours: clock reports invalid for ~1.5 s after a rate change (kernel `snd-usb-audio` needs the MOTU clock quirk, in 7.1 stable, absent from 6.12) |

We found no MOTU AVB protocol disassembly, 828es firmware teardown or service-mode report; the projects above work
through MOTU's documented HTTP datastore and OSC APIs, or the USB audio interface, and the write-up here is our own
read of the image.
