# Korg opsix

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg (2020) |
| I2 | Model(s) covered | the original opsix (37 keys). The opsix SE, mk II and module run a separate OS file from the same code base, so much of this probably applies to them too [inferred] |
| I3 | Firmware studied | **OS 3.1.2**, Korg's own update file. Its synth program (`Operator6`, AArch64) was read in Ghidra, and the three panel microcontroller images it carries were decompiled. Addresses in this folder are for that build: `Operator6` addresses as Ghidra shows them, MCU addresses at runtime (flash at `0x08000000`) |
| I4 | Units examined | **one, for its identity only** (17 Dec 2026, USB-MIDI): it answers the Identity Request, its version bytes read as **OS 1.0.2** (inferred; not the OS studied here), and MIDI-CI Discovery got no reply. Everything else is from Korg's files and documents, read off line, and **has not been tried on a unit**, the network API included |
| I5 | Findings as of | 22 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2020 (reported: [de.ra.co](https://de.ra.co/news/73933)) |
| I8 | Latest official firmware | OS 3.1.2 (documented: [systemupdater.korg.app](https://systemupdater.korg.app/ProductVersionInfo.xml)) |
| I9 | Program storage | eMMC on a Raspberry Pi Compute Module 3: Linux and one synth program (documented, code); three Cortex-M panel MCUs in their own flash, reflashed by the OS ([B1](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#B1), [F3, F4](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#F3), [U3, U4](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#U3)) |
| I10 | Update path | Update zip over the USB network link, sent by Korg System Updater (documented, code); an overlay with an md5 per file and no signature ([F1 to F3](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#F1), [U1, U2](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra on `Operator6` (AArch64) and on the three MCU images (Cortex-M) (code); the 216 `.proto` files rebuild from the program; no device emulator is listed; [thesamet/rpcz](https://github.com/thesamet/rpcz) and [zeromq/libzmq](https://github.com/zeromq/libzmq) underlie the network API ([T1, T2](https://wiki.jamtronix.com/opsix/sources/index.md#tools)) |
| I12 | Hazards | The unauthenticated USB network API writes files, updates and calibration (code); untried ([N5](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md#N5)); REC + DUP. + STEP 1 opens a calibration page that stores new calibration (code, inferred, [K2](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#K2)); SHIFT + WRITE factory reset asks first (documented, [K6](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#K6)) |
| I13 | How a custom build gets in | Probably a changed update zip, since updates carry md5s and no signature (inferred); untried; USB Boot Mode gives the CM3's own USB boot for recovery (documented, code, [U2, U3](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#U2), [K1](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md#K1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual chart and Korg's two Property Exchange files; the identity reply checked on a unit | [midi-documented.md](https://wiki.jamtronix.com/opsix/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx handlers read from the code (one undocumented factory-test message); **an undocumented network API over the USB port**, its whole schema rebuilt from the program | [midi-undocumented.md](https://wiki.jamtronix.com/opsix/midi-undocumented/index.md) |
| S3 | Hardware and memory map | platform (Raspberry Pi Compute Module 3, Linux), eMMC partitions, the USB gadget, the three STM32F0 panel MCUs; no schematic | [hardware.md](https://wiki.jamtronix.com/opsix/hardware/index.md) |
| S4 | Boot and firmware update | update file format, the start-up modes and the **power-on key combinations** (by button), USB Boot Mode, the sound-file container | [boot-and-firmware.md](https://wiki.jamtronix.com/opsix/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the sound-file containers | [file-formats.md](https://wiki.jamtronix.com/opsix/file-formats/index.md) |
| S6 | Menu map | complete for the pages, dialogs and factory reset, with the hidden pages and the buttons for the service modes; from the manual and the code; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/opsix/menu-map/index.md) |

## Main findings

1. **The opsix is a Linux computer**: a Raspberry Pi Compute Module 3 running Linux 4.14, with the whole synth in
   one program, `Operator6` [documented: the updater manuals; code].
2. **Its USB port is a network link as well as USB-MIDI** (CDC NCM by default, RNDIS selectable), and Korg's own
   updater and librarian control the synth over it, not over MIDI [documented; code].
3. **An undocumented API on TCP 50000**: Protocol Buffers RPC over ZeroMQ (the [rpcz](https://github.com/thesamet/rpcz) library), bound on every
   interface, with an event publisher on TCP 50001 and Bonjour type `_korg-synth._tcp` [code].
4. **The schema is compiled into the program and can be rebuilt exactly**: 216 `.proto` files, nine services.
   Among them: **get and set any parameter by object path** (not just the 22 with CCs), note on/off and raw MIDI,
   file read/write, sound-library browse/import/export, undo, randomise [code: the files rebuild with every
   import and field resolving].
5. **No authentication is visible**: no request carries a session or client token; `ClientService.Add` only
   counts clients [code].
6. **Documented SysEx** is MIDI-CI (Discovery, Property Exchange), the universal messages and reception of a **DX7
   32-voice bank dump**; the code has one more handler, a **factory-test SysEx** live only while a test page is up
   [documented; code].
7. **Power-on key combinations** are decided by panel microcontroller 0: REC + DUP. with SEQUENCER/FAVORITES gives USB Boot
   Mode, with STEP 1, 2 or 3 a service test; PAGE < with OP SELECT + gives an OLED test; SHIFT + WRITE is the documented
   factory reset [code; documented (factory reset)].
8. **Hidden pages**: four UTILITY pages (Diagnostics, Test Signal, Stats, Build Info), a Life page and a Snake game; see
   [menu-map.md](https://wiki.jamtronix.com/opsix/menu-map/index.md) for the buttons [code].
9. **Sound files decode with the same schema**: the factory file is a container holding 500 programs as full
   parameter trees [code: decoded].
10. **Updates carry md5s and no signature** [code].

## Sources

[sources.md](https://wiki.jamtronix.com/opsix/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
