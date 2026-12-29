# Novation Drum Station (DrumStation, D-Station)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Novation |
| I2 | Model(s) covered | the 1U Drum Station rack module: the "classic" first version (1995/96), the V2 (1997, orange lettering) and the D-Station (2002, a new panel on the same design). One owner's manual covers them all |
| I3 | Firmware studied | **v1.3**, read and disassembled: both EPROMs of one unit read (hashes only, in [sources.md](https://wiki.jamtronix.com/drum-station/sources/index.md)), and the 32 KB program disassembled with a recursive-descent pass over [MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp). The 1.2 → 1.3 difference is six bytes; the sample ROM did not change |
| I4 | Units examined | one rack unit with OS 1.3, opened to read its chips, played over MIDI, and running our [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md) since 25 Dec 2026 |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 1995 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Novation_Digital_Music_Systems)) |
| I8 | Latest official firmware | 1.3 (documented) |
| I9 | Program storage | One 32 KB program EPROM, socketed [measured 20 Dec 2026]; on one unit; samples and the DSP's program are in a second, 512 KB ROM, also socketed ([boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md#B1)) (reported; measured 20 Dec 2026) |
| I10 | Update path | A new program chip from the dealer; no field update (documented); Novation never issued firmware files ([boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md#B4)) (documented) |
| I11 | Tools to start with | [MAME's MN1880 decoder](https://github.com/mamedev/mame/blob/master/src/devices/cpu/mn1880/mn1880d.cpp) for the program [code]; [MAME's drumsta driver](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp) runs the v1.2 ROMs (reported); an EPROM programmer for 27C512 ([firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md#T5)) [measured 25 Dec 2026] |
| I12 | Hazards | Received program dumps overwrite one program or all, with WRITE on Enable (documented); [midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md#P4); the case must be opened to swap the program chip ([firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md)) [measured 25 Dec 2026] |
| I13 | How a custom build gets in | A new 32 KB program EPROM in the socket [measured 25 Dec 2026]; the boot has no checksum or signature ([boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md#firmware-update)) [code]; putting the original chip back undoes it, not yet tried ([firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md#Q2)) [inferred] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the owner's manual and its 1996 addendum, restated (notes, CC map, program change, SysEx save, clock) | [midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md) |
| S2 | Undocumented MIDI | the MIDI-in path and the SysEx handler read from the program: the receive interrupt and buffer, the running-status parser, and the two SysEx dump commands with their byte values | [midi-undocumented.md](https://wiki.jamtronix.com/drum-station/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and the CPU's data-space map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp); the program-space layout read from the code | [hardware.md](https://wiki.jamtronix.com/drum-station/hardware/index.md) |
| S4 | Boot and firmware update | ROMs and versions; the start-up; the AUDITION power-on branch; the six bytes that changed 1.2 → 1.3; no field update | [boot-and-firmware.md](https://wiki.jamtronix.com/drum-station/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the stored data and the nibble-split SysEx dump format | [file-formats.md](https://wiki.jamtronix.com/drum-station/file-formats/index.md) |
| S6 | Menu map | complete at the level of modes and utility pages, from the owner's manual; no script can navigate it on stock firmware | [menu-map.md](https://wiki.jamtronix.com/drum-station/menu-map/index.md) |
| S7 | Sound chip | how the DSP boots, what the CPU sends it, free memory, running your own program | [sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md) |
| S8 | Patched firmware | **1.4** (ours): a SysEx monitor, remote panel and sound chip loading; on one unit and tested | [firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The main chips**, read off the board of a 1.3 unit and matching [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp), which emulates the unit (working since 26 Oct 2026): a **Panasonic MN1880-family CPU** (8 MHz in MAME) in a custom package marked "NOVATION BASS STATION", an **Analog Devices ADSP-2181 DSP** that the CPU drives over its IDMA port, a 32 KB program ROM, a 512 KB sample ROM, a 2 KB **Microchip 28C17 EEPROM** for user data (an Atmel AT28C64 in MAME) and four **AD1859 DACs** | measured 20 Dec 2026 (chip markings) and 25 Dec 2026 (our code runs on both processors); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| F2 | The CPU has **no MMU** (MAME builds it as an MN1880023 with the MMU off), so the program space is a flat 16 bits served by the single 32 KB ROM at `0x0000`–`0x7FFF`; all code and every branch/call target lives in that range. The program space is **big-endian** (confirmed by the reset vector: bytes `0E C0` → reset `0x0EC0`), which is the subtle part when reading the code — a disassembler that treats the 16-bit branch/call operand as little-endian invents targets above the ROM | code (20 Dec 2026) |
| F3 | **MIDI in** is interrupt-driven: the UART-receive interrupt stores each byte in a 32-byte ring buffer, handling System Real-Time bytes (`0xF8`–`0xFF`) at once without buffering; a running-status parser then dispatches by status byte | code (20 Dec 2026) |
| F4 | The **SysEx handler** checks a fixed header `F0 00 20 29 02 01 <command>` (`00 20 29` = Novation's manufacturer ID) and reassembles a **nibble-split** payload (each data byte sent as two MIDI bytes, high nibble first). The command is matched only against **`0x22`** (a single-program dump, 140 data bytes — the 288-byte wire message of the one published dump); **any other command byte is the bulk dump** (2048 data bytes, the byte `0x11` on transmit). That is the whole surface — no further command is looked for. The device **receives** both (storing them on EOX) and **transmits** both, but transmission is triggered only from the panel's dump function, not by any received message, so **there is no dump-request command and the unit does not reply to one** | code (20 Dec 2026) |
| F5 | The **1.2 → 1.3 change is six bytes**: three per-voice parameter-table entries (`1C`→`19`, 28→25), a two-byte immediate on the AUDITION power-on branch that tracks the version number (`0C`→`0D`, 12→13), and one per-voice state byte (`FF`→`FE`). The polyphony fix the V2 is noted for is the parameter and state bytes; the version bytes are cosmetic | code (20 Dec 2026); inferred (which byte does what) |
| F6 | **AUDITION held at power-on** takes a special branch in the code that writes the version digits (`13` on 1.3) straight into the two variables the display reads for the program number — so it shows the OS version, as the manual describes. On one 1.3 unit, one try, no version was shown: it started on the last program [measured 20 Dec 2026]. | code (20 Dec 2026); documented; measured 20 Dec 2026 |
| F7 | **Both ROMs are socketed EPROMs**, labelled "DRUM V1.3". The 512 KB sample ROM of 1.3 is **byte-identical to MAME's v1.2 `u28`**; the 32 KB 1.3 program differs from MAME's v1.2 `u15`, so 1.2 → 1.3 changed the program only | measured 20 Dec 2026 (one unit, two identical reads per chip) |
| F8 | Against the usual targets: **no screen-read and no key-inject over MIDI** were found (the display is two 7-segment digits and eight LEDs), so a remote panel looks absent; **no test or service mode** was found after checking the four places one could live — the power-on key test, the SysEx command set, the key decoder, and the main loop's round-robin task scheduler (whose index is never loaded with a chosen value, so no key can divert it) | code (20 Dec 2026); inferred |
| F9 | **The DSP boots from the sample ROM**, and most of its memory is free. A program of your own can be loaded beside the stock one and entered by changing one word; it is gone at power-off ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md)) | code; inferred (emulated); measured 25 Dec 2026 (loading) |
| F10 | **Controllers sent back to back are lost**; 20 ms apart they all arrive ([midi-documented.md](https://wiki.jamtronix.com/drum-station/midi-documented/index.md), X1) | measured 12 Dec 2026 |
| F11 | **Firmware 1.4 (ours) adds a remote panel and sound chip loading over SysEx**, as a patch for your own chip's contents ([firmware-1.4p2.md](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md)) | measured 25 Dec 2026 |

## Sources

[sources.md](https://wiki.jamtronix.com/drum-station/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
