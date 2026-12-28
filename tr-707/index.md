# Roland TR-707 (and TR-727)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (service notes 1st edition July 1985) |
| I2 | Model(s) covered | the **TR-707** Rhythm Composer: 15 PCM voices, a 64-pattern / 4-track sequencer, an LCD step grid, MIDI IN and OUT, DIN sync, tape save and tape sync, a trigger out and the M-64C RAM cartridge. Its sibling the **TR-727** (Latin percussion) shares the board, the program and the MIDI protocol, and is covered where it differs |
| I3 | Firmware studied | three OS builds, all 16 KB images for the Hitachi HD6303X: **MAME's dump** (the TR-707 OS in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s `tr707` ROM set; version not labelled, **Ver.2 or later, inferred**; SHA-256 `7ffa2940…`), a **Ver.0** build (labelled Ver.0 by the owner who dumped it; not in MAME; `176115e0…`) and the **TR-727 OS v1.0** (`7bca69d3…`). Also the four TR-707 voice ROMs, for their format only. **Addresses in this folder are for MAME's dump** unless a row says otherwise. Hashes in [sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md) |
| I4 | Units examined | **none yet.** Everything here is an off-line read of the images and of Roland's documents. Nothing has been sent to a unit, so nothing is tagged "measured" |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | TR-707 1985, TR-727 1985 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_TR-707)) |
| I8 | Latest official firmware | TR-707 Ver.2; TR-727 not found (documented) |
| I9 | Program storage | 16 KB ROM in IC13, a 27128 EPROM or an HN613128 mask ROM (documented); at `$8000-$BFFF`, mirrored at `$C000-$FFFF`, with no header or checksum ([H2](https://wiki.jamtronix.com/tr-707/hardware/index.md#H2), [firmware images](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#firmware-images), code); whether IC13 is socketed was not checked ([firmware update](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#firmware-update)) |
| I10 | Update path | A chip swap in IC13, with no loader of any kind (code, documented); Ver.2 EPROM copies are reported as an upgrade ([firmware update](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#firmware-update), reported: [Yahoo tr-707 list](https://www.florian-anwander.de/yahoo/tr-707/1270.html)) |
| I11 | Tools to start with | Ghidra with [sigurasg/GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) for the HD6303X (code); [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) emulates the unit (reported), and [Vintage Emulator Studio](https://github.com/antoniograzioli/VintageEmulatorStudio) packages it as a plug-in (reported); [Arakula/f9dasm](https://github.com/Arakula/f9dasm) cross-checks the decode ([sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md)) |
| I12 | Hazards | A lone SysEx want-to-send or request freezes the unit (code); until more MIDI arrives or power-off ([S6](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md#S6)); bulk-load blocks are written to RAM before their checksum is tested ([S4](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md#S4)); PATTERN CLEAR + INST SELECT with a cartridge in runs the cartridge RAM as code ([K2](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#k2-the-cartridge-boot)); TRACK + GROUP A at power-on erases patterns and tracks ([K3](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#K3)) |
| I13 | How a custom build gets in | New code in IC13 runs as burned, with no ROM self-check (code); refitting the old chip undoes it ([firmware update](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#firmware-update), inferred); the undocumented cartridge boot runs code from the M-64C's RAM without touching the OS ([K2](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#k2-the-cartridge-boot), code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the owner's manual's MIDI pages, chart and implementation restated; where the code differs (a misprinted SysEx opcode, unreachable velocities, OMNI and note assignment only from Track Play) | [midi-documented.md](https://wiki.jamtronix.com/tr-707/midi-documented/index.md) |
| S2 | Undocumented MIDI | the whole receive and transmit surface traced: MIDI notes press main keys, the bulk dump accepts single pages, a lone handshake freezes the panel, a real-time soft thru, no device or model ID. No remote front panel | [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU, chips, ports, interrupts and the memory map; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s map confirmed against the code | [hardware.md](https://wiki.jamtronix.com/tr-707/hardware/index.md) |
| S4 | Boot and firmware update | reset path, every power-on key combination (one undocumented: **boot from the cartridge RAM**), the test mode, the memory check, the differences between the three builds; updates are an EPROM swap | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | **all user data decoded from the code** (no dump from a unit decoded yet): battery RAM, pattern and track layout, step encoding, the SysEx bulk dump, the tape format, the M-64C cartridge, and the voice-ROM layout (no sample data) | [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md) |
| S6 | Menu map | complete for both models, from the manuals and the code; where those two disagree; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/tr-707/menu-map/index.md) |

## Main findings

1. **Power-on with PATTERN CLEAR + INST SELECT and a cartridge inserted runs code from the cartridge RAM**
   (`JMP $3000`). Without a cartridge the same keys open Roland's documented test mode. The cartridge branch is in
   all three builds, byte for byte, and no document mentions it. (code)
2. **The demo restore (TRACK + GROUP A at power-on) keeps the MIDI channel, OMNI and the receive note map.** It
   clears `$2000-$2EFF` only; the MIDI settings live above it. That the restore exists is documented; that it
   spares the MIDI settings is not. (code)
3. **A received MIDI note is a press of a main key.** In Track Play the note is looked up in the user note map and
   OR'd into the panel's key-event bytes, so it plays the pad, takes part in note assignment and, held with
   SHUFFLE/FLAM, flams. This is the only remote key injection there is. (code)
4. **The SysEx bulk load accepts any subset of its 15 pages, in any order, and writes each to RAM before testing
   its checksum.** So want-to-send, one data block, end-of-file rewrites one 256-byte page. (code)
5. **The bulk dump carries no device ID and no model ID, and the TR-727 v1.0 exclusive code is identical to the
   TR-707's**, instruction for instruction and constant for constant. The report on the
   [HKA Design TR-707 expansion page](https://hkadesign.org.uk/tr707expansion.html) that the 727's program ROM has a
   "different SysEx ID" does not hold for 727 v1.0 (reported claim; our check: code). Either it describes the
   different meaning of the voice data, or a later 727 OS differs; no other 727 OS image was found.
6. **The receive table's `F0 41 42` in the owner's manuals is a misprint for `52`**: the code compares the data
   opcode with `$52` and accepts no `$42` anywhere. (code)
7. **A lone want-to-send or request freezes the unit** (timers off, LEDs and LCD dark) until enough MIDI bytes
   arrive or the power is cycled: no step of the handshake has a timeout. (code)
8. **Ver.0 and later builds**: all 200 functions pair one-to-one across the three images. MAME's dump adds a bar
   reset after pattern and song selection, ends a step on `>=` where Ver.0 tests `=` (in Ver.0 an overshoot runs
   past an 8-entry jump table into data and the computed jump faults through the TRAP vector to the reset entry
   `$C000` — Roland's documented Ver.0 reset), defers a STOP that lands in a clock tick, gives master F8 its own
   transmit slot and stops echoing FE. The 727 v1.0 differs from MAME's 707 dump only in data (demo, note maps,
   flam-out tables) and one test-mode delay. (code; only the final runaway→TRAP hop inferred)
9. Transmitted velocities top out at **112 (118 on a flam's second hit)**, not the chart's 124; shuffle changes
   **timing only**, where the manual describes a volume bounce; OMNI and note assignment are reachable **only from
   Track Play**, where the manual says Track Write in two places and Track Play in two others. (code)
10. **Standing goals.** Factory / test modes: **present** (the documented test mode, the demo restore, the
    undocumented cartridge boot; none reachable over MIDI, and there is no soft reboot). Remote panel, read the
    screen: **absent** (nothing transmits LCD or LED state). Remote panel, inject a key: **partial** (MIDI notes
    press main keys 1-16 in Track Play only; nothing reaches SHIFT, the mode keys or ENTER). Other undocumented
    behaviour: **present**, listed in [midi-undocumented.md](https://wiki.jamtronix.com/tr-707/midi-undocumented/index.md). (code)

## Sources

[sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).

## Compared with the TR-808 and TR-909

The three machines were read side by side; [the comparison](https://wiki.jamtronix.com/tr-707/compare-tr-707-808-909/index.md) lines them up row by row.
In short (each point inferred from separate code reads; no Roland document states a lineage): the 707 and the 909
share one SysEx bank-dump protocol (the same opcodes, two-nibble encoding, checksum and missing device ID; a
different format byte and block count, so the dumps do not cross over); both later revisions fixed the same class
of MIDI clock and STOP/CONTINUE races; and each of the three has a hidden boot path fed from outside, none
reachable over MIDI (the 808 a factory RAM loader, the 909 a signed ROM-cartridge hook, the 707 the cartridge-RAM
boot above).
