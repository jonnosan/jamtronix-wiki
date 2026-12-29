# Alesis SR18

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis (2008–) |
| I2 | Model(s) covered | the SR18 drum machine. **The Akai XR20 is the same board ("LD32") and very probably the same firmware**: one image carries both identities and picks one from a sensed hardware flag [code] |
| I3 | Firmware studied | **V1.02** (the only update ever released, 1 Oct 2008; the file is dated 26 July 2008). The decoded image is a **Blackfin boot stream** whose 260 block headers give every block's runtime address, so the whole runtime memory map is known ([hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md)). Addresses in these pages are either **image offsets** in that build or **runtime** addresses; each table or section says which. For SDRAM code, runtime = image offset − 0x14 below image 0x10016 and − 0x1E above it |
| I4 | Units examined | one SR18. **The undocumented SysEx has been sent to it and verified** (15 Dec 2026), and its firmware reports **V1.02** in its own backup header, matching the image studied. An **unofficial build with a SysEx monitor was also flashed and run on it** (18 Dec 2026), which is how the flash and boot loader were read ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)). With it, songs built from MP3s were written into the unit and played, with nobody at the panel (19–21 Dec 2026; on 21 Dec from stock firmware to a playing song entirely with jtx-remote, from a Windows laptop over a USB MIDI interface). Stock V1.02 and V2.07 have since been sent to it in both directions (25 Dec 2026) |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2008 (reported: [Thomann](https://www.thomann.co.uk/alesis_sr18.htm)) |
| I8 | Latest official firmware | V1.02 (1 Oct 2008) (reported) |
| I9 | Program storage | A 32 MB banked NOR flash, with the factory samples [code]; boot loader and app in bank 0, samples in the others; user memory is on a separate SPI flash ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#D1)) [code; measured 18 Dec 2026] |
| I10 | Update path | A SysEx update file over MIDI, into the boot loader with REC held (reported); sent that way on a unit [measured 25 Dec 2026]; the loader has no version gate ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#D4)) [code]; Alesis issued one update, V1.02, behind a form ([F2](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#F2)) (reported) |
| I11 | Tools to start with | Ghidra with the Blackfin module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) [code]; as in [sources.md](https://wiki.jamtronix.com/sr18/sources/index.md#T3); the update file's packing and the BF53x boot stream are decoded ([boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#F4) to F7) [code]; [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) sends and verifies firmware [measured 25 Dec 2026]; [Weichwolf/sr18-emu](https://github.com/Weichwolf/sr18-emu) runs the V1.02 application (reported) |
| I12 | Hazards | Owners report units stuck or dead after the official update (reported); [boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#U4); the loader can skip part of a block and still finish ([U7](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#U7)) [code; measured 25 Dec 2026], and drops bytes if not paced ([U8](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#U8)) [code]; SAVE/COPY + ERASE at power-on wipes user memory ([B2](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md#B2)) [code; documented] |
| I13 | How a custom build gets in | A patched update file through the boot loader [measured 18 Dec 2026]; as [V2.07](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#installing) is; the boot loader is never written, so stock V1.02 sent the same way puts it back ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#installing)) [measured 25 Dec 2026] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the reference manual; the chart is wrong in several places. **Factory defaults measured on a reset unit** (the manual states none). **Every received message type traced through the firmware**, so what each one does, and under which setting, is known from the code | [midi-documented.md](https://wiki.jamtronix.com/sr18/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx surface is mapped completely, **the 63 property IDs are recovered** and the parameter interface is **verified on a unit**. On stock firmware there is **no remote front panel and no read path** of any kind, read from the code | [midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md) |
| S2a | Unofficial firmware | an **unofficial build adds a SysEx monitor** (ping/peek/poke/call) — the read path stock lacks, the first custom firmware for the LD32 platform. It reaches a layer's MIDI channel (panel-only on stock), reflashes the app over MIDI, rewrites the sound ROM and the user memory, presses keys, reads the screen and runs the transport; **flashed and verified on a unit** | [firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md) |
| S3 | Hardware and memory map | CPU confirmed from the code (Blackfin; the L1 layout fits an ADSP-BF531); **the full runtime map from the boot-stream headers**; storage split, MIDI receive path, key matrix and message bus located | [hardware.md](https://wiki.jamtronix.com/sr18/hardware/index.md) |
| S4 | Boot and firmware update | the update file's format and the boot-stream image decoded (checksum solved, stock rebuilds byte for byte); **every power-on key read from the code**; **the backup filesystem and all five backup file types (setup, pattern, song, drum kit, bass program) decoded**, and a configuration built off line written into a unit. **The boot loader and the two flash devices have since been read off the unit** through the monitor, and the NOR flash-write protocol disassembled | [boot-and-firmware.md](https://wiki.jamtronix.com/sr18/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | complete: the filesystem and all five file types | [file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md) |
| S6 | Menu map | complete for the panel, from the code and the manual; on stock no remote navigation, but MIDI can start, stop and set most values (the unofficial build adds key presses and a screen read) | [menu-map.md](https://wiki.jamtronix.com/sr18/menu-map/index.md) |

## Main findings

1. **An undocumented "set any parameter" SysEx command**, `SYX_CMD_CONTROL_BATCH` (`F0 00 00 0E 2D 07 …`), and a
   streaming variant (`02`), reaching **63 properties whose IDs are known**: pads, mixer, envelopes, filter, setup,
   and the whole reverb, compressor and EQ chain. **Not gated** (the backup commands need RESTORE mode; these
   don't), and **verified on a unit** [measured 15 Dec 2026]. Its reason for existing is in the firmware too: hidden
   effect-edit pages, unreachable in this build, send the same message [code].
2. **The whole user memory can be read from a backup and built off line.** The backup is a raw image of a small
   flash filesystem; its block headers, the per-file checksum and the mount's validity rules are read from the code,
   and **all five file types are decoded**: the setup byte by byte, patterns (12 tracks of note and bass-bend
   events at 96 ticks per quarter), songs (steps and tempo changes), and drum kits and bass programs (per-pad sound,
   level, output, pan, sends, tune, envelope). The layouts rebuild every file of a unit's dump byte for byte [code;
   checked against a dump 15 Dec 2026]. A setup built this way was **restored into a unit and kept**
   [measured 15 Dec 2026]. A built pattern, song or kit has not been sent through the stock restore; written straight
   into the serial flash by the unofficial build (finding 11), they mount and play [measured 19–21 Dec 2026].
3. **No remote front panel, and no MIDI path to pattern or song selection.** Keys reach the firmware only from the
   key-matrix scanner, and nothing transmits the display. Received MIDI can play notes, select kits (Program
   Change), run the transport and SPP (with CLOCK IN on), bend the bass, and set properties; Song Select is
   ignored and only CC 0/32 are read [code]. (The unofficial build adds key presses and a screen read: finding 11.)
4. **The chart is wrong in both directions**: Start/Stop/Continue are received (with CLOCK IN on) [code; Start
   measured 26 Nov 2026], and so is **Song Position Pointer**, while stopped [code; measured 21 Dec 2026]. And a
   **firmware bug** takes each MTC quarter frame as a program change on channel 2 [code; measured 21 Dec 2026].
5. **Factory defaults measured**, which the manual never gives — including that **Perc ships on channel 10, the
   same as Drums** [measured 15 Dec 2026]; the firmware's own defaults routine agrees with every saved value [code].
6. **It is a debug build**: asserts are compiled in with file, line and expression, which give away the source tree
   (about 70 `.c` files) and the command names. A failed assert halts the unit, scrolling the failing expression on
   its LCD until it is power cycled [code].
7. **No read path at all, on stock firmware.** Nothing in the stock SysEx surface replies with memory or parameters,
   and the only bulk send is the whole-memory backup, which **only the panel starts** [code]. Factory patterns, kits
   and samples can't be got out over MIDI on stock [code]. (An unofficial build adds one — finding 10.)
8. **Power-on key modes**, several undocumented: besides the documented restore and factory reset, holding SYSTEM
   SETUP shows a hidden version page with an **undocumented second page giving the sound ROM's version**, and the
   **boot loader has a factory Diagnostics self-test menu** — hold `[2]+[3]` at power-up (reported as `[1]+[2]+[3]`, which holds both) — with twelve tests
   (LCD, LEDs, switches, pads, footswitch, jog, audio, MIDI, flash, EEPROM, board, version). The application image
   itself carries no test/diagnostic strings; the diagnostics live in the boot loader [code; reported
   ([alesisdrummer.com](https://www.alesisdrummer.com/index.php?topic=9193.0))].
9. **The update file uses an unusual packing**: a continuous MSB-first bitstream of 7-bit groups, not either common
   group-of-eight scheme; its per-block checksum is the XOR of the decoded bytes including the trailing `05`, so
   stock rebuilds byte for byte; and the stock running firmware refuses the update command (`03`), so only the boot
   loader takes updates [code].
10. **An unofficial firmware adds the read path and more.** A small **SysEx monitor** (ping/peek/poke/call) spliced
    into stock V1.02 — the first custom firmware for this platform — reads and writes any address over MIDI. Built
    on top of it, host-side: **setting a layer's MIDI channel** (panel-only on stock), and **reflashing the
    application flash over MIDI from normal running mode with a watchdog self-reboot**, writing only the app region
    so the boot loader's recovery path stays intact; and **reading and writing the factory sound ROM** — its whole
    directory and sounds read out and decoded ([sound-rom.md](https://wiki.jamtronix.com/sr18/sound-rom/index.md)), and a **128 KB sound-ROM sector
    erased, reprogrammed over MIDI by a RAM-resident flash writer, and verified** against the unit's own contents
    [measured 19 Dec 2026]. The flash is a **banked 32 MB parallel
    NOR** at `0x20000000` with **128 KB uniform erase sectors** (AMD/Spansion command set, confirmed by a live CFI
    query; bank 0 = boot loader + app, the other banks = the factory samples) plus a separate serial SPI flash for
    the user filesystem. Flashed and **verified on a unit** [measured 18 Dec 2026]; it is distributed as a patcher
    you apply to your own stock image ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md)).
11. **A unit can be loaded with a new song and played with nobody at it** [measured 19–21 Dec 2026]. Sound-ROM
    sectors are rewritten by a read-modify-write on the unit itself, checked by hash before the erase and after the
    write (57 sectors, a 106-sample bank, in 81 minutes over DIN); the user memory is written straight into the
    serial flash without RESTORE mode; keys are pressed by posting the main loop's own key message, the screen
    text is read from RAM, and songs start from the top on the unit's own tempo by calling the transport routines
    ([firmware-v2.07.md](https://wiki.jamtronix.com/sr18/firmware-v2.07/index.md#operating-a-unit-remotely)). With a keymap's fixed-pitch flag, a new
    sample plays at its own pitch from any pad, so vocal phrases go on the PERC pads ([sound-rom.md](https://wiki.jamtronix.com/sr18/sound-rom/index.md)).
    [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) turns an MP3 into such a song and installs it:
    [step by step](https://github.com/jonnosan/jtx-remote/blob/main/docs/sr18-your-own-song.md).
12. **Drum and perc pads are one-shot unless DECAY is 0**: with DECAY 1–99 a note-off is ignored and the whole
    sample plays; at 0 the pad is gated. The DECAY curve and assign-group choke are measured
    ([file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md)) [code; measured 20 Dec 2026].

## Sources

[sources.md](https://wiki.jamtronix.com/sr18/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
