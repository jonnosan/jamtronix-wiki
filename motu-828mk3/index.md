# MOTU 828mk3

A FireWire audio interface with MIDI IN and OUT, made in two versions: FireWire only, and "Hybrid" (FireWire or USB
2.0). This page collects what others have published; nothing here is our own read of its firmware.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828mk3 (FireWire) and 828mk3 Hybrid |
| I3 | Firmware studied | none read. The last release reported is v1.01 (29 Nov 2012), probably for the Hybrid only |
| I4 | Units examined | none for this write-up |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 828mk3 2008, 828mk3 Hybrid 2011 (documented: [cdn-data.motu.com](https://cdn-data.motu.com/marketing/motu_products/audio_interfaces/828mk3/828mk3%20NAMM%202008%20PR.pdf)) |
| I8 | Latest official firmware | 828mk3 Hybrid 1.01 (29 Nov 2012); FireWire 828mk3 not confirmed (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MIDI IN/OUT carried inside the FireWire audio stream; MOTU publishes no MIDI or control protocol | [midi-documented.md](https://wiki.jamtronix.com/motu-828mk3/midi-documented/index.md) |
| S2 | Undocumented MIDI | none of our own; the open-source Linux drivers are the reference for the FireWire protocol | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from a published teardown; the device's control-register addresses from the Linux driver | [hardware.md](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md) |
| S4 | Boot and firmware update | MOTU's updater over FireWire; the file format and any signing are unknown | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | nothing known | [file-formats.md](https://wiki.jamtronix.com/motu-828mk3/file-formats/index.md) |
| S6 | Menu map | not mapped: no manual was read for this write-up | [menu-map.md](https://wiki.jamtronix.com/motu-828mk3/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Mainline Linux drives both versions over FireWire ([`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu), protocol version 3): audio, MIDI and clock. Nothing drives the Hybrid's USB mode on Linux | reported (kernel source) |
| F2 | The mixer and DSP are controlled from user space by [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services), which holds the most complete description of its register and command-DSP protocol | reported |
| F3 | Chips: a Xilinx Spartan-3E FPGA, a TI C6722 floating-point DSP, an Atmel ARM7 microcontroller and a 2 MB serial flash that holds most of the firmware ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) | reported |
| F4 | A USB header on the board enumerates as a USB 1.1 device; its purpose (factory or service) is not known ([teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
