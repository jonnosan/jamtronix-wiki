# Behringer REV2496 V-Verb Pro

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer |
| I2 | Model(s) covered | the **REV2496 V-Verb Pro** (2003), a 1U two-engine reverb and effects unit. Behringer's own development name, on its schematics and on the I/O board, is "Ultraverb Pro" [documented; reported] |
| I3 | Firmware studied | the **1.2** update (a SysEx file) and the 512 KB flash image of a 1.2 unit: the container, then the boot loader, the controller's application and the DSP program disassembled (the effects' insides not yet analysed) [code]. Addresses in this folder are flash offsets unless said to be controller or DSP addresses |
| I4 | Units examined | none. Everything here comes from Behringer's documents and schematics, owners' reports, and the two files above |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2003 (documented: the user manual, version 1.0, November 2003, [D1](https://wiki.jamtronix.com/rev2496/sources/index.md#D1)) |
| I8 | Latest official firmware | 1.2 (reported) |
| I9 | Program storage | A socketed 512 KB flash, SST 39SF040, DIP-32 (documented); [hardware.md](https://wiki.jamtronix.com/rev2496/hardware/index.md#H3) (documented; reported); the boot loader decrypts the application into SDRAM and runs it there ([boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#boot-sequence)) [code] |
| I10 | Update path | A SysEx update file over MIDI, into an update mode with SETUP held at power-on (reported); Behringer sent the 1.2 file to owners who asked ([boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#F2)) (reported) |
| I11 | Tools to start with | The update file's layers and keys are decoded [code]; [boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#F5); an ARM disassembler for the controller's application ([F7](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#F7)) [code]; [joelanders/reflecticon](https://github.com/joelanders/reflecticon) emulates the whole unit from the 1.2 flash image (reported) |
| I12 | Hazards | SysEx `34` writes flash, meant only for updates (documented); [menu-map.md](https://wiki.jamtronix.com/rev2496/menu-map/index.md#H5); STORE held at power-on overwrites every user memory with the factory presets ([boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#K1)) (documented) |
| I13 | How a custom build gets in | A changed application packed like the update file and sent in update mode [inferred]; untried ([boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#U5)); the boot loader is never written, so the stock 1.2 file could be sent again ([U4](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md#U4)) [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from Behringer's user manual (2003) and its separate MIDI implementation (Rev A, 2004): channels, bank and program change, every NRPN, the SysEx command set, a remote panel and a screen dump | [midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet written up from the firmware. The documents already cover a remote panel and a screen read | [midi-undocumented.md](https://wiki.jamtronix.com/rev2496/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips, from Behringer's schematics and an owner's photos: ADSP-21161N SHARC, Triscend A7S (ARM7) controller, socketed 512 KB flash, CS4272 codec. Block diagrams, and the controller's and DSP's address maps from the 1.2 firmware | [hardware.md](https://wiki.jamtronix.com/rev2496/hardware/index.md) |
| S4 | Boot and firmware update | the update format decoded (it is the DEQ2496 V1's, with its own key); what it writes and what it never touches; the two known power-on keys | [boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | where presets, combinations and buffers live in flash; the preset records not decoded | [file-formats.md](https://wiki.jamtronix.com/rev2496/file-formats/index.md) |
| S6 | Menu map | pages and moves from the manual; **a script can press every key, turn every encoder and read the screen back**, by Behringer's document (untried; on 1.2 an owner found only COMPARE and BYPASS answer, [D1](https://wiki.jamtronix.com/rev2496/midi-documented/index.md#D1)) | [menu-map.md](https://wiki.jamtronix.com/rev2496/menu-map/index.md) |

## Main findings

1. **The front panel can be worked entirely over MIDI**: NRPNs 220–245 on the combination channel press each key and
   encoder and turn the five encoders, and SysEx command `76` returns the screen as a bitmap [documented]. Not tried on a
   unit; an owner reports that on 1.2 only the COMPARE and BYPASS NRPNs answered ([D1](https://wiki.jamtronix.com/rev2496/midi-documented/index.md#D1), reported).
2. **The firmware update is the DEQ2496 V1's format with the key `TZ'03REV2496`**: model byte `16`, 7/8 coding, the
   XOR key, a block number and checksum per 256 bytes, a 16-bit LFSR per 4 KB, and under all that the application still
   XOR'd with two keys from the boot loader (56 and 60 bytes). The checksum is the DEQ2496 V1's. Decoded, the 1.2
   update is byte-identical to the flash of a 1.2 unit where it writes [code].
3. **The update never writes the boot loader** (flash `0x00000`–`0x01FFF`, "REV2496 BOOTLOADER V1.1"), so a failed
   update can be sent again from it [code; inferred].
4. **The REV2496 and the DEQ2496 V1 share a controller and a firmware build, not a board**: both have a Triscend A7S
   (ARM7) and both applications open with the same ARM vector table, but the REV2496 has one ADSP-21161N where the
   DEQ2496 V1 has two ADSP-21065L [documented; reported; code].
5. **The whole unit has been emulated, real firmware and all**: [joelanders/reflecticon](https://github.com/joelanders/reflecticon)
   (`vverb/`) runs the 1.2 flash image on an ARM7 and a SHARC model, driven by program changes and NRPNs [reported].
6. **Two power-on keys are documented or reported**: STORE restores the factory presets, SETUP waits for an update [documented; reported].
7. **The effects run in the DSP at 88.2 or 96 kHz**: at 44.1 and 48 kHz it upsamples 2x on the way in and downsamples
   on the way out [documented (the user manual: the processor runs internally at 88.2/96 kHz); code; inferred (always)]. The 14 algorithms are 7 DSP routines [code].

## Sources

[sources.md](https://wiki.jamtronix.com/rev2496/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
