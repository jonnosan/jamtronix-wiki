# BOSS VF-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | BOSS (Roland Corporation) |
| I2 | Model(s) covered | the **VF-1** 24-bit multiple effects processor (half-rack, 1999), all its system versions: 1.00, 1.10, 1.12 and 1.13 [documented; reported] |
| I3 | Firmware studied | the **1.13** update (Standard MIDI Files `vf1-01` … `vf1-16`, of which 15 exist): decoded, disassembled and decompiled; the DSP's own programs not disassembled [code]. Addresses are SysEx addresses unless said to be CPU addresses |
| I4 | Units examined | none. Nothing here has been sent to a unit; every fact comes from BOSS and Roland documents, owners' reports, or our reading of the update files |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1999 (documented) |
| I8 | Latest official firmware | 1.13 (reported) |
| I9 | Program storage | 1 MiB of 16-bit flash, Fujitsu MBM29F800BA or a Sharp equivalent (code); at `0x000000`–`0x0FFFFF`, the loader in block 0 ([C3](https://wiki.jamtronix.com/vf-1/hardware/index.md#C3), [F7](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F7)); user patches probably in battery-backed SRAM ([Q5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#Q5), inferred) |
| I10 | Update path | Standard MIDI Files of SysEx, played to MIDI IN in Flash Update mode (documented); WRITE + PARAMETER ◄ at power-on opens it ([K2](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#K2), [procedure](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#procedure)); each file is 513 DT1 messages carrying one 64 KiB flash block ([F3](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F3), code) |
| I11 | Tools to start with | Ghidra with the H8 module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) (code); the update files are nibbles with no packing or encryption ([F5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F5)); the ESP DSP programs are not disassembled; no emulator known |
| I12 | Hazards | A failed update can leave the unit unable to start, once for good (reported: [owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/)); the loader is in flash block 0, which file 16 rewrites ([failures and recovery](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#failures-and-recovery), code); a fast or uneven sender gives checksum errors ([R4](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#R4)); bulk data on the MIDI BULK LOAD page replaces user patches without asking ([menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md#H3)) |
| I13 | How a custom build gets in | Modified update files in Flash Update mode (inferred); each 64 KiB piece carries a sum check ([F10](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F10), code), but whether the loader tests it is not known ([Q3](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#Q3)); a bad file 16 can damage the loader, and one such failure needed a new main board ([R2](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#R2), reported); Roland's 1.13 files undo a good one (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the MIDI Implementation v1.10 and the owner's manual: the whole Roland address map (utility, user patches, edit buffer, the two request triggers), every algorithm's block layout, the PC map, bulk dump and load. Where the documents disagree with themselves, said so | [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | **not yet written up from the firmware.** What is listed comes from the update files (the update is itself SysEx under the VF-1's model ID) and from owners' reports (the dump format changed in 1.12) | [midi-undocumented.md](https://wiki.jamtronix.com/vf-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications; chips from the program code (H8/300H-family CPU, Roland ESP DSP inferred, 1 MiB flash; no part numbers for CPU or DSP); CPU memory map; block diagrams | [hardware.md](https://wiki.jamtronix.com/vf-1/hardware/index.md) |
| S4 | Boot and firmware update | versions and what each changed; the update procedure and both power-on key combinations (from Roland's readmes); the update file format (from the files); reported failures and their causes | [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the patch and utility records as they appear in dumps; where the unit stores them is not known | [file-formats.md](https://wiki.jamtronix.com/vf-1/file-formats/index.md) |
| S6 | Menu map | complete at the level of pages, from the owner's manual; nothing watched on a unit. No button press or display read is documented | [menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md) |

## Main findings

1. **The system update is SysEx under the VF-1's own model ID.** Each update file is 513 Roland DT1 messages
   (`F0 41 00 00 23 12`), with a **four-byte** address (the documented map uses three). 512 of them carry 64 KiB as
   nibbles into one fixed window, `10 00 00 00` … `10 07 7E 00`; the last one, to `10 08 00 00`, carries the piece
   number and a 16-bit value that is **the two's complement of the 16-bit sum of the file's 64 KiB** [code]. Whether
   the loader checks it is not known [inferred].
2. **Two power-on key combinations** are documented, both in Roland's update readmes and not in the owner's manual:
   WRITE + PARAMETER ◄ opens `Flash Update`, and EFFECTS/ENTER shows the version for about five seconds
   [documented]. No document describes a test or diagnostic mode [documented (absence)].
3. **There is no update file 15.** Every set seen has files 01 to 14 and 16; Roland US's readme counts 15 files,
   owners updated successfully without one, and the last file's piece number wraps to `0` [documented; reported].
   File n is flash block n and file 16 is block 0, so block 15 (`0x0F0000`–`0x0FFFFF`) is not sent [code].
4. **Everything is in one Roland address map**: user patches at `00 00 00` and `04 00 00` (101 slots each), utility
   at `08 00 00`, the edit buffer at `10 00 00`, a write-only live area at `20 00 00`, and two trigger addresses (sound
   change `60 00 00`, write to memory `70 00 00`). Values travel as 4-bit nibbles. Data requests and bulk writes
   to user patches work only on the MIDI BULK LOAD page [documented].
5. **From 1.12 a patch dump sends the common area twice** (585 bytes a patch instead of 410), so dumps from 1.00,
   1.10 and 1.12+ differ in size [reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/))].
6. **The documents have errors that matter to a programmer**: the Bank Select value for User B is printed as `03`
   (the Preset B value; `05` by the pattern) and the two NUMBER U/D tables use different patch numberings
   [documented; inferred].
7. **The update is not packed or encrypted**, and the control processor is an H8/300H-family CPU that loads two program
   banks into the effects DSP [code].

## Sources

[sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
