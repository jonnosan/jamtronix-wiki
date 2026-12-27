# MOTU 828mk3

A FireWire audio interface with MIDI IN and OUT, made in two versions: FireWire only, and "Hybrid" (FireWire or USB
2.0). This page collects what MOTU and others have published, and what we read in the Hybrid's v1.01 firmware.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828mk3 (FireWire) and 828mk3 Hybrid; compared with its mk3-family siblings in [the family firmware comparison](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md), and set against the other 828 generations in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) |
| I3 | Firmware studied | the Hybrid's **v1.01** update ("PC v1.01"): the ARM application disassembled and decompiled; the DSP program unpacked but not disassembled; both FPGA bitstreams decoded off line [code] |
| I4 | Units examined | none for this write-up |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 828mk3 2008, 828mk3 Hybrid 2011 (documented: [cdn-data.motu.com](https://cdn-data.motu.com/marketing/motu_products/audio_interfaces/828mk3/828mk3%20NAMM%202008%20PR.pdf)) |
| I8 | Latest official firmware | 828mk3 Hybrid 1.01 (29 Nov 2012); FireWire 828mk3 1.06 (documented: [MOTU download](https://motu.com/en-us/download-center/download/149)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MIDI IN/OUT carried inside the FireWire audio stream; MOTU publishes no MIDI or control protocol | [midi-documented.md](https://wiki.jamtronix.com/motu-828mk3/midi-documented/index.md) |
| S2 | Undocumented MIDI | the control processor only transmits MIDI; the FPGA holds each received byte in a register but no read address exposes it, so stock firmware cannot act on MIDI in. Custom-firmware feasibility assessed off line | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from a published teardown and the firmware; internal areas from the firmware; block diagrams; control-register addresses from the Linux driver | [hardware.md](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md) |
| S4 | Boot and firmware update | MOTU's updater; the update file's sections and checksums; no signature seen in the file; the boot loader not read | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | nothing known | [file-formats.md](https://wiki.jamtronix.com/motu-828mk3/file-formats/index.md) |
| S6 | Menu map | not mapped: no manual was read for this write-up | [menu-map.md](https://wiki.jamtronix.com/motu-828mk3/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Mainline Linux drives both versions over FireWire ([`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu), protocol version 3): audio, MIDI and clock. Nothing drives the Hybrid's USB mode on Linux | reported (kernel source) |
| F2 | The mixer and DSP are controlled from user space by [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services), which holds the most complete description of its register and command-DSP protocol | reported |
| F3 | Chips: a Xilinx Spartan-3E FPGA, a TI C6722 floating-point DSP, an Atmel ARM7 microcontroller and a 2 MB serial flash that holds most of the firmware ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) | reported |
| F4 | A USB header on the board enumerates as a USB 1.1 device ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)); it is the ARM's own USB port, a HID device `07FD:0003` | reported; code |
| F5 | The update file holds the ARM application, two FPGA bitstreams (FireWire and USB) and a compressed TI DSP boot image, each with a byte-sum check | code |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
