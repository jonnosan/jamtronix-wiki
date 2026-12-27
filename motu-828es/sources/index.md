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

We found no MOTU AVB protocol disassembly, 828es firmware teardown or service-mode report; the write-up here is our
own read of the image.
