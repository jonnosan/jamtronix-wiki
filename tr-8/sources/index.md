# Roland TR-8: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-8 MIDI Implementation Chart | v1.11, 18 Nov 2014 | Roland's TR-8 support pages | the documented notes, CCs, program change, clock/transport, and the SysEx "not supported" claim |
| D2 | TR-8 Owner's Manual | 2014 | Roland's TR-8 support pages | ports, setup mode, the kit/pattern/sequencer behaviour, USB backup |
| D3 | TR-8 firmware update notes (v1.10–1.60) | 2014–2018 | Roland's TR-8 support pages | the features each firmware added (USB backup, local/controller mode, kit-by-PC, scatter CCs, the receive-Start/Stop option) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-8 system program **v1.61** (`TR8_UPD.BIN`, application built 26 Sep 2018) | 4,194,320 | `0245d365edea047306c86fd3aaafc5a660e6bdaf56c06e687508aaa647231401` | Roland's TR-8 "Updates & Drivers" download page (maker-issued; the file is behind a licence-agreement click). Read off line only |
| B2 | the main application module of B1, unpacked: flash offset `0x30000`, LZSS-decompressed ([J1](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#ghidra-quick-start)) | 1,247,712 | `3685edab8bbeaef8752df9ef08a73a9fd2a2e69ba8210016132f6d141f6b452e` | derived from B1 |
| B3 | the second processor's module of B1, unpacked: flash offset `0x280000`, LZSS-decompressed ([J1](https://wiki.jamtronix.com/tr-8/boot-and-firmware/index.md#ghidra-quick-start)) | 1,074,732 | `39fb3f0ced350f223e72047ec15d42eac5b92e2da7acbd35027473a826045871` | derived from B1 |

No firmware image, decoded image, dump or extracted sample is included in this repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | `objdump` (LLVM), forced ARM Thumb-2 triple | disassembling the v1.61 application at its run address |
| T2 | the container tool in [yo1frenchtoast/tr8-re](https://github.com/yo1frenchtoast/tr8-re) (R1 below) | unwrapping `TR8_UPD.BIN` (verify byte-sums, LZSS-decompress the modules) |
| T3 | Ghidra | full decompiles of the main application and the second processor's firmware; the handler details here come from them |

## Prior art

| ID | Project / write-up | Relevance |
|---|---|---|
| R1 | [`yo1frenchtoast/tr8-re`](https://github.com/yo1frenchtoast/tr8-re) (MIT) | the deepest public reverse-engineering of the TR-8 v1.61 firmware: the update container, bootloader, updater and recovery, the full application memory map, sequencer, controls, buttons, sound parameters and display, a Ghidra pipeline, a MIDI monitor, and a feature patcher. The source of most *reported* facts here; our SysEx read is independent of it but consistent with its notes |
| R2 | [`enorrmann/roland-plugout-reveng`](https://github.com/enorrmann/roland-plugout-reveng) (MIT) | full RE of the Roland ESC / "BMC" DSP (microcode ISA, assembler, bit-exact emulator, a C→microcode compiler) for the SYSTEM-1/8 — the same DSP family as the TR-8's second processor (`BSSESC2`) |
| R3 | [`andrdobr666/tr8-samples`](https://github.com/andrdobr666/tr8-samples) | plays user WAV files as TR-8 instrument tones; identified which tone of each instrument is a PCM sample and the code that plays it on both processors |
| R4 | [TR-8 teardown](https://synth-diy.org/pipermail/synth-diy/2015-June/149151.html) (synth-diy mailing list, June 2015) | the reported chip identities (two ESC2, `IS42S16160D` SDRAM, `MX25L3206E` SPI flash) — cited as reported |
| R5 | [CDM, "AIRA Secrets"](https://cdm.link/aira-secrets-get-midi-control-sequence-externally-download-free-ableton-m4l-patches/) + the community Max for Live devices | establish that the public AIRA "control" is ordinary **CC**, and that Roland shipped the AIRA line without MIDI documentation — context for why the SysEx surface is undocumented |
| R6 | [altstrument: TR-8](https://altstrument.org/devices/roland-tr-8/) and the [awesome list: TR-8](https://github.com/Lapin/awesome-music-gear-firmware#tr-8) | both list [tr8-re](https://github.com/yo1frenchtoast/tr8-re) and [tr8-samples](https://github.com/andrdobr666/tr8-samples) |
| R7 | [amplogik/tr8-bridge](https://github.com/amplogik/tr8-bridge) | a Linux ALSA daemon that keeps the TR-8's USB-MIDI ports drained; it reports that the sequencer stutters and stalls when USB is connected and the host reads nothing from it |
| R8 | [okayzed/tr8dump](https://github.com/okayzed/tr8dump) | a 2015 script that prints the kits and patterns in the USB backup files |
