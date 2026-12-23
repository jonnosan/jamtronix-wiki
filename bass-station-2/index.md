# Bass Station II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation (Focusrite) |
| I2 | Model(s) covered | Bass Station II (also sold as AFX Station and Bass Station II Swifty Edition — same hardware, variant firmware) |
| I3 | Firmware studied | AFX-era build **4.14.19 (675)** read in full (the AFX feature set), with **4.14 (673)** and **4.15 (696)** compared, and a **pre-AFX build (reports v1.605)** as the baseline that shows what AFX added. Addresses are for build 675 unless noted |
| I4 | Units examined | **one**, running build **696 (v4.15)**, over USB on 17 Dec 2026: the identity and version replies, all 128 patches, the 8 overlay banks, the overlay commands, the undocumented `44`, `46`, `50`, `54` and `58`, and every CC and NRPN checked against the patch dump. Rows tried there are tagged *measured*; everything else is read from the firmware images |
| I5 | Findings as of | 22 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2013 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Novation_Digital_Music_Systems)) |
| I8 | Latest official firmware | 4.15 (build 696); date not found (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete (CC/NRPN, program change, patch & AFX SysEx, tuning) | [midi-documented.md](https://wiki.jamtronix.com/bass-station-2/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx message-class architecture, several undocumented commands, the Identity Reply, the AFX overlay body format, from the code; the identity, version and read-back replies, the bank-select and ten NRPNs not in the guide, tried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/bass-station-2/midi-undocumented/index.md) |
| S3 | Hardware and memory map | ARM Cortex-M3 / STM32F1-class, from the code (no schematic found) | [hardware.md](https://wiki.jamtronix.com/bass-station-2/hardware/index.md) |
| S4 | Boot and firmware update | SysEx-streamed update into a separate bootloader; reboot-to-loader command found | [boot-and-firmware.md](https://wiki.jamtronix.com/bass-station-2/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patch dump, AFX overlay slot/bank, tuning tables | [file-formats.md](https://wiki.jamtronix.com/bass-station-2/file-formats/index.md) |
| S6 | Menu map | complete for the running synth, from the code and the guide: all 25 keys' pages, recording, overlays, the power-on calibration; the bootloader's menu is only reported; no remote navigation, but every page can be set by message | [menu-map.md](https://wiki.jamtronix.com/bass-station-2/menu-map/index.md) |

## Main findings

- **Every BS2 SysEx message is `F0 00 20 29 00 <class> …`**, and the byte after the `00` protocol byte is a
  **message-class selector** the maker never documents: `0x33` is the whole documented command set, but the
  firmware also serves `0x70` (version query), **`0x71` (reboot into the firmware-update bootloader)**, `0x74`
  (**analogue calibration and key-velocity tables**, read and write) and `0x75` (**write the analogue calibration to flash**).
  **Do not send `0x74` or `0x75`: they are not tuning messages, and together they replace the factory calibration.** [code]
- **A single SysEx reboots the synth into its update bootloader**: `F0 00 20 29 00 71 00 33 F7` sets a
  battery-backed flag and triggers a CPU reset. A firmware file starts with the same command, with a version field added. [code]
- Under class `0x33`, alongside the documented patch/AFX commands there are **undocumented commands**: a write of the
  16-byte globals block, **which includes the pitch and mod wheel calibration**, and a partial read (`0x04`/`0x44`; **do not
  send `0x04`**), a panel-report mode (`0x45`), an LED and display lamp test (`0x46`), a SysEx bank-select (`0x50`, AFX), and
  in 4.15 an **eight-command overlay-editor block (`0x51`–`0x58`)** with read-back of the 16-byte overlay records and the
  MIDI channel. [code]
- The BS2 **answers a Universal Device Identity Inquiry** (`F0 7E … 06 01`) — undocumented — with manufacturer
  `00 20 29`, family `0x0033` and the build number. [code; measured 17 Dec 2026]
- **Ten NRPNs not in the guide change the patch**: 0:81, 83, 85, 88, 92, 94, 95, 102, 103 and 104. On a unit,
  sending every CC and NRPN and reading the patch back found 78 CCs and 41 NRPNs that change it. [measured 17 Dec 2026]
- **The overlay move and clear commands don't empty the slot they should**: after `4D` the source, and after `4C` the
  cleared slot, still read as used. [measured 17 Dec 2026]
- The **AFX overlay format** is byte-mapped here for the first time: each overlay is an 81-byte slot, 8 banks of
  25 in flash, and the 106-byte export/import frame is standard MIDI 7-bit packing of that slot. [code]
- The AFX overlay commands `0x49`–`0x4F` were **added in the v4.14 update** (absent in the pre-AFX build); the
  `0x51`–`0x58` editor commands were **added in v4.15** — both dated by comparing the images. [code]
- **No remote front panel**: nothing reads the 7-segment display or injects a key press over MIDI. Pitch and
  mod wheel calibration is in the separate bootloader's power-on menu; an **automatic analogue calibration is in the
  application**, started by holding both LFO waveform buttons at power-on ([menu-map.md](https://wiki.jamtronix.com/bass-station-2/menu-map/index.md), H6). [code / reported]

Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Sources

[sources.md](https://wiki.jamtronix.com/bass-station-2/sources/index.md).
