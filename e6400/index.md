# E-mu E6400 (Emulator IV Classic family)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems (1997–) |
| I2 | Model(s) covered | the E6400 rack. The E4XT and E-Synth Rack share its main board (AP524) and parts list, and the E4X is the same board with 4 MB of CPU RAM; all run the same Classic EOS, so most of this should apply to them [documented: parts list, schematic; inferred for behaviour]. The Ultra models (E4 Ultra, E6400 Ultra…) are a different board and CPU (ColdFire) and are **not** covered here, except where compared: they have their own folder, [EOS Ultra series](https://wiki.jamtronix.com/eos-ultra/index.md). So do the earlier Emulator IV and e64 on their own boards (AP413, AP437, AP500), with the OS versions before EOS 4: [Emulator IV and e64](https://wiki.jamtronix.com/emulator-iv/index.md) |
| I3 | Firmware studied | **EOS 4.62 for Classic units** (the last Classic OS) and **boot block v2.0a**. All firmware addresses in this folder are for these two builds. EOS 4.10a (Classic) and 4.61 (Ultra) were compared for the SysEx surface |
| I4 | Units examined | one E6400 Classic: EOS 4.62 (read over MIDI), boot v2.0a (seen at power-on), 64 voices, 1 MB CPU RAM, 2 MB CPU flash, no effects card, no digital I/O or option cards. Messages were sent to it over MIDI on 11–20 Dec 2026; everything tagged "measured" was tried on it. The menu walk of 17 Dec and the tests of 19–20 Dec ran on the same unit with our patched [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) |
| I5 | Findings as of | 23 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 1997 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/emu-e4x)) |
| I8 | Latest official firmware | EOS 4.62 (Classic models) (reported) |
| I9 | Program storage | A 2 MB flash SIMM at address 0, code run in place [code]; a boot block that no OS update writes, the OS from `0x10000`, user presets and sequences from `0x140000` ([boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#F1)) [code] |
| I10 | Update path | An OS floppy, read by the boot block at power-on (documented); the boot block's own update ([boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U1)) [code]; no OS over MIDI on the Classic ([U9](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U9)) [code]; the stock CpySys key writes the installed OS to a floppy ([U8](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U8)) [code; measured 17 Dec 2026] |
| I11 | Tools to start with | Ghidra for the 68020, and GCC for m68k [inferred]; EOS uses GCC's calling convention ([boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#firmware-images)) [code; inferred]; the image format is uncompressed with a 32-bit sum ([M1](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#M1) to M5) [code]; [nkrypth/eosflash](https://github.com/nkrypth/eosflash) unpacks images (reported) |
| I12 | Hazards | A floppy with bad sectors stopped an update half-way and left no OS [measured 17 Dec 2026]; the update checks no checksum before erasing ([boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U3)) [code]; any good OS floppy recovers the unit ([U4](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md#U4)) [code; measured 17 Dec 2026]; remote keys can start diagnostics that destroy hard-disk data ([menu-map.md](https://wiki.jamtronix.com/e6400/menu-map/index.md#H18)) (documented) |
| I13 | How a custom build gets in | A patched OS floppy through the stock update [measured 17 Dec 2026]; as [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#installing) is; the stock 4.62 floppy puts the original back ([eos-4.63.md](https://wiki.jamtronix.com/e6400/eos-4.63/index.md#T8)) [measured 17 Dec 2026] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: E-mu's EOS SysEx document checked command by command against the 4.62 receive code | [midi-documented.md](https://wiki.jamtronix.com/e6400/midi-documented/index.md) |
| S2 | Undocumented MIDI | the receive dispatchers are mapped completely; the main finds are measured on the unit, the rest read from the code | [midi-undocumented.md](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the main chips placed from the code; a few minor regions unknown | [hardware.md](https://wiki.jamtronix.com/e6400/hardware/index.md) |
| S4 | Boot and firmware update | the boot block read in full (every reachable path); the floppy update and image format known | [boot-and-firmware.md](https://wiki.jamtronix.com/e6400/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the `.E4B` bank (every chunk 4.62 uses), the EMU3 disk filesystem, EOS and DOS floppies, read from the code and checked against real banks; a few preset and zone bytes that 4.62 never reads, and Resident Flash, open | [file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md) |
| S6 | Our patched OS, **EOS 4.63** | built and running on one unit: a SysEx monitor (peek, poke, call), four RAM hooks and a reserved RAM block, with the source and a script that turns your own 4.62 OS floppy image into an installer | [eos-4.63.md](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) |
| S7 | Menu map | every screen, soft-key row and dialog known; the first two levels walked on the unit, the rest from the manual and the code. A script can press every key and read the screen | [menu-map.md](https://wiki.jamtronix.com/e6400/menu-map/index.md) |
| S8 | A tool | [jonnosan/e6400-remote](https://github.com/jonnosan/e6400-remote): a remote front panel and toolkit in Python with no dependencies (screen, keys, parameters, samples to and from WAV; on 4.63 the monitor and a fast sample read); archived, replaced by [jonnosan/jtx-remote](https://github.com/jonnosan/jtx-remote) | [e6400-remote](https://github.com/jonnosan/e6400-remote) |
| S9 | SCSI: disks, CD-ROM and SMDI with a SCSI2Pi board | the sampler mounts a board's disk and CD-ROM; SMDI identify, header, send and receive of a sample work from the board as initiator, sending at 333 KB/s and receiving at 157 KB/s | [scsi-smdi.md](https://wiki.jamtronix.com/e6400/scsi-smdi/index.md) |

## Main findings

1. **The remote front panel in stock EOS, E-mu's "PEPtalk"**, on E-mu product ID `7F` (`F0 18 7F dd …`): press and
   release any panel button, turn the data wheel, read the LEDs, dump the 240×64 screen. This much was already public:
   the session handshake ([midimachines, 2016](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/)),
   a working browser front panel with keys, wheel, LEDs and screen ([Ray Bellis's e-remote on emu.tools](https://www.emu.tools/#/e-remote)),
   and two open-source clients ([chrispurusha/EmuUtility](https://github.com/chrispurusha/EmuUtility) and
   [lentferj/eosed](https://github.com/lentferj/eosed)); the name and an E-mu document of 1996 describing the
   protocol are reported by [lentferj/eosed](https://github.com/lentferj/eosed) [reported]. **What this folder adds**
   is the receive side read from the 4.62 firmware: every command the handler accepts, including those no published
   client uses (set LEDs, forward the unit's own key and wheel events to the remote, pop up message boxes, draw soft-key labels, draw on the LCD,
   define and draw your own bitmaps, play notes), the session rules, and timing and lockout notes from driving a Classic unit
   [code; measured 11–20 Dec 2026]. It is very probably also what E-mu's "EOS Link" software sent over SCSI [inferred].
2. **Remote disk commands** on E-mu command bytes `05`–`07` (`F0 18 21 dd 05|06|07 …`): list drives, folders, banks
   and their contents; load a bank, preset, sample or sequence; **save the RAM bank** to disk; audition from disk
   [code; also present in 4.10a].
3. **A second screen read** in the documented editor protocol's command space (`55 00 00 04`), with a settable pause
   between its ten messages [code].
4. **Open-loop preset dumps** (`55 0F`): the old-format preset dump with no handshake, for a one-way cable [code].
5. **A debug monitor in the boot block**, reached by holding cursor keys at power-on, that speaks the GDB remote
   protocol and can program the OS flash; it needs a serial chip that production boards don't carry, so on a
   production unit it should just hang [code; not tried].
6. **Holding Disk at power-on skips the SCSI mount and the auto-load bank** (not in the manual) [code].
7. **SMDI over SCSI works from a SCSI2Pi board as initiator**: identify, sample headers, and sending and receiving a
   sample, byte-identical; with packets of up to 120,000 bytes, sending reached 333 KB/s and receiving 157 KB/s
   ([scsi-smdi.md](https://wiki.jamtronix.com/e6400/scsi-smdi/index.md)) [measured 22 Dec 2026]. **The remote front panel works over SCSI too**, through
   SMDI message `F202`: keys, screen reads (raw, 0.2 s each) and drawing, with no MIDI cable
   ([scsi-smdi.md](https://wiki.jamtronix.com/e6400/scsi-smdi/index.md)) [measured 23 Dec 2026]. Message `0200` carries raw MIDI [code; untried].
8. **Sample data is big-endian on floppies and little-endian on SCSI disks**: the bank code is byte-order blind and
   only the floppy transfer leaves words unswapped, so a bank copied unchanged between the two plays noise. Also
   from the code: a bank's `TOC1` is trusted on load, the master setup (`EMSt`/`EMS0`) is ignored by 4.62, all 24
   patch cords are live (SysEx reaches 18), and EOS floppies use a non-PC format gap ([file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md))
   [code; untested on a unit].

## Sources

[sources.md](https://wiki.jamtronix.com/e6400/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
