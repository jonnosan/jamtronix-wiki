# Yamaha SPX990

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha Corporation, Hamamatsu, Japan (documented: the [service manual](https://archive.org/details/yamaha_yamaha_spx990)) |
| I2 | Model(s) covered | the **SPX990 Professional Multi-effect Processor**, a 1U stereo unit with 80 preset and 100 user programs, a memory card slot, a 24 × 2 LCD and MIDI, each program a chain of pre, main and post effects (documented: the [owner's manual](https://archive.org/details/manualzz-id-1326386)) |
| I3 | Firmware studied | revision F, 1.4 of 25 Feb 1994: `yamaha_spx990_mx249f.bin`, the complete 128 KB image of the XM249 EPROM, from the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) ([B2](https://wiki.jamtronix.com/spx990/sources/index.md#firmware-builds-read)). The collection's other image, `Yam_spx990_xm249_B.BIN`, is a partial dump: its upper 64 KB is blank, so it holds only the data bank of an earlier revision, without the kernel (code) |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1993: the MIDI chart is dated 26 Jan 1993, version 1.0, and the service manual was printed in 1993 (documented) |
| I8 | Latest official firmware | 1.4 of 25 Feb 1994, Yamaha part XM249 revision F, by the collection's note (reported); the service manual lists XM249A00 and XM249B00 (documented) |
| I9 | Program storage | One 1 Mbit EPROM, IC3, Yamaha part XM249 (documented); its top 32 KB is the fixed kernel at `$8000`, the rest paged into an 8 KB window at `$6000` (code); see [V3](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#V3) |
| I10 | Update path | A chip change: no loader in the image, and the SysEx receiver takes no download (code); Yamaha's revisions are new XM249 parts (documented: [U1](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | An HD6301 disassembler and our labels; Ghidra has no 6303 of its own, so use an extension (inferred: [J2](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#J2)); MAME's m6801 core has an HD6303Y; the DSP chips are Yamaha's own, with no public tool known |
| I12 | Hazards | PAGE ▼ + STORE + BYPASS at power-on erases the user memory (documented, [K2](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#K2)); test 8 of the service test program does the same (documented); a received bulk dump replaces memory ([TC3](https://wiki.jamtronix.com/spx990/menu-map/index.md#TC3)) |
| I13 | How a custom build gets in | A replacement 1 Mbit EPROM at IC3 (inferred); keep the original; the start-up checks of ROM paging (E3) and the ACIA and DSP (E4) must pass ([U2](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md#U2)) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Yamaha documents: program change through four bank tables, two assignable controllers from CC 1–95, note triggers and pitch, clock, and **every SysEx message with its bytes**: five bulk dumps, five dump requests and a bank change | [midi-documented.md](https://wiki.jamtronix.com/spx990/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: the receiver takes exactly Yamaha's documented SysEx (code); no key or display message | [midi-undocumented.md](https://wiki.jamtronix.com/spx990/midi-undocumented/index.md) |
| S3 | Hardware and memory map | **every chip from the service manual**: HD63B03YP CPU at 8 MHz, YSP99 gate array, HD63B50 ACIA, 1 Mbit EPROM, 32 KB battery-backed SRAM, YM6007 DSP, two YM6104 EQs, YM3807 modulation chip, seven 256 Kbit DRAMs, PCM1760 ADC, two PCM63 DACs; the block diagram; **the CPU's memory map from the code** | [hardware.md](https://wiki.jamtronix.com/spx990/hardware/index.md) |
| S4 | Boot and firmware update | a **service test program** (PAGE ▲ + MEMORY + EDIT at power-on, "DIAG. V1.0", 15 documented tests and two more in the code), a RAM initialise, four error codes; the boot's vectors and checks from the code; EPROM swap; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/spx990/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the bulk dumps' headers and sizes; RAM card programs; the data inside not decoded | [file-formats.md](https://wiki.jamtronix.com/spx990/file-formats/index.md) |
| S6 | Menu map | memory mode and the five edit pages with their sub-pages, the test program, from the manuals; nothing watched on a unit | [menu-map.md](https://wiki.jamtronix.com/spx990/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The firmware is public and read**: revision F (1.4, 25 Feb 1994) is a complete 128 KB image of the XM249 EPROM in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection); the collection's B image is a partial dump, its upper half blank | code |
| F2 | **The CPU is a Hitachi HD63B03YP** (HD6303Y, 6800 family) at 8 MHz, with MIDI on its own serial port; a separate HD63B50 ACIA talks only to the gate array, which feeds the DSP chips their control data; the 1 Mbit program is paged into the CPU's 64 KB space by the gate array | documented |
| F3 | **The audio is Yamaha's own chip set**: a YM6007 DSP (marked DSP2) with seven 256 Kbit DRAMs of delay, a YM6104 EQ before it and another after it, and a YM3807 modulation generator; 20-bit converters at 44.1 kHz | documented |
| F4 | **A hidden service test program**: PAGE ▲ + MEMORY + EDIT at power-on shows "DIAG. V1.0", checks the ACIA, ROM paging and battery, then offers 15 tests (LCD, LEDs, keys, foot switches, card, encoder, MIDI loop, RAM initialise, both EQs, the DSP, its trigger, the DRAM, and a factory board test) | documented (service manual) |
| F5 | **Every SysEx message is documented to the byte**: Yamaha's `F0 43 0n 7E` bulk format with ASCII headers `LM  8A21M`, `T`, `S`, `I` and `U`, a 7-bit checksum, and dump requests `F0 43 2n 7E` | documented |
| F6 | **The DSP's effect programs are loaded by the host**: each effect's block, about 1 KB, is streamed from a page of the EPROM to the YM6007 through the ACIA in 4-byte commands (chip, register, data), and the link reads back too; so a new effect is new data in the EPROM, once the YM6007's format is known | code |
| F7 | **Two service tests beyond the documented 15**, PORT and POWER, are in the test program's name table; what they do is not traced | code |
| F8 | **No remote panel and no firmware download over MIDI**: the receiver accepts only the documented bulk formats (`M`, `T`, `S`, `I`, `U`); the keys are read only from the panel | code |
| F9 | No custom firmware or emulator is known, and MAME has no driver; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: [TX81Z](https://wiki.jamtronix.com/tx81z/index.md), another Yamaha HD6303 design; [QX5FD](https://wiki.jamtronix.com/qx5fd/index.md), whose bulk dumps use the same `LM`
header style.

## Sources

[sources.md](https://wiki.jamtronix.com/spx990/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
