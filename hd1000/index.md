# Ibanez HD1000

The HD1000 Harmonics/Delay (1983) is a 1U pitch shifter and digital delay. It has **no MIDI**. It is here for its hardware: we found no
free service manual, schematic or chip list for it, so this folder records what is on the board and where its program lives.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Ibanez. Also sold as the Maxon HD1000 (reported: [Equipboard](https://equipboard.com/items/maxon-hd1000-harmonics-delay)) |
| I2 | Model(s) covered | the Ibanez HD1000 Harmonics/Delay |
| I3 | Firmware studied | none: the program is inside the CPU, and no way to read it without destroying the chip was found. No addresses in this folder |
| I4 | Units examined | one, a 220–240 V version, opened on 24 Dec 2026 to read its chip markings. It was not powered, probed or adjusted |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1983 (documented: the date of the owner's manual) |
| I8 | Latest official firmware | not found; the program can't be updated |
| I9 | Program storage | Mask ROM inside the CPU, a NEC µPD7502, 2 KB [measured 24 Dec 2026 for the chip, inferred for where the program is]; every chip is soldered and no separate ROM or EPROM was seen ([F1](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F1)) |
| I10 | Update path | None: mask ROM in a soldered chip, and no data connection of any kind [inferred]; see [firmware update](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#firmware-update) |
| I11 | Tools to start with | NEC's µPD7500 instruction set and memory map are in its 1987 data book (documented: [NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)); no disassembler or emulator for the family was found, MAME has no core for it (reported: [MAME's JX-8P driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)), and no dump exists ([F4, F5](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F4)) |
| I12 | Hazards | Reading the program out would destroy the CPU: no read-out mode is known (reported: [NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf), inferred); NEC shows no ROM read-out mode, test pin or external program bus for the part ([F3](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F3)); there is no MIDI or data port to send anything to [documented] |
| I13 | How a custom build gets in | None: the program is mask ROM, and NEC lists no EPROM version of the part (reported); see the [NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf) and [F3](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md#F3) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the HD1000 has no MIDI** | [midi-documented.md](https://wiki.jamtronix.com/hd1000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: no MIDI socket and nothing that could receive it | [midi-undocumented.md](https://wiki.jamtronix.com/hd1000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips on the board, with a few hidden or unreadable; the CPU's own memory map (vectors, tables, LCD data, RAM) from NEC's data sheet; no schematic | [hardware.md](https://wiki.jamtronix.com/hd1000/hardware/index.md) |
| S4 | Boot and firmware update | where the program lives and why it can't be read or updated | [boot-and-firmware.md](https://wiki.jamtronix.com/hd1000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | nothing stored that a user can move | [file-formats.md](https://wiki.jamtronix.com/hd1000/file-formats/index.md) |
| S6 | Menu map | complete from the manual; nothing watched on a unit | [menu-map.md](https://wiki.jamtronix.com/hd1000/menu-map/index.md) |

## Main findings

1. **There is no ROM chip to pull.** Every chip seen is soldered, and no separate program ROM was seen. The program is in the
   2 KB mask ROM inside the CPU, a NEC µPD7502 [measured 24 Dec 2026 (the chips); inferred (where the program is)].
2. **The CPU probably runs only the panel and display.** The manual describes two processors, one for the signal path and one for
   the LCD and buttons [documented]. The µPD7502 has an LCD driver built in, so it is most likely the second; the first is most
   likely the NEC µPD65010 gate array [inferred].
3. **The delay memory is 4 KB in all**: two 2K × 8 static RAMs [measured 24 Dec 2026]. The manual calls them 4K each [documented].
4. **The converters are 8-bit parts with a compander round them**: DAC08-type converters, and NE571 companders
   [measured 24 Dec 2026; the DAC markings are blurred].
5. **The CPU's map is NEC's**: reset at `000H`, interrupt vectors at `010H`–`030H`, call tables at `0C0H`–`0FFH`, LCD segment
   data at the bottom of its 128 × 4-bit RAM; there is no MAME core or other emulator for the family, and no dump [documented
   ([NEC 1987 data book](https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/nec/_dataBooks/1987_Microcomputer_Products_Vol_1.pdf)); reported ([MAME's JX-8P driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp))].

## Sources

[sources.md](https://wiki.jamtronix.com/hd1000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
