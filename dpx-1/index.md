# Oberheim DPX-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim, a division of ECC Development Corporation |
| I2 | Model(s) covered | the DPX-1 Digital Sample Player (2U rack, 1987): it does not sample, it plays sounds loaded from other makers' sampler disks. The HDX-20 hard disk and the CD-ROM / individual-outputs kit are covered as options |
| I3 | Firmware studied | software 2.2 (two 27512 EPROMs, 128 KB), disassembled off line; 1.4 kept for comparison, not disassembled. Addresses in this folder are for 2.2 at base `0x400000`. Also the owner's manual, the 2.1/2.2 addendum and the service manual, which name versions 1.0 to 2.2 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987 (reported: reviewed by [Sound On Sound in July 1987](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| I8 | Latest official firmware | 2.2, released to service centres with ECO 1117, January 1988 (documented: [service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf), [2.1/2.2 addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| I9 | Program storage | Two socketed EPROMs, H (U413) and L (U310), 27256 or 27512 (documented); the whole program, no loader; the board's jumper takes either size, up to 128 KB ([hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md#P2)); a plain big-endian 68000 program, H the even bytes, loaded at `0x400000`, with a packed start-up RAM table where vectors would be (code: [F1 to F3](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#F1)); ROM test tones play with no disk loaded ([B2](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#B2)) |
| I10 | Update path | EPROM swap by a service centre, versions 1.0 to 2.2 (documented); going from 1.x to 2.2 also moves a jumper by C409 ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's built-in 68000 module, base `0x400000`; H and L interleaved, as used for this folder ([sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md#tools)); only the first two longwords are vectors ([F3](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#F3)); the memory map from the schematic and as the code uses it ([hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md#memory-map-as-the-22-code-uses-it)); no emulator or disk tool known |
| I12 | Hazards | A sample dump header clears all of memory as the dump starts (documented: [D8](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md#D8)); an E-mu `F0 18` SysEx is taken as sample data ([U1](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md#U1), code); service test 15 writes an Oberheim header and bank entries, to a disk by inference ([K5](https://wiki.jamtronix.com/dpx-1/menu-map/index.md#K5)) |
| I13 | How a custom build gets in | New EPROMs in sockets U413 and U310, the maker's own route (documented); 27512s give 128 KB with the board's jumper moved ([U5](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#U5)); no check on the program was found, so a build would need no signing (inferred: [C1](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#C1)); undone by refitting the old pair (inferred); no third-party firmware is known ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#U4), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channels, modes, controllers, MIDI echo, the sample dump standard, from the manual and addendum; no SysEx of its own; the 2.2 parser takes the whole channel-voice set and ignores real-time bytes | [midi-documented.md](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | from the 2.2 code: an E-mu `F0 18` SysEx accepted as sample data; no other SysEx, no device inquiry, no remote panel | [midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the digital board's chips and a **memory map decoded from the service manual's schematic**, and the map **as the 2.2 code uses it**: sample memory format, MIDI, disk, panel and voice registers; nothing checked on a unit | [hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md) |
| S4 | Boot and firmware update | EPROM swaps by service centres, every version from 1.0 to 2.2; the image format; ROM test tones; a **service menu at power-on** in the code | [boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | which disks it reads and its own backup format; **how the 2.2 code detects and reads each of its six formats** | [file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md) |
| S6 | Menu map | complete from the manual and addendum: six functions on a two-digit display; the 16-test service menu from the code; no script navigation | [menu-map.md](https://wiki.jamtronix.com/dpx-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Six source formats behind one detector chain**: Emulator II, the sample dump standard, Oberheim's own backup, Akai S900, the Prophet 2000 series and the Ensoniq Mirage are six format objects, each with a detect and a load method; the first whose signature matches the first sector (or the SysEx buffer) loads it, with the Mirage as the signature-less fallback, and all fill one internal recording form ([file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#how-the-22-code-reads-each-format)) | code; inferred (the S900, Prophet and Mirage labels) |
| F2 | **It reads five disk formats and converts each to 12-bit linear on loading**: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md) (5.25", performance disks, not library disks), Sequential [Prophet 2000/2002/2002+](https://wiki.jamtronix.com/prophet-2002/index.md), Ensoniq Mirage, [Akai S900](https://wiki.jamtronix.com/s900/index.md) (from 2.1), and its own backups (from 2.2) | documented ([owner's manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Owner%20Manual.pdf), [addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| F3 | **A service menu at power-on**: when the panel's key latch reads `0x44` at reset, 16 numbered tests replace the player: panel, work RAM, MIDI port, sample memory, timers, drives; one writes an Oberheim header, to a disk by inference ([menu-map.md](https://wiki.jamtronix.com/dpx-1/menu-map/index.md#service-tests)); which keys open it is not known | code |
| F4 | **An E-mu SysEx frame is accepted silently**: `F0 18 … F7` is taken as Emulator II sample data; no published chart lists it ([midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md#U1)) | code |
| F5 | **No remote panel and no other SysEx**: the display is write-only latches, the keys come from the panel matrix, and besides the E-mu frame only the sample dump standard is recognised; no device inquiry | code |
| F6 | **Samples are 16-bit words with 12 bits used** (bits 15–4) in about 1 MB at `0x800000`, played through one 12-bit converter shared by the eight voices | code; reported (the converter) |
| F7 | **Seven software versions**: 1.0, 1.1, 1.3, 1.4, 1.5, 2.1 and 2.2, each a pair of 28-pin EPROMs (H and L) for a 68000; changing from 1.x to 2.x moves a jumper | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| F8 | **2.2 lets it write disks**, in Oberheim's own format only: a backup of whatever is in memory, from any source disk, a CD-ROM or a MIDI sample dump, which loads faster than the original and can carry the front-panel settings | documented ([addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| F9 | **The sample dump standard is the only documented data path over MIDI**; 2.2 can start sends and requests itself, of one recording or all, so a disk of chosen sounds can be built from several samplers | documented |
| F10 | **Test tones in ROM**: with no disk loaded, patch 01 plays a sawtooth and patches 02–04 sine waves | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| F11 | **Upgrades from Oberheim**: a CD-ROM interface (for Optical Media International's CDS3 drive) and eight individual voice outputs on one back-panel kit; support for the HDX-20 SCSI hard disk from 2.1 | documented |
| F12 | **The memory map is in the service manual's schematic**: program EPROMs at `0x400000` (overlaid at 0 at reset), work RAM at 0, sample memory at `0x800000`, and an I/O block at `0xE00000` with a 68901, six 8254 timers, two 2661 UARTs and a 1770 floppy controller; the 2.2 code reaches that block through its last copy, from `0xFF8000` ([hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md#memory-map-as-the-22-code-uses-it)) | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf), drawing 2114); inferred (the decoding, by hand); code (the addresses used) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
