# MOTU 828mk3

A FireWire audio interface with MIDI IN and OUT, made in two versions: FireWire only, and "Hybrid" (FireWire or USB
2.0). This page collects what MOTU and others have published, and what we read in the Hybrid's v1.01 firmware.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828mk3 (FireWire) and 828mk3 Hybrid; compared with its mk3-family siblings in [the family firmware comparison](https://wiki.jamtronix.com/topics/compare-motu-mk3/index.md), and set against the other 828 generations in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) |
| I3 | Firmware studied | the FireWire model's **v1.06** firmware: the ARM application and the boot loader (dumped from a unit) disassembled; the DSP program disassembled; the FPGA design decoded in part. Also the Hybrid's **v1.01** update ("PC v1.01"), its ARM application decompiled [code] |
| I4 | Units examined | one FireWire 828mk3 (27–28 Dec 2026): written back with MOTU's v1.06 over the board's USB header, then its boot loader, debug port, FPGA MIDI thru and DSP load measured |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 828mk3 2008, 828mk3 Hybrid 2011 (documented: [cdn-data.motu.com](https://cdn-data.motu.com/marketing/motu_products/audio_interfaces/828mk3/828mk3%20NAMM%202008%20PR.pdf)) |
| I8 | Latest official firmware | 828mk3 Hybrid 1.01 (29 Nov 2012); FireWire 828mk3 1.06 (documented: [MOTU download](https://motu.com/en-us/download-center/download/149)) |
| I9 | Program storage | Microcontroller flash above a 16 KB boot loader (code); the FPGA configurations and the DSP program in the 2 MB serial flash ([B1](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#B1), [C3](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#C3), [C4](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#C4); code; reported: teardown) |
| I10 | Update path | MOTU's updater: the Hybrid over USB, the FireWire model over FireWire (documented: [U1](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#U1)); the updater flashes over USB-HID to the boot loader ([U2](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#U2), code); PAGE held at power-on forces the loader ([S3](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#S3), measured 28 Dec 2026) |
| I11 | Tools to start with | Ghidra ARM v4t for the AT91SAM7S256 (code, reported: teardown); a plain HID library drives the boot loader ([H2](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#H2), measured 27 Dec 2026); Linux [`snd-firewire-motu`](https://github.com/torvalds/linux/tree/master/sound/firewire/motu) and [alsa-project/snd-firewire-ctl-services](https://github.com/alsa-project/snd-firewire-ctl-services) for the running unit (reported); no emulator is known |
| I12 | Hazards | Boot-loader opcode 6 programs any page count, past its 8 KB buffer (code: [P2](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#P2)); opcodes 0xA and 0xC given a byte length hung the loader until a power-cycle ([P8](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#P8), measured 27 Dec 2026); a bad FPGA sum makes the application retry for ever with no USB ([L2](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#L2), code); serial-flash pages `0x001`–`0x21a` hold the boot loader's own FPGA image and must never be written ([SF2](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md#SF2)); the DSP can stop at a sample-rate change, meters frozen while the link still reads up, until it is loaded again or the unit is switched off and on (measured 28 Dec 2026: about 2 in 65 changes with MOTU's DSP program, with an FPGA image of our own in place) |
| I13 | How a custom build gets in | an application image written over the USB-HID boot loader (inferred); the maker's image was written that way (measured 27 Dec 2026: [H5](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#H5)); only byte sums and a CRC-16, no signature, and the loader is not in the update, so MOTU's image can be written back ([U4](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md#U4), code); application and FPGA images of our own were written through the loader and ran (measured 28 Dec 2026); the loader's sum covers `0x4000`–`0x3BFFB` only, so the last four bytes of the area are outside it (code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MIDI IN/OUT carried inside the FireWire audio stream; MOTU publishes no MIDI or control protocol | [midi-documented.md](https://wiki.jamtronix.com/motu-828mk3/midi-documented/index.md) |
| S2 | Undocumented MIDI | the processor cannot receive MIDI; the debug port on the internal USB header and the hidden debug menu, from the code and partly measured | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828mk3/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from a published teardown and the firmware; internal areas from the firmware; block diagrams; control-register addresses from the Linux driver | [hardware.md](https://wiki.jamtronix.com/motu-828mk3/hardware/index.md) |
| S4 | Boot and firmware update | MOTU's updater; the update file's sections and checksums; no signature seen in the file; the boot loader dumped from a unit and read | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828mk3/boot-and-firmware/index.md) |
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
