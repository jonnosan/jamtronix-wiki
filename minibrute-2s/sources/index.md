# Arturia MiniBrute 2S: sources

## Documents

| ID | Title | Version / date | Where from | Used for |
|---|---|---|---|---|
| D1 | MiniBrute 2S user manual | v1.0 | arturia.com product resources | the documented MIDI behaviour, sync, pad/sequencer features |
| D2 | MIDI Control Center manual | v1.0 | arturia.com | the editor and the settings it exposes |

Neither document contains a MIDI implementation chart or a SysEx specification.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| FW1 | `minibrute2_Firmware_Update_1_0_18_73.led` (MiniBrute 2 / 2S, 2018-02-21) | 287,184 bytes | `09b897e4dbabf1a5dba04b4320c6322c3d1147fbf3da54dc21615e8cd33d5d8b` | Arturia product download (see note) |
| FW2 | `minibrute2_Firmware_Update_1_0_12_37.led` (earlier build) | 287,184 bytes | `b4f7111039db3f79740c324f36844b5a3f1c7fdcd37e5227b472ed40bc43b90d` | Arturia product download |

The `.led` is a maker-issued update file, downloaded from Arturia's MiniBrute 2S / MiniBrute 2 resources pages
(`arturia.com` → the product's Resources/Downloads). The decoded flash image is never stored in this repo; the
hashes above are of the `.led` so you can check your own download. Decoding: ASCII hex to bytes, then the
80 records are unpacked (see [boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md)).

## Tools

- A standard disassembler for ARM Cortex-M (Thumb-2); the built-in ARM processor module of a current Ghidra
  handles the raw image at base `0x08004000` with no extension.
- A capstone-based Thumb disassembler was used to read the SysEx dispatch jump tables where the decompiler
  desynchronised.

## Prior art

| ID | Project / write-up | Covers |
|---|---|---|
| P1 | [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls) | A Linux editor with a MiniBrute 2S control map (the `0x06..0x66` page-`0x41` ids). The firmware confirms every id and adds five more; the project marks its MB2/2S support untested. The repository is archived |
| P2 | [HelgeSverre/minibrute-editor](https://github.com/HelgeSverre/minibrute-editor) | A web editor for the **original** MiniBrute / SE (device id `04`, a different, legacy frame) — useful background on the family, not the 2S frame |
| P3 | [Jakub Matraszek, "How I reverse engineered a synthesizer protocol"](https://bulldogjob.com/readme/how-i-reverse-engineered-synthesizer-protocol) | Capturing Arturia MicroBrute SysEx from USB traffic — method, and the legacy per-model frame; the bytes are a different model |
| P4 | [dagargo/microdude](https://github.com/dagargo/microdude) | A Linux editor for the MicroBrute's settings and sequences — the legacy per-model frame of a different model, not the 2S frame |

The modern Arturia "MCC v2" frame (`00 20 6B … 42 …`) documented here is read from the MiniBrute 2S firmware and
is consistent with what these editors use on other Arturia devices; the undocumented commands, the five extra
parameter slots, the LED, test and flash messages and the Identity frame are our own findings from the image.
