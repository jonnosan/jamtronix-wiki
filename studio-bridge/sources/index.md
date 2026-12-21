# Studio Bridge: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| W1 | TASCAM, *Studio Bridge Quick Start Guide / Owner's Manual* | D01441320A | tascam.com (Studio Bridge downloads) | MIDI chart and functions, USB, specifications, update procedure |
| W2 | TASCAM, *Model Series Multitrack Recorder DAW Control Mode Manual* | MA-3932A | [tascam.jp](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/studio_bridge_daw_control_om_e_va2.pdf) | DAW control mode and its MIDI chart |
| W3 | TASCAM, DAW control correspondence table | | [tascam.jp](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/e_studio_bridge_daw_control_correspondence_table.pdf) | which control works in which DAW |
| W4 | Linux kernel, `sound/usb/mixer_us16x08.c` / `.h` (TASCAM US-16x08 mixer driver, 2017) | mainline | [the kernel source on GitHub](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) | the family's control channel, independently |

## Firmware builds read

No firmware is in this repo.

| ID | Build | File | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|---|
| R1 | Studio Bridge V1.01 (update zip) | `studio_bridge_fw_v101.zip` | 1,482,464 | `a5edb7e576f9732690ce6d3f5dc2050815f5e253f5ba1fed5d5506f1399d9a81` | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/studio_bridge/studio_bridge_fw_v101.zip) |
| R2 | its image | `StudioBrg_0018.101` | 2,525,216 | `ee320b2bcd888625fbdf69f0443860a409569048476b4cc968a8577e40e25b18` | inside R1 |
| R3 | Model 24 V1.70 (compared) | `model_24_fw_v170.zip` | 1,538,106 | `f17e1182ae1006c61c33ad1290aa76f83a28b1e38d1de7f6c50a915e5f9a9b61` | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/model_24/model_24_fw_v170.zip) |

Host software read (never installed or run):

| ID | Software | Where from | Used for |
|---|---|---|---|
| R4 | TASCAM ModelMixer Settings Panel V2.20 (Mac) | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/model_12/tascam_model_mixer_settings_panel_v220_mac.zip) | the `usctl` library: the control channel and its commands |
| R5 | TASCAM Update Manager V1.00 (Mac) | [TASCAM](https://tascam.jp/wp-content/uploads/downloads/products/tascam/tascam_update_manager/tascam_update_manager_installer_v100_mac.zip) | the SysEx wrapping, date/time and update commands |

## Tools

| ID | Tool | Use |
|---|---|---|
| T1 | Ghidra, with a Blackfin processor module | disassembling the de-substituted image (the application, L1 code and the service modes) and decompiling the `usctl` functions in R4 and R5 |
| T2 | Blackfin binutils (`bfin-elf` objdump) | reading the case bodies the decompiler gave up on |
| T3 | Our own Python over Linux `USBDEVFS_CONTROL` | every "measured" control-channel row |
| T4 | Our own Python | entropy, block comparison with R3, undoing the byte substitution, walking the LDR block chain |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| Y1 | [Linux US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) (W4) | the same control channel for the US-16x08 |
| Y2 | [guysherman/tascam-util](https://github.com/guysherman/tascam-util) | the US-4x4: a **different** scheme (plain vendor requests), nothing transfers |
| Y3 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) | a prebuilt Ghidra Blackfin processor module (used for T1) |
