# BOSS VF-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | BOSS (Roland Corporation) |
| I2 | Model(s) covered | the **VF-1** 24-bit multiple effects processor (half-rack, 1999), all its system versions: 1.00, 1.10, 1.12 and 1.13 [documented; reported] |
| I3 | Firmware studied | the **1.13** update (Standard MIDI Files `vf1-01` … `vf1-16`, of which 15 exist): decoded, disassembled and decompiled; the DSP's own programs not disassembled [code]. Addresses are SysEx addresses unless said to be CPU addresses |
| I4 | Units examined | none. Nothing here has been sent to a unit; every fact comes from BOSS and Roland documents, owners' reports, or our reading of the update files |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1999 (documented) |
| I8 | Latest official firmware | 1.13 (reported) |
| I9 | Program storage | 1 MiB of 16-bit flash, Fujitsu MBM29F800BA or a Sharp equivalent, a boot-sector part (code); at `0x000000`–`0x0FFFFF`, and again at `0x100000` for erase and program; the reset code and loader in block 0; block 15 unused by the program ([C3](https://wiki.jamtronix.com/vf-1/hardware/index.md#C3), [F7](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F7), [F12](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F12)); user patches probably in battery-backed SRAM ([Q5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#Q5), inferred) |
| I10 | Update path | Standard MIDI Files of SysEx, played to MIDI IN in Flash Update mode (documented); WRITE + PARAMETER ◄ at power-on opens it ([K2](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#K2), [procedure](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#procedure)); each file is 513 DT1 messages carrying one 64 KiB flash block ([F3](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F3), code). The loader in block 0 copies its flash driver to RAM, stages each 64 KiB, checks that its bytes and check value sum to zero, then erases that block and programs it in place ([L1–L8](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader), code) |
| I11 | Tools to start with | Ghidra with the H8 module from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare), language `h8_300h:BE:32:advanced` at base 0; our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#ghidra-quick-start) (code); the update files are nibbles with no packing or encryption ([F5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F5)); the ESP DSP programs are not disassembled; no emulator known |
| I12 | Hazards | An aborted update can leave the unit unable to start; the update erases each block and reprograms it in place, with no second copy, so an aborted or bad file leaves its block empty (code: [L4](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#L4); inferred: the outcome). Block 0, the loader, is file 16, sent last: a failure there can leave no Flash Update mode at all, once for good (reported: [owners' group thread 1148](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1148/); [what an abort leaves](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#the-update-loader)); a fast or uneven sender gives checksum errors ([R4](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#R4)). Power-on keys not in the manual reset the unit without a question or open a factory menu that erases flash ([K9, K11](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#boot-sequence), code); bulk data on the MIDI BULK LOAD page replaces user patches without asking ([menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md#H3)) |
| I13 | How a custom build gets in | Modified update files in Flash Update mode (inferred); the loader takes a piece only if its bytes and its check value sum to zero ([F10](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#F10), [L5](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#L5), code), so a changed piece needs a new check value; only the changed blocks need sending, as each file names its own block ([L3](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#L3), code; inferred: that a partial set works). Leave block 0 alone where possible: a bad file 16 can damage the loader, and one such failure needed a new main board ([R2](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md#R2), reported); Roland's 1.13 files undo a good one (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the MIDI Implementation v1.10 and the owner's manual: the whole Roland address map (utility, user patches, edit buffer, the two request triggers), every algorithm's block layout, the PC map, bulk dump and load. Where the documents disagree with themselves, said so | [midi-documented.md](https://wiki.jamtronix.com/vf-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | the whole received SysEx surface from the code: the documented map behind a BULK LOAD gate, plus a screen read (`RQ1` to `7F 00 00`) and a second model ID for it; no key press, no identity reply. Also the update's own SysEx (from the files), the power-on program dump, and owners' reports (the dump format changed in 1.12). Untested on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/vf-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications; chips from the program code (H8/300H-family CPU, Roland ESP DSP inferred, 1 MiB flash; no part numbers for CPU or DSP); CPU memory map; block diagrams | [hardware.md](https://wiki.jamtronix.com/vf-1/hardware/index.md) |
| S4 | Boot and firmware update | versions and what each changed; the update procedure and the two documented power-on key combinations (from Roland's readmes); eleven more in the code, among them a factory TEST MODE, a destructive Hard Check and a program dump; the update file format (from the files); the update loader and what an abort leaves (from the code); reported failures and their causes; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/vf-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the patch and utility records as they appear in dumps; where the unit stores them is not known | [file-formats.md](https://wiki.jamtronix.com/vf-1/file-formats/index.md) |
| S6 | Menu map | complete at the level of pages, from the owner's manual; nothing watched on a unit. No remote panel: the code can return the screen, but no message presses a button | [menu-map.md](https://wiki.jamtronix.com/vf-1/menu-map/index.md) |

## Main findings

1. **The system update is SysEx under the VF-1's own model ID.** Each update file is 513 Roland DT1 messages
   (`F0 41 00 00 23 12`), with a **four-byte** address (the documented map uses three). 512 of them carry 64 KiB as
   nibbles into one fixed window, `10 00 00 00` … `10 07 7E 00`; the last one, to `10 08 00 00`, carries the piece
   number and a 16-bit value that is **the two's complement of the 16-bit sum of the file's 64 KiB** [code]. The
   loader tests that sum, then erases the block and programs it in place, with no second copy [code].
2. **Two power-on key combinations** are documented, both in Roland's update readmes and not in the owner's manual:
   WRITE + PARAMETER ◄ opens `Flash Update`, and EFFECTS/ENTER shows the version for about five seconds
   [documented]. **The code has eleven more**: a factory `TEST MODE` (CATEGORY + PARAMETER ►), a `VF-1 Hard Check`
   with items that erase flash (EXIT + UTILITY), a factory reset with no question (PARAMETER ◄ + ►), a flash verify,
   a program dump over MIDI and faster forms of three of them [code; untested]. None can be started over MIDI [code].
3. **There is no update file 15.** Every set seen has files 01 to 14 and 16; Roland US's readme counts 15 files,
   owners updated successfully without one, and the last file's piece number wraps to `0` [documented; reported].
   File n is flash block n and file 16 is block 0, so block 15 (`0x0F0000`–`0x0FFFFF`) is not sent, and the program
   never refers to it: the gap is real [code].
4. **Everything is in one Roland address map**: user patches at `00 00 00` and `04 00 00` (101 slots each), utility
   at `08 00 00`, the edit buffer at `10 00 00`, a write-only live area at `20 00 00`, and two trigger addresses (sound
   change `60 00 00`, write to memory `70 00 00`). Values travel as 4-bit nibbles. Data requests and bulk writes
   to user patches work only on the MIDI BULK LOAD page [documented].
5. **From 1.12 a patch dump sends the common area twice** (585 bytes a patch instead of 410), so dumps from 1.00,
   1.10 and 1.12+ differ in size [reported ([owners' group thread 1107](https://synth-diy.org/yg-archives2/group/BOSSVF1/thread/1107/))].
6. **The documents have errors that matter to a programmer**: the Bank Select value for User B is printed as `03`
   (the Preset B value; `05` by the pattern) and the two NUMBER U/D tables use different patch numberings
   [documented; inferred].
7. **The update is not packed or encrypted**, and the control processor is an H8/300H-family CPU, in advanced mode,
   that loads two program banks into the effects DSP [code].
8. **No remote panel, but a screen read**: the SysEx surface is the documented map behind a flag set only on the MIDI
   BULK LOAD page, plus `RQ1` to `7F 00 00`, which returns the screen as a 136 × 32 bitmap on any page. No message
   presses a key, and there is no identity reply [code; untested].

## Sources

[sources.md](https://wiki.jamtronix.com/vf-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
