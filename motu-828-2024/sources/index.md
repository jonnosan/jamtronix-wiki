# MOTU 828 (2024, USB-C): sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Sound On Sound news, "MOTU redesign 828 interface" | Jan 2024 | [soundonsound.com](https://www.soundonsound.com/news/motu-redesign-828-interface) | release year; the USB-C redesign |
| D2 | KVR Audio, "MOTU ships redesigned 828" | NAMM 2024 | [kvraudio.com](https://www.kvraudio.com/news/motu-ships-redesigned-828-audio-interface-59768) | that it shipped; the I/O shape |
| D3 | MOTU 828 (2024) product / specifications page | — | [motu.com](https://motu.com/products/motuaudio/828x/specs.html) | the I/O shape, channel count and control app |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

MOTU's own CDN download, carved and read off line; no vendor program was run. Images are never in this repo.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | 828 (2024) firmware v1.1.8+2458f7dace00, dated 16 Oct 2024, `.update` | 5,787,584 bytes | `1098c4985e8d39847b804bf9ee5e8304acabb460282c754674488bfc1e7675d9` | MOTU's CDN, [`…/audio/gen5/firmware/RC/MOTU_828_Firmware_1.1.8+2458f7dace00.update`](https://cdn-data.motu.com/downloads/audio/gen5/firmware/RC/MOTU_828_Firmware_1.1.8%2B2458f7dace00.update) |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | short Python (a container parser and a section carver) and `strings` | reverse-engineering the `MOTU828` container, carving the ELF payload and its named sections, and reading the chip and board identities |
| T2 | `readelf` | the ELF headers, the section and program headers, the ARM attributes and the `.comment` toolchain string |
| T3 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra) (built-in ARM module) | planned for the next pass on the Cortex-A15 `.text`; not yet done |

A fuller read is a next pass, not done here: disassemble `.text` in Ghidra (ARMv7-A) to extract the SysEx property
command set and the factory/recovery entry conditions; the C66x `.dspimage` needs a community C6000 Ghidra module
([aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare)); the iCE40 bitstream could be reversed with
[YosysHQ/icestorm](https://github.com/YosysHQ/icestorm) (iCE40-Ultra support is partial); the converter part numbers
need a teardown or FCC internal photos.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [Linux arch/arm/mach-omap2 (TI DRA7xx / AM57xx)](https://github.com/torvalds/linux/tree/master/arch/arm/mach-omap2) | the SoC family's register map, clock and reset names that this bare-metal firmware also uses |
| A2 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) | a community Ghidra C6000 module, for reading the on-chip C66x DSP image in a later pass |
| A3 | [YosysHQ/icestorm](https://github.com/YosysHQ/icestorm) | iCE40 bitstream tools, for the Lattice iCE40 Ultra FPGA image (iCE40-Ultra support is partial) |
| A4 | [esazhin/motu-828-mixer](https://github.com/esazhin/motu-828-mixer) | a Linux web mixer for this unit; its [PROTOCOL-SPEC.md](https://github.com/esazhin/motu-828-mixer/blob/main/PROTOCOL-SPEC.md) gives the USB control protocol, read from CueMix 5's JavaScript (datastore API 9) and checked on firmware 1.1.8 |

We found no MOTU 828 USB-C firmware teardown, protocol disassembly or service-mode report; the write-up here is our
own read of the image.
